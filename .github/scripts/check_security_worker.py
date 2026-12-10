#!/usr/bin/env python3
"""Smoke-test the deployed security headers Worker preview."""

from __future__ import annotations

import os
import re
import sys
from html.parser import HTMLParser
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

BASE_URL = os.environ.get(
    "SECURITY_WORKER_URL",
    "https://larache-security-headers.fastseo.workers.dev",
).rstrip("/")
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
        self.nonces: list[str | None] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag.lower() == "script":
            self.nonces.append(dict(attrs).get("nonce"))


def fetch(path: str) -> tuple[int, object, bytes]:
    request = Request(f"{BASE_URL}{path}", headers={"User-Agent": "Larache-Security-Smoke-Test/1.0"})
    try:
        response = urlopen(request, timeout=25)
    except HTTPError as error:
        return error.code, error.headers, error.read()
    except URLError as error:
        raise RuntimeError(f"Could not reach Worker preview: {error}") from error
    with response:
        return response.status, response.headers, response.read()


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def check_headers(headers: object) -> None:
    lowered = {key.lower(): value for key, value in headers.items()}
    for name in REQUIRED_HEADERS:
        require(name in lowered, f"Missing response header: {name}")
    require(lowered["x-content-type-options"].lower() == "nosniff", "X-Content-Type-Options must be nosniff")
    require(lowered["x-frame-options"].upper() == "DENY", "X-Frame-Options must be DENY")
    require("strict-origin-when-cross-origin" in lowered["referrer-policy"], "Unexpected Referrer-Policy")


def main() -> int:
    status, headers, body = fetch("/")
    require(status == 200, f"Homepage returned HTTP {status}; headers={dict(headers.items())}; body={body[:240]!r}")
    check_headers(headers)
    header_map = {key.lower(): value for key, value in headers.items()}
    require("noindex" in header_map.get("x-robots-tag", "").lower(), "Worker preview must be noindex")
    csp_nonce = re.search(r"'nonce-([a-f0-9]{36})'", header_map["content-security-policy"])
    require(csp_nonce is not None, "CSP nonce was not found")
    parser = ScriptNonceParser()
    parser.feed(body.decode("utf-8", errors="replace"))
    require(parser.nonces, "Homepage has no script elements to validate")
    require(
        all(nonce == csp_nonce.group(1) for nonce in parser.nonces),
        "Every HTML script element must use the nonce declared by CSP",
    )
    require("max-age=60" in header_map.get("cache-control", ""), "HTML cache policy must be nonce-safe")

    css_status, css_headers, css_body = fetch("/assets/css/style.css")
    require(css_status == 200, f"CSS returned HTTP {css_status}; headers={dict(css_headers.items())}; body={css_body[:240]!r}")
    check_headers(css_headers)

    missing_status, missing_headers, _ = fetch("/__security-worker-smoke-test-missing-page__.html")
    require(missing_status == 404, f"Missing page should return 404, got HTTP {missing_status}")
    check_headers(missing_headers)

    print("Security Worker smoke test passed: HTML nonce/CSP, security headers, CSS, and 404.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (AssertionError, RuntimeError) as error:
        print(f"Security Worker smoke test failed: {error}", file=sys.stderr)
        raise SystemExit(1)
