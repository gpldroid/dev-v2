(() => {
  'use strict';

  const tickers = [...document.querySelectorAll('.global-news-ticker')];
  if (!tickers.length) return;

  const motionQuery = window.matchMedia('(prefers-reduced-motion: reduce)');

  const makeInertClone = source => {
    const clone = source.cloneNode(true);
    clone.dataset.tickerClone = 'true';
    clone.setAttribute('aria-hidden', 'true');

    if (clone.matches('a, button, [tabindex]')) {
      clone.setAttribute('tabindex', '-1');
    }

    clone.querySelectorAll('a, button, [tabindex]').forEach(element => {
      element.setAttribute('tabindex', '-1');
    });

    return clone;
  };

  tickers.forEach(ticker => {
    if (ticker.dataset.tickerInitialized === 'true') return;

    const track = ticker.querySelector('.home-news-track');
    const viewport = ticker.querySelector('.home-news-window');
    const primaryGroup = track?.querySelector('.home-news-group:not([aria-hidden])');
    const duplicateGroup = track?.querySelector('.home-news-group[aria-hidden="true"]');

    if (!track || !viewport || !primaryGroup || !duplicateGroup) return;

    const sourceItems = [...primaryGroup.children].map(item => item.cloneNode(true));
    if (!sourceItems.length) return;

    ticker.dataset.tickerInitialized = 'true';
    duplicateGroup.replaceChildren(...sourceItems.map(makeInertClone));

    const fillGroup = (group, minimumWidth, inert = false) => {
      let safetyCounter = 0;

      while (group.scrollWidth < minimumWidth && safetyCounter < 100) {
        sourceItems.forEach(source => {
          group.appendChild(inert ? makeInertClone(source) : source.cloneNode(true));
        });
        safetyCounter += 1;
      }
    };

    const updateMotion = () => {
      const shouldPause = document.hidden || motionQuery.matches || ticker.matches(':focus-within');
      if (shouldPause) {
        ticker.dataset.tickerPaused = 'true';
      } else {
        delete ticker.dataset.tickerPaused;
      }
    };

    const measure = () => {
      const viewportWidth = viewport.clientWidth;
      if (viewportWidth <= 1) return;

      fillGroup(primaryGroup, viewportWidth + 1);
      fillGroup(duplicateGroup, viewportWidth + 1, true);

      const groupWidth = primaryGroup.getBoundingClientRect().width;
      const duplicateWidth = duplicateGroup.getBoundingClientRect().width;

      if (!Number.isFinite(groupWidth) || groupWidth <= 1) return;
      if (Math.abs(groupWidth - duplicateWidth) > 1) return;

      track.style.setProperty('--ticker-offset', '-' + groupWidth + 'px');
      track.style.setProperty('--ticker-duration', Math.max(22, groupWidth / 38) + 's');
      ticker.dataset.tickerReady = 'true';
      updateMotion();
    };

    ticker.addEventListener('focusin', updateMotion);
    ticker.addEventListener('focusout', event => {
      if (!ticker.contains(event.relatedTarget)) updateMotion();
    });
    document.addEventListener('visibilitychange', updateMotion);

    if (typeof motionQuery.addEventListener === 'function') {
      motionQuery.addEventListener('change', updateMotion);
    } else if (typeof motionQuery.addListener === 'function') {
      motionQuery.addListener(updateMotion);
    }

    if ('ResizeObserver' in window) {
      const resizeObserver = new ResizeObserver(measure);
      resizeObserver.observe(viewport);
      resizeObserver.observe(primaryGroup);
    } else {
      window.addEventListener('resize', measure, { passive: true });
    }

    if (document.fonts?.ready) {
      document.fonts.ready.then(measure).catch(() => {});
    }

    measure();
    updateMotion();
  });
})();
