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

    const originalItems = groups.map(group => [...group.children]);
    if (originalItems.some(items => items.length === 0)) return;

    ticker.dataset.tickerInitialized = 'true';

    let distance = 0;
    let offset = 0;
    let lastFrame = 0;
    let frameId = 0;
    let visible = true;
    let hovered = false;
    let focused = false;

    const speed = 38;

    const render = () => {
      track.style.transform = 'translate3d(' + (-offset) + 'px,0,0)';
    };

    const fillGroup = (group, sourceItems, minimumWidth) => {
      let safetyCounter = 0;

      while (group.scrollWidth < minimumWidth && safetyCounter < 100) {
        sourceItems.forEach(source => {
          const clone = source.cloneNode(true);
          clone.dataset.tickerClone = 'true';
          clone.setAttribute('aria-hidden', 'true');
          if (clone.matches('a,button,[tabindex]')) clone.setAttribute('tabindex', '-1');
          clone.querySelectorAll('a,button,[tabindex]').forEach(element => {
            element.setAttribute('tabindex', '-1');
          });
          group.appendChild(clone);
        });
        safetyCounter += 1;
      }
    };

    const measure = () => {
      const viewportWidth = viewport.clientWidth;
      if (viewportWidth <= 1) {
        distance = 0;
        offset = 0;
        render();
        return;
      }

      fillGroup(primaryGroup, originalItems[groups.indexOf(primaryGroup)], viewportWidth + 1);
      fillGroup(duplicateGroup, originalItems[groups.indexOf(duplicateGroup)], viewportWidth + 1);

      const width = primaryGroup.getBoundingClientRect().width;
      if (Number.isFinite(width) && width > 1) {
        distance = width;
        offset %= distance;
      } else {
        distance = 0;
        offset = 0;
      }
      render();
    };

    const stop = () => {
      if (frameId) {
        cancelAnimationFrame(frameId);
        frameId = 0;
      }
      lastFrame = 0;
    };

    const shouldRun = () =>
      !document.hidden &&
      visible &&
      !hovered &&
      !focused &&
      !motionQuery.matches &&
      distance > 1;

    const tick = now => {
      frameId = 0;
      if (!shouldRun()) return;

      if (lastFrame) {
        const delta = Math.min(64, Math.max(0, now - lastFrame));
        offset = (offset + delta * speed / 1000) % distance;
        render();
      }

      lastFrame = now;
      frameId = requestAnimationFrame(tick);
    };

    const start = () => {
      if (!shouldRun() || frameId) return;
      lastFrame = 0;
      frameId = requestAnimationFrame(tick);
    };

    const refresh = () => {
      measure();
      if (motionQuery.matches) {
        stop();
        offset = 0;
        render();
        return;
      }
      start();
    };

    const onVisibilityChange = () => {
      if (document.hidden) stop();
      else start();
    };

    const onMotionChange = () => {
      if (motionQuery.matches) {
        stop();
        offset = 0;
        render();
      } else {
        measure();
        start();
      }
    };

    const onPointerEnter = () => {
      hovered = true;
      ticker.dataset.tickerPaused = 'true';
      stop();
    };

    const onPointerLeave = () => {
      hovered = false;
      delete ticker.dataset.tickerPaused;
      start();
    };

    const onFocusIn = () => {
      focused = true;
      stop();
    };

    const onFocusOut = event => {
      focused = ticker.contains(event.relatedTarget);
      if (!focused) start();
    };

    if ('ResizeObserver' in window) {
      const observer = new ResizeObserver(measure);
      observer.observe(viewport);
      observer.observe(primaryGroup);
      observer.observe(ticker);
    } else {
      window.addEventListener('resize', measure, { passive: true });
    }

    if ('IntersectionObserver' in window) {
      const observer = new IntersectionObserver(entries => {
        const entry = entries[entries.length - 1];
        visible = Boolean(entry && entry.isIntersecting);
        if (visible) start();
        else stop();
      }, { threshold: 0 });
      observer.observe(ticker);
    }

    ticker.addEventListener('pointerenter', onPointerEnter);
    ticker.addEventListener('pointerleave', onPointerLeave);
    ticker.addEventListener('focusin', onFocusIn);
    ticker.addEventListener('focusout', onFocusOut);
    document.addEventListener('visibilitychange', onVisibilityChange);

    if (typeof motionQuery.addEventListener === 'function') {
      motionQuery.addEventListener('change', onMotionChange);
    } else if (typeof motionQuery.addListener === 'function') {
      motionQuery.addListener(onMotionChange);
    }

    if (document.fonts && document.fonts.ready) {
      document.fonts.ready.then(refresh).catch(() => {});
    }

    refresh();
  });
})();
