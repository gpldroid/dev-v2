(() => {
  'use strict';

  // Delegate the click so the reader still opens if other page scripts initialize late.
  const byId = (id) => document.getElementById(id);
  const section = byId('book-reader');
  if (!section) return;

  const readButton = byId('bookReadButton');
  const retryButton = byId('bookReaderStart');
  const prevButton = byId('bookReaderPrev');
  const nextButton = byId('bookReaderNext');
  const zoomOutButton = byId('bookReaderZoomOut');
  const zoomInButton = byId('bookReaderZoomIn');
  const pageLabel = byId('bookReaderPage');
  const status = byId('bookReaderStatus');
  const canvasWrap = byId('bookReaderCanvasWrap');
  const canvas = byId('bookReaderCanvas');
  const errorBox = byId('bookReaderError');

  if (!readButton || !retryButton || !canvasWrap || !canvas || !status || !errorBox) {
    console.error('[book-reader] Required reader elements are missing.');
    return;
  }

  const context = canvas.getContext('2d', { alpha: false });
  const pdfPath = section.getAttribute('data-book-pdf') || '';
  const pdfUrl = (() => {
    try { return new URL(pdfPath, document.baseURI); }
    catch { return null; }
  })();
  const pdfVersion = '3.11.174';
  const pdfCdn = 'https://cdnjs.cloudflare.com/ajax/libs/pdf.js/' + pdfVersion + '/';

  let pdfDocument = null;
  let currentPage = 1;
  let zoom = 1;
  let loading = false;
  let renderTask = null;
  let renderSequence = 0;
  let resizeObserver = null;

  const setStatus = (message, failed = false) => {
    status.textContent = message;
    status.classList.toggle('is-error', failed);
  };

  const updateControls = () => {
    if (pageLabel) pageLabel.textContent = pdfDocument
      ? currentPage + ' / ' + pdfDocument.numPages : '— / —';
    if (prevButton) prevButton.disabled = !pdfDocument || currentPage <= 1;
    if (nextButton) nextButton.disabled = !pdfDocument || currentPage >= pdfDocument.numPages;
    if (zoomOutButton) zoomOutButton.disabled = !pdfDocument;
    if (zoomInButton) zoomInButton.disabled = !pdfDocument;
  };

  const showError = (message) => {
    pdfDocument = null;
    canvasWrap.hidden = true;
    errorBox.textContent = message;
    errorBox.hidden = false;
    retryButton.hidden = false;
    retryButton.disabled = false;
    updateControls();
    setStatus(message, true);
  };

  const loadPdfJs = () => {
    if (window.pdfjsLib) return Promise.resolve(window.pdfjsLib);

    return new Promise((resolve, reject) => {
      const existing = document.querySelector('script[data-book-pdfjs]');
      if (existing) {
        existing.addEventListener('load', () => window.pdfjsLib
          ? resolve(window.pdfjsLib) : reject(new Error('لم يتم تهيئة مكتبة PDF.js.')), { once: true });
        existing.addEventListener('error', () => reject(new Error('تعذر تحميل مكتبة PDF.js.')), { once: true });
        return;
      }

      const script = document.createElement('script');
      script.src = pdfCdn + 'pdf.min.js';
      script.async = true;
      script.crossOrigin = 'anonymous';
      script.dataset.bookPdfjs = 'true';
      script.onload = () => window.pdfjsLib
        ? resolve(window.pdfjsLib) : reject(new Error('لم يتم تهيئة مكتبة PDF.js.'));
      script.onerror = () => reject(new Error('تعذر تحميل مكتبة PDF.js من شبكة التوزيع.'));
      document.head.appendChild(script);
    });
  };

  const renderCurrentPage = async () => {
    if (!pdfDocument || !context) throw new Error('تعذر تجهيز مساحة عرض صفحات الكتاب.');

    const sequence = ++renderSequence;
    if (renderTask) {
      try { renderTask.cancel(); } catch (_) {}
      renderTask = null;
    }

    const page = await pdfDocument.getPage(currentPage);
    if (sequence !== renderSequence) return;

    const availableWidth = Math.max(260, canvasWrap.clientWidth - 32);
    const baseViewport = page.getViewport({ scale: 1 });
    const fitScale = Math.min(1.65, availableWidth / baseViewport.width);
    const viewport = page.getViewport({ scale: fitScale * zoom });
    const pixelRatio = Math.min(window.devicePixelRatio || 1, 1.75);

    canvas.width = Math.ceil(viewport.width * pixelRatio);
    canvas.height = Math.ceil(viewport.height * pixelRatio);
    canvas.style.width = Math.floor(viewport.width) + 'px';
    canvas.style.height = Math.floor(viewport.height) + 'px';

    const task = page.render({
      canvasContext: context,
      viewport,
      transform: [pixelRatio, 0, 0, pixelRatio, 0, 0]
    });
    renderTask = task;

    try {
      await task.promise;
      if (sequence !== renderSequence) return;
      renderTask = null;
      updateControls();
      setStatus('تم عرض الصفحة ' + currentPage + ' من الكتاب.');
    } catch (error) {
      if (error && error.name !== 'RenderingCancelledException') throw error;
    }
  };

  const openBook = async () => {
    if (loading || pdfDocument) return;

    if (!pdfUrl || !/\.pdf$/i.test(pdfUrl.pathname)) {
      showError('رابط ملف PDF غير صالح. تحقق من قيمة pdf_file في بيانات الكتاب.');
      return;
    }

    loading = true;
    retryButton.disabled = true;
    retryButton.hidden = true;
    errorBox.hidden = true;
    canvasWrap.hidden = false;
    setStatus('جارٍ تحميل عارض PDF وتجهيز الصفحة الأولى…');

    try {
      const pdfjs = await loadPdfJs();
      pdfjs.GlobalWorkerOptions.workerSrc = pdfCdn + 'pdf.worker.min.js';

      const loadingTask = pdfjs.getDocument({
        url: pdfUrl.href,
        rangeChunkSize: 65536,
        disableStream: true,
        disableAutoFetch: true,
        isEvalSupported: false
      });

      loadingTask.onProgress = (progress) => {
        if (progress.total) {
          const percent = Math.min(100, Math.round(progress.loaded / progress.total * 100));
          setStatus('جارٍ تحميل ملف الكتاب… ' + percent + '%');
        } else {
          setStatus('جارٍ تحميل ملف الكتاب…');
        }
      };

      pdfDocument = await loadingTask.promise;
      currentPage = 1;
      zoom = 1;
      updateControls();
      await renderCurrentPage();
      retryButton.hidden = true;

      if ('ResizeObserver' in window) {
        if (resizeObserver) resizeObserver.disconnect();
        resizeObserver = new ResizeObserver(() => {
          if (pdfDocument && !renderTask) {
            renderCurrentPage().catch((error) => showError(error.message || 'تعذر إعادة رسم الصفحة.'));
          }
        });
        resizeObserver.observe(canvasWrap);
      }
    } catch (error) {
      const message = error && error.name === 'MissingPDFException'
        ? 'ملف PDF غير موجود في المسار المحدد.'
        : error && error.name === 'InvalidPDFException'
          ? 'الملف الموجود في المسار ليس ملف PDF صالحاً.'
          : (error && /fetch|network|CORS|Unexpected server response/i.test(error.message || ''))
            ? 'تعذر جلب ملف PDF. تحقق من مسار الملف وإتاحته من الخادم.'
            : (error && error.message) || 'حدث خطأ أثناء فتح الكتاب.';
      showError(message);
    } finally {
      loading = false;
      retryButton.disabled = false;
    }
  };

  const revealReader = () => {
    section.hidden = false;
    readButton.setAttribute('aria-expanded', 'true');
    section.scrollIntoView({
      behavior: window.matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth',
      block: 'start'
    });
    if (!pdfDocument) openBook();
  };

  // Capture phase prevents unrelated page handlers from swallowing the Read action.
  document.addEventListener('click', (event) => {
    const target = event.target instanceof Element ? event.target : null;
    if (!target) return;
    if (target.closest('#bookReadButton')) {
      event.preventDefault();
      revealReader();
    } else if (target.closest('#bookReaderStart')) {
      event.preventDefault();
      openBook();
    } else if (target.closest('#bookReaderPrev') && pdfDocument && currentPage > 1) {
      currentPage -= 1;
      renderCurrentPage().catch((error) => showError(error.message));
    } else if (target.closest('#bookReaderNext') && pdfDocument && currentPage < pdfDocument.numPages) {
      currentPage += 1;
      renderCurrentPage().catch((error) => showError(error.message));
    } else if (target.closest('#bookReaderZoomIn') && pdfDocument) {
      zoom = Math.min(2.5, zoom + 0.15);
      renderCurrentPage().catch((error) => showError(error.message));
    } else if (target.closest('#bookReaderZoomOut') && pdfDocument) {
      zoom = Math.max(0.65, zoom - 0.15);
      renderCurrentPage().catch((error) => showError(error.message));
    }
  }, true);

  updateControls();
  console.info('[book-reader] Ready; PDF:', pdfUrl ? pdfUrl.href : 'invalid URL');
})();