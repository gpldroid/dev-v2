const CANONICAL_HOST = "larache.xyz";
const WWW_HOST = `www.${CANONICAL_HOST}`;
const PREVIEW_SUFFIX = ".workers.dev";

function createNonce() {
  const bytes = new Uint8Array(18);
  crypto.getRandomValues(bytes);
  return Array.from(bytes, (byte) => byte.toString(16).padStart(2, "0")).join("");
}

function createContentSecurityPolicy(nonce, allowInlineFallback = false) {
  const scriptSources =
    "'self' https://static.cloudflareinsights.com https://*.google.com https://*.googlesyndication.com https://*.doubleclick.net https://www.googletagservices.com https://cdnjs.cloudflare.com";
  const scriptPolicy = nonce
    ? `'nonce-${nonce}' ${scriptSources}`
    : allowInlineFallback
      ? `'unsafe-inline' ${scriptSources}`
      : scriptSources;

  return [
    "default-src 'self'",
    "base-uri 'self'",
    "object-src 'none'",
    "frame-ancestors 'none'",
    "form-action 'self' https://wa.me",
    `script-src ${scriptPolicy}`,
    "style-src 'self' 'unsafe-inline' https://fonts.googleapis.com https://cdnjs.cloudflare.com",
    "img-src 'self' data: blob: https:",
    "font-src 'self' data: https://fonts.gstatic.com https://cdnjs.cloudflare.com",
    "connect-src 'self' https://*.google.com https://*.googlesyndication.com https://*.doubleclick.net",
    "frame-src https://*.google.com https://*.googlesyndication.com https://*.doubleclick.net",
    "manifest-src 'self'",
    "worker-src 'self' blob:",
    "upgrade-insecure-requests",
  ].join("; ");
}

function addSecurityHeaders(response, nonce, isPreview = false, allowInlineFallback = false) {
  const headers = new Headers(response.headers);
  headers.set("Content-Security-Policy", createContentSecurityPolicy(nonce, allowInlineFallback));
  headers.set("Permissions-Policy", "camera=(), geolocation=(), microphone=()");
  headers.set("Referrer-Policy", "strict-origin-when-cross-origin");
  headers.set("X-Content-Type-Options", "nosniff");
  headers.set("X-Frame-Options", "DENY");
  headers.set("Strict-Transport-Security", "max-age=31536000");

  if (isPreview) {
    headers.set("X-Robots-Tag", "noindex, nofollow");
    headers.set("Cache-Control", "no-store");
  }

  return new Response(response.body, {
    status: response.status,
    statusText: response.statusText,
    headers,
  });
}

function isHtmlPath(pathname) {
  return pathname.endsWith("/") || pathname.endsWith(".html") || !/\.[a-z0-9]{1,12}$/i.test(pathname);
}

function methodNotAllowed() {
  return addSecurityHeaders(
    new Response("Method Not Allowed", {
      status: 405,
      headers: { Allow: "GET, HEAD" },
    }),
    null,
  );
}

export default {
  async fetch(request) {
    const incomingUrl = new URL(request.url);
    const isPreview = incomingUrl.hostname.endsWith(PREVIEW_SUFFIX);
    const isProductionHost =
      incomingUrl.hostname === CANONICAL_HOST || incomingUrl.hostname === WWW_HOST;

    if (!isPreview && !isProductionHost) {
      return addSecurityHeaders(new Response("Not Found", { status: 404 }), null);
    }

    if (request.method !== "GET" && request.method !== "HEAD") {
      return methodNotAllowed();
    }

    if (incomingUrl.hostname === WWW_HOST) {
      const canonicalUrl = new URL(incomingUrl);
      canonicalUrl.hostname = CANONICAL_HOST;
      return addSecurityHeaders(Response.redirect(canonicalUrl.toString(), 301), null);
    }

    const originUrl = new URL(incomingUrl);
    originUrl.protocol = "https:";
    originUrl.hostname = CANONICAL_HOST;
    originUrl.port = "";

    const htmlRequest = isHtmlPath(originUrl.pathname);
    let originRequest = request;

    if (isPreview) {
      const originHeaders = new Headers(request.headers);
      originHeaders.delete("host");
      if (htmlRequest) {
        originHeaders.delete("if-none-match");
        originHeaders.delete("if-modified-since");
      }
      originRequest = new Request(originUrl.toString(), {
        method: request.method,
        headers: originHeaders,
        redirect: "follow",
      });
    }

    let originResponse;
    try {
      // On a production Route, fetch the original incoming Request so Cloudflare
      // forwards it to the configured origin instead of re-entering this Route.
      // The workers.dev preview uses an explicit request to the public origin.
      originResponse = await fetch(originRequest);
    } catch {
      return addSecurityHeaders(
        new Response("The origin is temporarily unavailable.", {
          status: 502,
          headers: { "Content-Type": "text/plain; charset=utf-8" },
        }),
        null,
        isPreview,
      );
    }

    const contentType = originResponse.headers.get("content-type") || "";
    const shouldRewriteHtml =
      request.method === "GET" &&
      originResponse.body !== null &&
      originResponse.status !== 206 &&
      contentType.toLowerCase().includes("text/html");

    const nonce = shouldRewriteHtml ? createNonce() : null;
    let response = originResponse;

    if (shouldRewriteHtml) {
      response = new HTMLRewriter()
        .on("script", {
          element(element) {
            element.setAttribute("nonce", nonce);
          },
        })
        .transform(originResponse);
    }

    const isHtmlRevalidation = htmlRequest && originResponse.status === 304;
    const securedResponse = addSecurityHeaders(response, nonce, isPreview, isHtmlRevalidation);
    const finalHeaders = new Headers(securedResponse.headers);

    if (shouldRewriteHtml) {
      finalHeaders.delete("content-length");
      finalHeaders.delete("etag");
      finalHeaders.delete("last-modified");
      finalHeaders.set("Cache-Control", "public, max-age=60, must-revalidate");
    }

    return new Response(securedResponse.body, {
      status: securedResponse.status,
      statusText: securedResponse.statusText,
      headers: finalHeaders,
    });
  },
};
