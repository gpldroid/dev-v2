#!/usr/bin/env python3
"""Smoke-test the deployed Cloudflare security headers Worker and production routes."""

from __future__ import annotations

import os
import re
import sys
from html.parser import HTMLParser
from urllib.error import HTTPError, URLError
from urllib.request import HTTPRedirectHandler, Request, build_opener, urlopen
from urllib.parse import urljoin, urlparse

PREVIEW_URL = os.environ.get(
    "SECURITY_WORKER_URL",
    "https://larache-security-headers.fastseo.workers.dev",
).rstrip("/")
PRODUCTION_URL = os.environ.get("SECURITY_PRODUCTION_URL", "https://larache.xyz").rstrip("/")
REQUIRED_HEADERS = (
    "content-security-policy",
    "permissions-policy",
    "referrer-policy",
    "x-content-type-options",
    "x-frame-options",
    "strict-transport-security",
)


class ScriptNonceParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.scripts: list[dict[str, str | None]] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag.lower() == "script":
            self.scripts.append(dict(attrs))


class NoRedirectHandler(HTTPRedirectHandler):
    def redirect_request(self, request, file_pointer, code, message, headers, new_url):
        return None


def fetch(base_url: str, path: str, opener=None) -> tuple[int, object, bytes, str]:
    request = Request(
        f"{base_url}{path}",
        headers={"User-Agent": "Larache-Security-Smoke-Test/1.0"},
    )
    try:
        response = (opener.open(request, timeout=25) if opener else urlopen(request, timeout=25))
    except HTTPError as error:
        return error.code, error.headers, error.read(), error.geturl()
    except URLError as error:
        raise RuntimeError(f"Could not reach {base_url}{path}: {error}") from error
    with response:
        return response.status, response.headers, response.read(), response.geturl()


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def check_headers(headers: object) -> dict[str, str]:
    lowered = {key.lower(): value for key, value in headers.items()}
    for name in REQUIRED_HEADERS:
        require(name in lowered, f"Missing response header: {name}")
    require(lowered["x-content-type-options"].lower() == "nosniff", "X-Content-Type-Options must be nosniff")
    require(lowered["x-frame-options"].upper() == "DENY", f"X-Frame-Options must be DENY; got {lowered['x-frame-options']!r}; headers={lowered}")
    require("strict-origin-when-cross-origin" in lowered["referrer-policy"], "Unexpected Referrer-Policy")
    require("max-age=31536000" in lowered["strict-transport-security"], "HSTS must use a one-year max-age")
    return lowered


def check_site(base_url: str, preview: bool) -> None:
    status, headers, body, _ = fetch(base_url, "/")
    require(
        status == 200,
        f"{base_url} homepage returned HTTP {status}; headers={dict(headers.items())}; body={body[:240]!r}",
    )
    header_map = check_headers(headers)
    if preview:
        require("noindex" in header_map.get("x-robots-tag", "").lower(), "Worker preview must be noindex")
    else:
        require("noindex" not in header_map.get("x-robots-tag", "").lower(), "Production homepage must remain indexable")

    csp_nonce = re.search(r"'nonce-([a-f0-9]{36})'", header_map["content-security-policy"])
    require(csp_nonce is not None, f"{base_url} CSP nonce was not found")
    parser = ScriptNonceParser()
    parser.feed(body.decode("utf-8", errors="replace"))
    require(parser.scripts, f"{base_url} homepage has no script elements to validate")
    disallowed_scripts = []
    base_host = urlparse(base_url).hostname
    for script in parser.scripts:
        source = script.get("src")
        if source is None:
            if script.get("nonce") != csp_nonce.group(1):
                disallowed_scripts.append(script)
            continue
        script_host = urlparse(urljoin(f"{base_url}/", source)).hostname
        if script.get("nonce") != csp_nonce.group(1) and script_host not in {
            base_host,
            "static.cloudflareinsights.com",
        }:
            disallowed_scripts.append(script)
    require(
        not disallowed_scripts,
        f"{base_url} contains inline or external scripts outside the CSP nonce/source allowlist: {disallowed_scripts}",
    )

    css_status, css_headers, css_body, _ = fetch(base_url, "/assets/css/style.css")
    require(
        css_status == 200,
        f"{base_url} CSS returned HTTP {css_status}; headers={dict(css_headers.items())}; body={css_body[:240]!r}",
    )
    check_headers(css_headers)

    missing_status, missing_headers, _, _ = fetch(
        base_url,
        "/__security-worker-smoke-test-missing-page__.html",
    )
    require(missing_status == 404, f"{base_url} missing page should return 404, got HTTP {missing_status}")
    check_headers(missing_headers)


def check_www_redirect() -> None:
    opener = build_opener(NoRedirectHandler())
    status, headers, _, _ = fetch(
        "https://www.larache.xyz",
        "/__worker-redirect-check__?keep=1",
        opener=opener,
    )
    require(status in (301, 308), f"www host should redirect permanently to apex, got HTTP {status}")
    check_headers(headers)
    location = headers.get("Location", "")
    require(
        location == "https://larache.xyz/__worker-redirect-check__?keep=1",
        f"www redirect must preserve path and query; got {location!r}",
    )


def main() -> int:
    check_site(PREVIEW_URL, preview=True)
    check_site(PRODUCTION_URL, preview=False)
    check_www_redirect()
    print("Security Worker smoke test passed: preview and production headers, CSP nonces, CSS, 404, and www redirect.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (AssertionError, RuntimeError) as error:
        print(f"Security Worker smoke test failed: {error}", file=sys.stderr)
        raise SystemExit(1)
