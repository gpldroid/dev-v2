(()=>{'use strict';
const section=document.getElementById('book-reader');
if(!section)return;
const $=id=>document.getElementById(id);
const rawPdfURL=section.dataset.bookPdf||'';
const readButton=$('bookReadButton'),start=$('bookReaderStart');
const prev=$('bookReaderPrev'),next=$('bookReaderNext');
const zoomOut=$('bookReaderZoomOut'),zoomIn=$('bookReaderZoomIn');
const pageLabel=$('bookReaderPage'),status=$('bookReaderStatus');
const wrap=$('bookReaderCanvasWrap'),canvas=$('bookReaderCanvas'),errorBox=$('bookReaderError');
const ctx=canvas?.getContext('2d',{alpha:false});
const VERSION='3.11.174',CDN='https://cdnjs.cloudflare.com/ajax/libs/pdf.js/'+VERSION+'/';
let pdf=null,page=1,scale=1,loading=false,renderTask=null,renderToken=0,resizeObserver=null,loadingTask=null;
let pdfURL='';
try{pdfURL=new URL(rawPdfURL,document.baseURI).href}catch{}
const say=(message,isError=false)=>{status.textContent=message;status.classList.toggle('is-error',isError)};
const controls=()=>{pageLabel.textContent=pdf?page+' / '+pdf.numPages:'— / —';prev.disabled=!pdf||page<=1;next.disabled=!pdf||page>=pdf.numPages;zoomIn.disabled=zoomOut.disabled=!pdf};
const showFallback=message=>{
 pdf=null;
 wrap.hidden=true;
 errorBox.textContent=message;
 errorBox.hidden=false;
 start.hidden=false;
 start.disabled=false;
 say(message,true);
};
function loadScript(src){
 if(window.pdfjsLib)return Promise.resolve();
 return new Promise((resolve,reject)=>{
  let script=document.querySelector('script[data-pdfjs]');
  if(script){
   if(script.dataset.loaded==='true')return resolve();
   script.addEventListener('load',resolve,{once:true});
   script.addEventListener('error',()=>reject(Error('تعذر تحميل مكتبة PDF.js.')),{once:true});
   return;
  }
  script=document.createElement('script');script.src=src;script.async=true;script.crossOrigin='anonymous';script.dataset.pdfjs='true';
  script.onload=()=>{script.dataset.loaded='true';resolve()};
  script.onerror=()=>reject(Error('تعذر تحميل مكتبة PDF.js من شبكة التوزيع.'));
  document.head.append(script);
 });
}
async function renderPage(){
 if(!pdf||!ctx)return;
 const token=++renderToken;
 if(renderTask){try{renderTask.cancel()}catch{}renderTask=null}
 const current=await pdf.getPage(page);
 if(token!==renderToken)return;
 const available=Math.max(260,wrap.clientWidth-32);
 const base=current.getViewport({scale:1});
 const fit=Math.min(1.65,available/base.width);
 const viewport=current.getViewport({scale:fit*scale});
 const dpr=Math.min(window.devicePixelRatio||1,1.75);
 canvas.width=Math.ceil(viewport.width*dpr);canvas.height=Math.ceil(viewport.height*dpr);
 canvas.style.width=Math.floor(viewport.width)+'px';canvas.style.height=Math.floor(viewport.height)+'px';
 const task=current.render({canvasContext:ctx,viewport,transform:[dpr,0,0,dpr,0,0]});
 renderTask=task;
 try{
  await task.promise;
  if(token!==renderToken)return;
  renderTask=null;controls();
  say('تم عرض الصفحة '+page+' من الكتاب.');
 }catch(error){
  if(error?.name!=='RenderingCancelledException')throw error;
 }
}
async function openBook(){
 if(loading||pdf)return;
 if(!pdfURL||!new URL(pdfURL).pathname.toLowerCase().endsWith('.pdf')){
  showFallback('رابط ملف PDF غير صالح. راجع قيمة pdf_file في بيانات الكتاب.');return;
 }
 loading=true;start.disabled=true;start.hidden=true;errorBox.hidden=true;wrap.hidden=false;
 say('جارٍ تحميل عارض PDF والصفحة الأولى…');
 try{
  await loadScript(CDN+'pdf.min.js');
  if(!window.pdfjsLib)throw Error('لم يتم تهيئة PDF.js.');
  window.pdfjsLib.GlobalWorkerOptions.workerSrc=CDN+'pdf.worker.min.js';
  loadingTask=window.pdfjsLib.getDocument({
   url:pdfURL,
   rangeChunkSize:65536,
   disableStream:true,
   disableAutoFetch:true,
   isEvalSupported:false
  });
  loadingTask.onProgress=progress=>{
   if(progress.total){
    const percent=Math.min(100,Math.round(progress.loaded/progress.total*100));
    say('جارٍ جلب بيانات الكتاب… '+percent+'%');
   }else say('جارٍ جلب بيانات الكتاب…');
  };
  pdf=await loadingTask.promise;
  page=1;scale=1;controls();
  await renderPage();
  start.hidden=true;
  if('ResizeObserver'in window){
   resizeObserver?.disconnect();
   resizeObserver=new ResizeObserver(()=>{
    if(pdf&&!renderTask)renderPage().catch(error=>showFallback(error.message));
   });
   resizeObserver.observe(wrap);
  }
 }catch(error){
  const message=error?.name==='MissingPDFException'?'ملف PDF غير موجود في المسار المحدد.':
   error?.name==='InvalidPDFException'?'الملف الموجود في المسار ليس PDF صالحاً.':
   /fetch|network|CORS|Unexpected server response/i.test(error?.message||'')?'تعذر جلب ملف PDF. تحقق من إتاحة المسار واستجابة الخادم لطلبات النطاقات الجزئية (HTTP Range).':
   error?.message||'حدث خطأ أثناء فتح الكتاب.';
  showFallback(message);
 }finally{loading=false;start.disabled=false}
}
readButton?.addEventListener('click',()=>{
 section.hidden=false;
 readButton.setAttribute('aria-expanded','true');
 readButton.disabled=true;
 section.scrollIntoView({behavior:window.matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth',block:'start'});
 openBook();
});
start.addEventListener('click',openBook);
prev.addEventListener('click',()=>{if(page>1){page--;renderPage().catch(error=>showFallback(error.message))}});
next.addEventListener('click',()=>{if(pdf&&page<pdf.numPages){page++;renderPage().catch(error=>showFallback(error.message))}});
zoomIn.addEventListener('click',()=>{scale=Math.min(2.5,scale+.15);renderPage().catch(error=>showFallback(error.message))});
zoomOut.addEventListener('click',()=>{scale=Math.max(.65,scale-.15);renderPage().catch(error=>showFallback(error.message))});
controls();
})();
