(() => {
  "use strict";

  const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)");

  document.querySelectorAll(".home-news-ticker").forEach((ticker) => {
    const viewport = ticker.querySelector("[data-ticker-viewport]");
    const track = ticker.querySelector("[data-ticker-track]");
    const items = track ? Array.from(track.children) : [];
    const previous = ticker.querySelector("[data-ticker-prev]");
    const next = ticker.querySelector("[data-ticker-next]");
    const toggle = ticker.querySelector("[data-ticker-toggle]");

    if (!viewport || items.length < 2 || !previous || !next || !toggle) return;

    let index = 0;
    let manuallyPaused = false;
    let hovered = false;
    let focused = false;
    let interval = 0;

    const syncPlayback = () => {
      const paused = manuallyPaused || hovered || focused || reducedMotion.matches;
      toggle.setAttribute("aria-pressed", String(manuallyPaused));
      toggle.textContent = manuallyPaused ? "تشغيل الحركة" : "إيقاف الحركة";
      if (interval) window.clearInterval(interval);
      interval = 0;
      if (!paused) interval = window.setInterval(() => move(1), 5000);
    };

    const move = (step) => {
      index = (index + step + items.length) % items.length;
      items[index].scrollIntoView({
        behavior: reducedMotion.matches ? "auto" : "smooth",
        block: "nearest",
        inline: "start"
      });
    };

    previous.addEventListener("click", () => { manuallyPaused = true; syncPlayback(); move(-1); });
    next.addEventListener("click", () => { manuallyPaused = true; syncPlayback(); move(1); });
    toggle.addEventListener("click", () => { manuallyPaused = !manuallyPaused; syncPlayback(); });
    ticker.addEventListener("mouseenter", () => { hovered = true; syncPlayback(); });
    ticker.addEventListener("mouseleave", () => { hovered = false; syncPlayback(); });
    ticker.addEventListener("focusin", () => { focused = true; syncPlayback(); });
    ticker.addEventListener("focusout", (event) => {
      if (!ticker.contains(event.relatedTarget)) { focused = false; syncPlayback(); }
    });
    reducedMotion.addEventListener?.("change", syncPlayback);
    syncPlayback();
  });
})();
