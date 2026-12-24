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
    let paused = reducedMotion.matches;
    let interval = 0;

    const setPaused = (value) => {
      paused = value;
      toggle.setAttribute("aria-pressed", String(paused));
      toggle.textContent = paused ? "تشغيل الحركة" : "إيقاف الحركة";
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

    previous.addEventListener("click", () => { setPaused(true); move(-1); });
    next.addEventListener("click", () => { setPaused(true); move(1); });
    toggle.addEventListener("click", () => setPaused(!paused));
    ticker.addEventListener("mouseenter", () => setPaused(true));
    ticker.addEventListener("mouseleave", () => {
      if (!reducedMotion.matches && document.activeElement && !ticker.contains(document.activeElement)) setPaused(false);
    });
    ticker.addEventListener("focusin", () => setPaused(true));
    ticker.addEventListener("focusout", (event) => {
      if (!ticker.contains(event.relatedTarget) && !reducedMotion.matches) setPaused(false);
    });
    reducedMotion.addEventListener?.("change", (event) => setPaused(event.matches));
    setPaused(paused);
  });
})();
