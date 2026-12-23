/* Measured, seamless ticker loop. No external animation dependency. */
(() => {
  'use strict';
  const initialize = stream => {
    const viewport = stream.querySelector('.news-stream-window');
    const track = stream.querySelector('.news-stream-track');
    const source = track && track.querySelector('[data-news-stream-group]');
    if (!viewport || !track || !source || track.dataset.initialized === 'true') return;
    track.dataset.initialized = 'true';
    const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
    let frame = 0;
    const clearCopies = () => track.querySelectorAll('[data-news-stream-generated]').forEach(node => node.remove());
    const makeCopy = () => {
      const clone = source.cloneNode(true);
      clone.dataset.newsStreamGenerated = 'true';
      clone.setAttribute('aria-hidden', 'true');
      clone.querySelectorAll('a,button,[tabindex]').forEach(node => {
        node.removeAttribute('href');
        node.setAttribute('tabindex', '-1');
      });
      return clone;
    };
    const layout = () => {
      cancelAnimationFrame(frame);
      frame = requestAnimationFrame(() => {
        clearCopies();
        track.classList.remove('news-stream-ready');
        track.style.removeProperty('--news-stream-distance');
        track.style.removeProperty('--news-stream-duration');
        if (reduceMotion.matches) return;
        const distance = Math.ceil(source.getBoundingClientRect().width);
        const viewportWidth = Math.ceil(viewport.getBoundingClientRect().width);
        if (!distance || !viewportWidth) return;
        let covered = distance;
        let copies = 0;
        while (covered < viewportWidth + distance && copies < 20) {
          track.appendChild(makeCopy());
          covered += distance;
          copies += 1;
        }
        track.style.setProperty('--news-stream-distance', distance + 'px');
        track.style.setProperty('--news-stream-duration', Math.max(22, distance / 42) + 's');
        track.classList.add('news-stream-ready');
      });
    };
    layout();
    if ('ResizeObserver' in window) {
      const observer = new ResizeObserver(layout);
      observer.observe(viewport);
      observer.observe(source);
    } else {
      window.addEventListener('resize', layout, { passive: true });
    }
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(layout).catch(() => {});
    if (reduceMotion.addEventListener) reduceMotion.addEventListener('change', layout);
    else if (reduceMotion.addListener) reduceMotion.addListener(layout);
  };
  const start = () => document.querySelectorAll('.news-stream').forEach(initialize);
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start, { once: true });
  else start();
})();
