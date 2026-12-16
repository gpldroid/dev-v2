(()=>{'use strict';
const section=document.getElementById('book-reader');
if(!section)return;
const $=id=>document.getElementById(id);
const rawPdfURL=section.dataset.bookPdf||'';
const start=$('bookReaderStart'),prev=$('bookReaderPrev'),next=$('bookReaderNext');
const zoomOut=$('bookReaderZoomOut'),zoomIn=$('bookReaderZoomIn');
const pageLabel=$('bookReaderPage'),status=$('bookReaderStatus');
const wrap=$('bookReaderCanvasWrap'),canvas=$('bookReaderCanvas'),errorBox=$('bookReaderError');
const ctx=canvas.getContext('2d',{alpha:false});
const VERSION='3.11.174',CDN='https://cdnjs.cloudflare.com/ajax/libs/pdf.js/'+VERSION+'/';
let pdf=null,page=1,scale=1,loading=false,rendering=null,renderToken=0,resizeObserver=null;
let pdfURL='';
try{pdfURL=new URL(rawPdfURL,document.baseURI).href}catch{}
const say=(message,isError=false)=>{status.textContent=message;status.classList.toggle('is-error',isError)};
const controls=()=>{pageLabel.textContent=pdf?page+' / '+pdf.numPages:'— / —';prev.disabled=!pdf||page<=1;next.disabled=!pdf||page>=pdf.numPages;zoomIn.disabled=zoomOut.disabled=!pdf};
const fail=message=>{errorBox.hidden=false;errorBox.textContent=message;say(message,true);start.disabled=false;start.textContent='إعادة المحاولة'};
function loadScript(src){return new Promise((resolve,reject)=>{if(window.pdfjsLib)return resolve();const old=document.querySelector('script[data-pdfjs]');if(old){old.addEventListener('load',resolve,{once:true});old.addEventListener('error',()=>reject(Error('تعذر تحميل مكتبة قارئ PDF.')),{once:true});return}const script=document.createElement('script');script.src=src;script.async=true;script.dataset.pdfjs='true';script.onload=resolve;script.onerror=()=>reject(Error('تعذر تحميل مكتبة PDF.js من شبكة التوزيع.'));document.head.append(script)})}
async function renderPage(){
 if(!pdf)return;
 const token=++renderToken;
 if(rendering){try{rendering.cancel()}catch{}}
 const current=await pdf.getPage(page);
 const available=Math.max(260,wrap.clientWidth-32);
 const base=current.getViewport({scale:1});
 const fit=Math.min(1.65,available/base.width);
 const viewport=current.getViewport({scale:fit*scale});
 const dpr=Math.min(window.devicePixelRatio||1,2);
 canvas.width=Math.ceil(viewport.width*dpr);canvas.height=Math.ceil(viewport.height*dpr);
 canvas.style.width=Math.floor(viewport.width)+'px';canvas.style.height=Math.floor(viewport.height)+'px';
 rendering=current.render({canvasContext:ctx,viewport,transform:[dpr,0,0,dpr,0,0]});
 try{await rendering.promise;if(token!==renderToken)return;rendering=null;controls();say('تم تحميل ملف PDF وعرض الصفحة الأولى بنجاح.');}
 catch(e){if(e?.name!=='RenderingCancelledException')throw e;}
}
async function openBook(){
 if(loading)return;
 if(!pdfURL||!new URL(pdfURL).pathname.toLowerCase().endsWith('.pdf')){fail('رابط ملف PDF غير صالح. راجع قيمة pdf_file في بيانات الكتاب.');return}
 loading=true;start.disabled=true;start.textContent='جارٍ تحميل الكتاب…';errorBox.hidden=true;wrap.hidden=false;say('جارٍ جلب ملف PDF المحدد للكتاب…');
 try{
  await loadScript(CDN+'pdf.min.js');
  if(!window.pdfjsLib)throw Error('لم يتم تهيئة PDF.js.');
  window.pdfjsLib.GlobalWorkerOptions.workerSrc=CDN+'pdf.worker.min.js';
  const task=window.pdfjsLib.getDocument({url:pdfURL});
  pdf=await task.promise;page=1;scale=1;controls();
  await renderPage();
  start.textContent='إعادة تحميل الكتاب';
  if('ResizeObserver'in window){resizeObserver?.disconnect();resizeObserver=new ResizeObserver(()=>{if(pdf&&!rendering)renderPage().catch(e=>fail(e.message))});resizeObserver.observe(wrap)}
 }catch(e){
  const message=e?.name==='MissingPDFException'?'ملف PDF غير موجود في المسار المحدد: '+pdfURL:e?.name==='InvalidPDFException'?'الملف الموجود في المسار ليس PDF صالحاً.':/fetch|network|CORS/i.test(e?.message||'')?'تعذر جلب ملف PDF من '+pdfURL+'. تحقق من استجابة الخادم وإتاحة الملف.':e?.message||'حدث خطأ أثناء فتح الكتاب.';
  fail(message);
 }finally{loading=false;start.disabled=false}
}
start.addEventListener('click',openBook);
prev.addEventListener('click',()=>{if(page>1){page--;renderPage().catch(e=>fail(e.message))}});
next.addEventListener('click',()=>{if(pdf&&page<pdf.numPages){page++;renderPage().catch(e=>fail(e.message))}});
zoomIn.addEventListener('click',()=>{scale=Math.min(2.5,scale+.15);renderPage().catch(e=>fail(e.message))});
zoomOut.addEventListener('click',()=>{scale=Math.max(.65,scale-.15);renderPage().catch(e=>fail(e.message))});
controls();
openBook().catch(e=>fail(e.message));
})();