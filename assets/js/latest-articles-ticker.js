(() => {
  'use strict';

  const tickers = [...document.querySelectorAll('.global-news-ticker')];
  if (!tickers.length) return;

  const motionQuery = window.matchMedia('(prefers-reduced-motion: reduce)');

  tickers.forEach(ticker => {
    if (ticker.dataset.tickerInitialized === 'true') return;

    const track = ticker.querySelector('.home-news-track');
    const viewport = ticker.querySelector('.home-news-window');
    const groups = track ? [...track.querySelectorAll('.home-news-group')] : [];
    const primaryGroup = groups.find(group => !group.hasAttribute('aria-hidden'));
    const duplicateGroup = groups.find(group => group !== primaryGroup);

    if (!track || !viewport || !primaryGroup || !duplicateGroup) return;

    const sourceItems = [...primaryGroup.children].map(item => item.cloneNode(true));
    if (!sourceItems.length || !duplicateGroup.children.length) return;

    ticker.dataset.tickerInitialized = 'true';
    let visible = true;

    const fillGroup = (group, minimumWidth) => {
      let safetyCounter = 0;
      while (group.scrollWidth < minimumWidth && safetyCounter < 100) {
        sourceItems.forEach(source => {
          const clone = source.cloneNode(true);
          clone.dataset.tickerClone = 'true';
          clone.setAttribute('aria-hidden', 'true');
          clone.querySelectorAll('a,button,[tabindex]').forEach(element => {
            element.setAttribute('tabindex', '-1');
          });
          if (clone.matches('a,button,[tabindex]')) clone.setAttribute('tabindex', '-1');
          group.appendChild(clone);
        });
        safetyCounter += 1;
      }
    };

    const updateMotion = () => {
      const paused = document.hidden || !visible || motionQuery.matches;
      ticker.dataset.tickerPaused = String(paused);
      if (paused) ticker.dataset.tickerPaused = 'true';
      else delete ticker.dataset.tickerPaused;
    };

    const measure = () => {
      const viewportWidth = viewport.clientWidth;
      if (viewportWidth <= 1) return;

      fillGroup(primaryGroup, viewportWidth + 1);
      fillGroup(duplicateGroup, viewportWidth + 1);

      const groupWidth = primaryGroup.getBoundingClientRect().width;
      if (Number.isFinite(groupWidth) && groupWidth > 1) {
        const duration = Math.max(22, groupWidth / 38);
        track.style.setProperty('--ticker-duration', duration + 's');
        ticker.dataset.tickerReady = 'true';
      } else {
        delete ticker.dataset.tickerReady;
      }
    };

    ticker.addEventListener('pointerenter', () => {
      ticker.dataset.tickerPaused = 'true';
    });
    ticker.addEventListener('pointerleave', updateMotion);
    ticker.addEventListener('focusin', () => {
      ticker.dataset.tickerPaused = 'true';
    });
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

    if ('IntersectionObserver' in window) {
      const intersectionObserver = new IntersectionObserver(entries => {
        const entry = entries[entries.length - 1];
        visible = Boolean(entry && entry.isIntersecting);
        updateMotion();
      }, { threshold: 0 });
      intersectionObserver.observe(ticker);
    }

    if (document.fonts && document.fonts.ready) {
      document.fonts.ready.then(measure).catch(() => {});
    }

    measure();
    updateMotion();
  });
})();
