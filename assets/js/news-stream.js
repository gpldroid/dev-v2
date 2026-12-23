/* Keep the latest-articles ticker seamless at every viewport width. */
(() => {
  'use strict';

  const initNewsStreams = () => {
    document.querySelectorAll('.news-stream').forEach(stream => {
      const windowEl = stream.querySelector('.news-stream-window');
      const track = stream.querySelector('.news-stream-track');
      const first = track && track.querySelector('.news-stream-group:not([data-news-stream-generated])');
      if (!windowEl || !track || !first || track.dataset.newsStreamInitialized === 'true') return;

      track.dataset.newsStreamInitialized = 'true';
      const markDecorative = group => {
        group.setAttribute('aria-hidden', 'true');
        group.querySelectorAll('a, button, [tabindex]').forEach(node => {
          node.setAttribute('tabindex', '-1');
          if (node.matches('a')) node.removeAttribute('href');
        });
      };

      const sync = () => {
        track.querySelectorAll('[data-news-stream-generated]').forEach(node => node.remove());
        const distance = Math.ceil(first.getBoundingClientRect().width);
        const viewport = Math.ceil(windowEl.getBoundingClientRect().width);
        if (!distance || !viewport) return;

        let coveredWidth = track.scrollWidth;
        while (coveredWidth < viewport + distance) {
          const clone = first.cloneNode(true);
          clone.classList.add('news-stream-copy');
          clone.dataset.newsStreamGenerated = 'true';
          markDecorative(clone);
          track.appendChild(clone);
          coveredWidth += distance;
        }

        track.style.setProperty('--news-stream-distance', distance + 'px');
        track.style.setProperty('--news-stream-duration', Math.max(24, Math.min(60, distance / 38)) + 's');
        track.classList.add('news-stream-ready');
      };

      const initialCopies = [...track.querySelectorAll('.news-stream-group')].slice(1);
      initialCopies.forEach(markDecorative);
      sync();

      if ('ResizeObserver' in window) {
        const observer = new ResizeObserver(sync);
        observer.observe(first);
        observer.observe(windowEl);
      } else {
        window.addEventListener('resize', sync, { passive: true });
      }

      if (document.fonts && document.fonts.ready) {
        document.fonts.ready.then(sync).catch(() => {});
      }
    });
  };

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initNewsStreams, { once: true });
  } else {
    initNewsStreams();
  }
})();
