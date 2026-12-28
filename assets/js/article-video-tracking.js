(() => {
  'use strict';

  const dataLayer = window.dataLayer = window.dataLayer || [];
  const playerSelector = 'video.article-video__player';
  const progressMilestones = [25, 50, 75, 90];
  const reportedMilestones = new WeakMap();

  const getContext = video => {
    const section = video.closest('[data-article-video]');
    const duration = Number.isFinite(video.duration) ? Math.round(video.duration) : 0;
    return {
      article_title: section?.dataset.articleTitle || document.title,
      article_path: section?.dataset.articlePath || window.location.pathname,
      video_current_time: Math.round(video.currentTime || 0),
      video_duration: duration
    };
  };

  const pushVideoEvent = (eventName, video, extra = {}) => {
    dataLayer.push({
      event: eventName,
      ...getContext(video),
      ...extra
    });
  };

  const isTrackedPlayer = target =>
    target instanceof HTMLVideoElement && target.matches(playerSelector);

  document.addEventListener('play', event => {
    const video = event.target;
    if (!isTrackedPlayer(video)) return;
    if (video.dataset.trackingStarted === 'true') return;
    video.dataset.trackingStarted = 'true';
    reportedMilestones.set(video, new Set());
    pushVideoEvent('article_video_start', video);
  }, true);

  document.addEventListener('pause', event => {
    const video = event.target;
    if (!isTrackedPlayer(video) || video.ended || video.dataset.trackingStarted !== 'true') return;
    pushVideoEvent('article_video_pause', video);
  }, true);

  document.addEventListener('timeupdate', event => {
    const video = event.target;
    if (!isTrackedPlayer(video) || !Number.isFinite(video.duration) || video.duration <= 0) return;
    const percent = Math.min(100, Math.floor((video.currentTime / video.duration) * 100));
    const reported = reportedMilestones.get(video) || new Set();
    for (const milestone of progressMilestones) {
      if (percent >= milestone && !reported.has(milestone)) {
        reported.add(milestone);
        pushVideoEvent('article_video_progress', video, { video_progress: milestone });
      }
    }
    reportedMilestones.set(video, reported);
  }, true);

  document.addEventListener('ended', event => {
    const video = event.target;
    if (!isTrackedPlayer(video)) return;
    pushVideoEvent('article_video_complete', video, { video_progress: 100 });
  }, true);
})();
