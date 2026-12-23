(() => {
  'use strict';
  const root = document.querySelector('[data-article-audio]');
  const content = document.querySelector('[data-audio-content]');
  if (!root || !content || !('speechSynthesis' in window) || !('SpeechSynthesisUtterance' in window)) return;
  const play = root.querySelector('[data-audio-play]');
  const label = root.querySelector('[data-audio-label]');
  const stop = root.querySelector('[data-audio-stop]');
  const rate = root.querySelector('[data-audio-rate]');
  const status = root.querySelector('[data-audio-status]');
  if (!play || !label || !stop || !rate || !status) return;
  const synth = window.speechSynthesis;
  const copy = content.cloneNode(true);
  copy.querySelectorAll('script, style, noscript, nav, button, input, select, textarea, [hidden], [aria-hidden="true"], [data-audio-ignore], pre, code, iframe, svg, .adsbygoogle, .ad, .advertisement').forEach(node => node.remove());
  copy.querySelectorAll('p, div, li, h1, h2, h3, h4, h5, h6, br, blockquote, tr').forEach(node => node.append(document.createTextNode(' . ')));
  const text = copy.textContent.replace(/\s+/g, ' ').replace(/(?:\s*\.\s*){2,}/g, '. ').trim();
  if (!text) return;
  const chunks = [];
  let remaining = text;
  while (remaining.length > 0) {
    let end = Math.min(180, remaining.length);
    if (end < remaining.length) {
      const prefix = remaining.slice(0, end);
      const boundary = Math.max(prefix.lastIndexOf('. '), prefix.lastIndexOf('؟ '), prefix.lastIndexOf('! '));
      const space = prefix.lastIndexOf(' ');
      if (boundary > 60) end = boundary + 1;
      else if (space > 0) end = space;
    }
    chunks.push(remaining.slice(0, end).trim());
    remaining = remaining.slice(end).trim();
  }
  let state = 'idle', index = 0, generation = 0, current = null;
  const render = () => {
    root.dataset.state = state;
    label.textContent = state === 'playing' ? 'إيقاف مؤقت' : state === 'paused' ? 'متابعة الاستماع' : 'استمع للنص';
    stop.disabled = state === 'idle';
    status.textContent = state === 'playing' ? 'جارٍ الاستماع…' : state === 'paused' ? 'متوقف مؤقتاً' : '';
  };
  const reset = () => {
    generation++;
    current = null;
    synth.cancel();
    state = 'idle';
    index = 0;
    render();
  };
  const speak = () => {
    if (index >= chunks.length) { reset(); status.textContent = 'انتهت القراءة'; return; }
    const token = generation;
    const utterance = new SpeechSynthesisUtterance(chunks[index]);
    current = utterance;
    const lang = content.closest('[lang]')?.lang || document.documentElement.lang || 'ar-MA';
    utterance.lang = lang;
    const voices = synth.getVoices();
    const voice = voices.find(v => v.lang.toLowerCase() === lang.toLowerCase()) || voices.find(v => v.lang.toLowerCase().split('-')[0] === lang.toLowerCase().split('-')[0]);
    if (voice) utterance.voice = voice;
    utterance.rate = Number(rate.value) || 1;
    utterance.onend = () => {
      if (token !== generation) return;
      index++;
      if (state === 'playing') speak();
    };
    utterance.onerror = () => {
      if (token !== generation) return;
      reset();
      status.textContent = 'تعذر تشغيل الصوت. تحقق من أصوات الجهاز وحاول مجدداً.';
    };
    synth.speak(utterance);
  };
  play.addEventListener('click', () => {
    if (state === 'playing') {
      state = 'paused';
      synth.pause();
      render();
    } else if (state === 'paused') {
      state = 'playing';
      if (synth.paused) synth.resume();
      else if (!synth.speaking) speak();
      render();
    } else {
      generation++;
      synth.cancel();
      state = 'playing';
      index = 0;
      render();
      speak();
    }
  });
  stop.addEventListener('click', reset);
  rate.addEventListener('change', () => {
    if (state === 'idle') return;
    generation++;
    synth.cancel();
    current = null;
    if (state === 'playing') speak();
  });
  window.addEventListener('pagehide', reset);
  root.hidden = false;
  render();
})();
