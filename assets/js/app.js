(()=>{'use strict';
/* Keep AdSense enabled, but defer third-party execution until after the initial page load. */
const adsenseConfig=document.querySelector('meta[name="adsense-loader"]');
if(adsenseConfig){
  const loadAdsense=()=>{
    if(document.querySelector('script[data-adsense-loaded]'))return;
    const script=document.createElement('script');
    script.async=true;
    script.crossOrigin='anonymous';
    script.src=adsenseConfig.content;
    script.dataset.adsenseLoaded='true';
    document.head.append(script);
  };
  const scheduleAdsense=()=>window.setTimeout(loadAdsense,3000);
  if(document.readyState==='complete')scheduleAdsense();
  else window.addEventListener('load',scheduleAdsense,{once:true});
}
document.querySelectorAll('link[data-late-stylesheet]').forEach(link=>{link.media='all';link.removeAttribute('data-late-stylesheet')});
const $=(selector,root=document)=>root.querySelector(selector);
const $$=(selector,root=document)=>[...root.querySelectorAll(selector)];
document.documentElement.classList.add('dark','js');
const siteIcon=document.querySelector('link[rel~="icon"]')||document.createElement('link');
siteIcon.rel='icon';
siteIcon.type='image/svg+xml';
siteIcon.href='/favicon.svg';
if(!siteIcon.isConnected)document.head.append(siteIcon);
const themeColor=document.querySelector('meta[name="theme-color"]')||document.createElement('meta');
themeColor.name='theme-color';
themeColor.content='#f04416';
if(!themeColor.isConnected)document.head.append(themeColor);
document.querySelectorAll('.header .brand img').forEach(image=>{
  image.src='/assets/brand/larache-logo.svg';
  image.width=62;
  image.height=62;
});


/* Use the single tab bar rendered by Hugo; never remove and recreate it in JavaScript. */
const tabBar=$('.tab-bar');

const menu=$('#menuBtn');
const mobile=$('#mobileNav');
const setMenu=open=>{
  if(!menu||!mobile)return;
  mobile.classList.toggle('open',open);
  if(!open)mobile.querySelectorAll('details[open]').forEach(item=>item.removeAttribute('open'));
  menu.setAttribute('aria-expanded',String(open));
  menu.setAttribute('aria-label',open?'إغلاق القائمة':'فتح القائمة');
  menu.innerHTML=open?'<i class="fa-solid fa-xmark"></i>':'<i class="fa-solid fa-bars"></i>';
};
if(menu&&mobile){
  menu.addEventListener('click',event=>{
    event.stopPropagation();
    setMenu(!mobile.classList.contains('open'));
  });
  mobile.addEventListener('click',event=>{
    if(event.target.closest('a'))setMenu(false);
  });
  document.addEventListener('click',event=>{
    if(mobile.classList.contains('open')&&!mobile.contains(event.target)&&!menu.contains(event.target))setMenu(false);
  });
  document.addEventListener('keydown',event=>{
    if(event.key==='Escape')setMenu(false);
  });
}

/* Keep only one navigation dropdown open and dismiss it on outside click. */
$$('.header .nav-dropdown').forEach(dropdown=>{
  dropdown.addEventListener('toggle',()=>{
    if(dropdown.open){
      $$('.header .nav-dropdown[open]').forEach(other=>{
        if(other!==dropdown)other.removeAttribute('open');
      });
    }
  });
});
document.addEventListener('click',event=>{
  if(!event.target.closest('.header .nav-dropdown')){
    $$('.header .nav-dropdown[open]').forEach(dropdown=>dropdown.removeAttribute('open'));
  }
});

const progress=$('#progress');
if(progress){
  let contentHeight=0;
  let maxScroll=0;
  let framePending=false;
  const update=()=>{
    framePending=false;
    const current=window.scrollY;
    const ratio=maxScroll>0?Math.min(1,Math.max(0,current/maxScroll)):0;
    progress.style.transform='scaleX('+ratio+')';
  };
  const setContentHeight=height=>{
    contentHeight=height;
    maxScroll=Math.max(0,contentHeight-window.innerHeight);
    scheduleUpdate();
  };
  const scheduleUpdate=()=>{
    if(framePending)return;
    framePending=true;
    requestAnimationFrame(update);
  };
  addEventListener('scroll',scheduleUpdate,{passive:true});
  addEventListener('resize',()=>{
    maxScroll=Math.max(0,contentHeight-window.innerHeight);
    scheduleUpdate();
  },{passive:true});
  if('ResizeObserver' in window){
    const observer=new ResizeObserver(entries=>{
      const entry=entries[entries.length-1];
      if(entry)setContentHeight(entry.contentRect.height);
    });
    observer.observe(document.body);
  }else{
    const measure=()=>setContentHeight(document.documentElement.scrollHeight);
    addEventListener('load',measure,{once:true});
    addEventListener('resize',measure,{passive:true});
    requestAnimationFrame(measure);
  }
}

$$('.faq-q').forEach(question=>question.addEventListener('click',()=>{
  const item=question.closest('.faq-item');
  item.classList.toggle('open');
  question.setAttribute('aria-expanded',String(item.classList.contains('open')));
}));

const form=$('#contactForm');
if(form)form.addEventListener('submit',event=>{
  event.preventDefault();
  const data=new FormData(form);
  const name=String(data.get('name')||'').trim();
  const service=String(data.get('service')||'').trim();
  const message=String(data.get('message')||'').trim();
  if(!name||!message){form.reportValidity();return;}
  const text=['مرحباً Larache Web Dev،','الاسم: '+name,'الخدمة: '+service,'التفاصيل: '+message].join('\n');
  window.open('https://wa.me/212783539816?text='+encodeURIComponent(text),'_blank','noopener,noreferrer');
});

const year=$('#year');
if(year)year.textContent=String(new Date().getFullYear());

const path=location.pathname.replace(new RegExp('[/]+$'),'')||'/';
const current=path==='/'?'index.html':path==='/blog'?'blog/index.html':path.split('/').pop();
$$('a',tabBar).forEach(link=>{
  const active=link.dataset.page===current||(link.dataset.page==='blog/index.html'&&['/blog/','/web-development/','/artificial-intelligence/','/digital-marketing/','/productivity/'].some(prefix=>path.startsWith(prefix)))||(link.dataset.page==='books'&&(path==='/books'||path.startsWith('/books/')));
  link.classList.toggle('active',active);
  if(active)link.setAttribute('aria-current','page');
  else link.removeAttribute('aria-current');
});
$$('.navlinks a,.mobile-nav a').forEach(link=>{
  const href=link.getAttribute('href');
  if(href===location.pathname||(href==='/'&&current==='index.html')||(href==='/blog/'&&(path==='/blog'||path.startsWith('/blog/')))){
    link.classList.add('active');
    link.setAttribute('aria-current','page');
  }
});
})();

/* Premium motion: reveal content as it enters view and add a restrained pointer glow. */
(()=>{
  'use strict';
  const motionTargets=[...document.querySelectorAll('.hero-card,.metric,.card,.guide-card,.guide-note,.contact-item,.form,.section-head')];
  const reduceMotion=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if(!reduceMotion&&'IntersectionObserver' in window){
    const revealObserver=new IntersectionObserver(entries=>{
      entries.forEach(entry=>{
        if(entry.isIntersecting){
          entry.target.classList.add('is-visible');
          revealObserver.unobserve(entry.target);
        }
      });
    },{threshold:.10,rootMargin:'0px 0px -35px 0px'});
    motionTargets.forEach((element,index)=>{
      element.classList.add('js-reveal');
      element.style.transitionDelay=Math.min(index%5,4)*55+'ms';
      revealObserver.observe(element);
    });
  }else{
    motionTargets.forEach(element=>element.classList.add('is-visible'));
  }
  if(window.matchMedia('(hover:hover) and (pointer:fine)').matches&&!reduceMotion){
    document.querySelectorAll('.card,.hero-card,.metric,.guide-card,.guide-note,.contact-item').forEach(element=>{
      element.addEventListener('pointermove',event=>{
        const rect=element.getBoundingClientRect();
        element.style.setProperty('--pointer-x',(event.clientX-rect.left)+'px');
        element.style.setProperty('--pointer-y',(event.clientY-rect.top)+'px');
      },{passive:true});
      element.addEventListener('pointerleave',()=>{
        element.style.removeProperty('--pointer-x');
        element.style.removeProperty('--pointer-y');
      },{passive:true});
    });
  }
})();


/* Accessible scroll-to-top and scroll-to-bottom controls. */
(()=>{
  'use strict';
  if(document.querySelector('.scroll-controls'))return;
  const controls=document.createElement('div');
  controls.className='scroll-controls';
  controls.setAttribute('role','group');
  controls.setAttribute('aria-label','أزرار التنقل داخل الصفحة');
  controls.innerHTML=`
    <button class="scroll-control" id="scrollTopBtn" type="button" aria-label="العودة إلى أعلى الصفحة" title="إلى الأعلى">
      <i class="fa-solid fa-arrow-up" aria-hidden="true"></i>
    </button>
    <button class="scroll-control" id="scrollDownBtn" type="button" aria-label="الانتقال إلى أسفل الصفحة" title="إلى الأسفل">
      <i class="fa-solid fa-arrow-down" aria-hidden="true"></i>
    </button>`;
  document.body.append(controls);
  const topButton=controls.querySelector('#scrollTopBtn');
  const downButton=controls.querySelector('#scrollDownBtn');
  const reduceMotion=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const behavior=reduceMotion?'auto':'smooth';
  let contentHeight=0;
  let maxScroll=0;
  let updateFramePending=false;
  const update=()=>{
    updateFramePending=false;
    const current=window.scrollY;
    controls.classList.toggle('visible',maxScroll>120);
    topButton.hidden=current<80;
    downButton.hidden=maxScroll-current<80;
  };
  const setContentHeight=height=>{
    contentHeight=height;
    maxScroll=Math.max(0,contentHeight-window.innerHeight);
    scheduleUpdate();
  };
  const scheduleUpdate=()=>{
    if(updateFramePending)return;
    updateFramePending=true;
    requestAnimationFrame(update);
  };
  topButton.addEventListener('click',()=>window.scrollTo({top:0,behavior}));
  downButton.addEventListener('click',()=>window.scrollTo({top:maxScroll,behavior}));
  window.addEventListener('scroll',scheduleUpdate,{passive:true});
  window.addEventListener('resize',()=>{
    maxScroll=Math.max(0,contentHeight-window.innerHeight);
    scheduleUpdate();
  },{passive:true});
  if('ResizeObserver' in window){
    const observer=new ResizeObserver(entries=>{
      const entry=entries[entries.length-1];
      if(entry)setContentHeight(entry.contentRect.height);
    });
    observer.observe(document.body);
  }else{
    const measure=()=>setContentHeight(document.documentElement.scrollHeight);
    window.addEventListener('load',measure,{once:true});
    window.addEventListener('resize',measure,{passive:true});
    requestAnimationFrame(measure);
  }
})();

/* Progressive "Load more" for the Hugo-paginated article archive. */
(()=>{
  'use strict';
  const button=document.getElementById('loadMoreArticles');
  const grid=document.getElementById('articleGrid');
  const status=document.getElementById('loadMoreStatus');
  const wrapper=document.getElementById('loadMoreWrap');
  if(!button||!grid||!wrapper)return;
  const initialLabel=button.querySelector('.load-more-label')?.textContent||'تحميل المزيد';
  let loading=false;
  button.addEventListener('click',async event=>{
    if(loading||!button.href)return;
    event.preventDefault();
    loading=true;
    button.setAttribute('aria-busy','true');
    button.classList.add('is-loading');
    button.querySelector('.load-more-label').textContent=button.dataset.loadingText||'جارٍ تحميل المقالات...';
    if(status)status.textContent='جارٍ تحميل المقالات...';
    try{
      const response=await fetch(button.href,{headers:{'X-Requested-With':'fetch'},credentials:'same-origin'});
      if(!response.ok)throw new Error('HTTP '+response.status);
      const html=await response.text();
      const parsed=new DOMParser().parseFromString(html,'text/html');
      const nextGrid=parsed.querySelector('#articleGrid');
      if(!nextGrid)throw new Error('Article list not found');
      const newCards=[...nextGrid.querySelectorAll(':scope > article')];
      const activeCategory=new URLSearchParams(location.search).get('category');
      if(activeCategory)newCards.forEach(card=>{card.hidden=!(card.dataset.categories||'').split(',').some(value=>value.trim().toLocaleLowerCase()===activeCategory.trim().toLocaleLowerCase())});
      if(!newCards.length)throw new Error('No additional articles');
      const fragment=document.createDocumentFragment();
      newCards.forEach(card=>fragment.append(document.importNode(card,true)));
      grid.append(fragment);
      grid.dispatchEvent(new CustomEvent('articles:updated'));
      const nextButton=parsed.querySelector('#loadMoreArticles');
      if(nextButton){
        button.href=nextButton.getAttribute('href');
        button.dataset.loadingText=nextButton.dataset.loadingText||'جارٍ تحميل المقالات...';
        button.querySelector('.load-more-label').textContent=initialLabel;
      }else{
        wrapper.remove();
      }
      if(status&&wrapper.isConnected)status.textContent='تم تحميل '+newCards.length+' مقالات إضافية.';
    }catch(error){
      console.error('Load more articles failed:',error);
      button.querySelector('.load-more-label').textContent='تعذر التحميل — أعد المحاولة';
      if(status)status.textContent='تعذر تحميل المقالات. تحقق من الاتصال ثم أعد المحاولة.';
    }finally{
      loading=false;
      if(button.isConnected){
        button.removeAttribute('aria-busy');
        button.classList.remove('is-loading');
      }
    }
  });
})();

/* Progressive load-more controls for every topic taxonomy archive and directory. */
(()=>{'use strict';
 const page=document.querySelector('.topics-directory');
 if(!page)return;
 const targets=[
  ...page.querySelectorAll('.blog-article-grid'),
  ...page.querySelectorAll('.topics-children'),
  ...page.querySelectorAll('.topics-groups')
 ];
 targets.forEach((list,index)=>{
  const items=[...list.children].filter(node=>node.matches('article,.topics-child,.topics-group'));
  const limit=list.classList.contains('topics-groups')?6:8;
  if(items.length<=limit)return;
  items.forEach((item,i)=>{if(i>=limit)item.hidden=true;});
  const wrap=document.createElement('div');
  wrap.className='load-more-wrap taxonomy-load-more';
  const button=document.createElement('button');
  button.type='button';
  button.className='btn btn-primary load-more-btn';
  button.innerHTML='<span class="load-more-label">تحميل المزيد</span><i class="fa-solid fa-arrow-down" aria-hidden="true"></i>';
  const status=document.createElement('p');
  status.className='load-more-status';
  status.setAttribute('role','status');
  status.setAttribute('aria-live','polite');
  button.addEventListener('click',()=>{
   const hidden=items.filter(item=>item.hidden).slice(0,limit);
   hidden.forEach(item=>{item.hidden=false;});
   status.textContent='تم عرض '+hidden.length+' عناصر إضافية.';
   if(!items.some(item=>item.hidden))wrap.remove();
  });
  wrap.append(button,status);
  list.insertAdjacentElement('afterend',wrap);
 });
})();

/* Article category cloud: query-string filters preserve shareable category URLs. */
(()=>{'use strict';
 const params=new URLSearchParams(location.search),category=params.get('category');
 const grid=document.getElementById('articleGrid');
 if(!grid||!category||category==='all')return;
 const cards=[...grid.querySelectorAll('[data-categories]')];let visible=0;
 cards.forEach(card=>{const match=(card.dataset.categories||'').split(',').some(value=>value.trim().toLocaleLowerCase()===category.trim().toLocaleLowerCase());card.hidden=!match;if(match)visible++});
 const heading=document.querySelector('.section-head');
 if(heading&&visible===0){const notice=document.createElement('p');notice.className='category-empty';notice.textContent='لا توجد مقالات في هذا التصنيف حالياً.';grid.after(notice)}
 const status=document.getElementById('loadMoreStatus');if(status)status.textContent='عدد المقالات في هذا التصنيف: '+visible;
 
})();
 
/* Progressive reveal: each article discovery section reveals four more cards per click. */
(()=>{'use strict';
 document.querySelectorAll('[data-discovery-section]').forEach(section=>{
  const button=section.querySelector('.discovery-load-more'),status=section.querySelector('.discovery-status');
  if(!button)return;
  button.addEventListener('click',event=>{
   event.preventDefault();
   const hidden=[...section.querySelectorAll('.discovery-card.is-hidden')].slice(0,4);
   hidden.forEach(card=>{
    const template=card.querySelector('template[data-discovery-card-template]');
    if(template)card.replaceWith(template.content.cloneNode(true));
    else card.remove();
   });
   if(status)status.textContent=hidden.length?'تم عرض '+hidden.length+' مقالات إضافية.':'لا توجد مقالات أخرى.';
   if(!section.querySelector('.discovery-card.is-hidden'))button.remove();
  });
 });
})();

/* Search, sort and category filtering for the archive; works with progressively loaded cards. */
(()=>{'use strict';
 const grid=document.getElementById('articleGrid');
 if(!grid)return;
 const search=document.getElementById('articleSearch');
 const sort=document.getElementById('articleSort');
 const query=new URLSearchParams(location.search).get('q');
 if(search&&query)search.value=query;
 const status=document.getElementById('articleFilterStatus');
 const empty=document.getElementById('articleNoResults');
 const category=new URLSearchParams(location.search).get('category')||'';
 const normalize=value=>String(value||'').toLocaleLowerCase('ar').normalize('NFKC').trim();
 const apply=()=>{
  const term=normalize(search?.value),cards=[...grid.querySelectorAll(':scope > article')];
  const visible=[];
  cards.forEach(card=>{
   const categories=(card.dataset.categories||'').split(',').map(normalize);
   const matchesCategory=!category||categories.includes(normalize(category));
   const matchesTerm=!term||normalize(card.textContent).includes(term);
   card.hidden=!(matchesCategory&&matchesTerm);
   if(!card.hidden)visible.push(card);
  });
  const mode=sort?.value||'newest';
  visible.sort((a,b)=>{
   const at=a.querySelector('h2')?.textContent.trim()||'',bt=b.querySelector('h2')?.textContent.trim()||'';
   if(mode==='title')return at.localeCompare(bt,'ar');
   const ad=Date.parse(a.dataset.date||'')||0,bd=Date.parse(b.dataset.date||'')||0;
   return mode==='oldest'?ad-bd:bd-ad;
  });
  visible.forEach(card=>grid.append(card));
  if(status)status.textContent='عرض '+visible.length+' من '+cards.length+' مقالات محمّلة'+(category?' ضمن تصنيف '+category:'')+'.';
  if(empty)empty.hidden=visible.length!==0;
 };
 search?.addEventListener('input',apply);
 sort?.addEventListener('change',apply);
 grid.addEventListener('articles:updated',apply);
 apply();
})();


/* Global homepage search spans regular content and Hugo taxonomy terms. */
(()=>{'use strict';
 const form=document.querySelector('.home-sidebar-search-form');
 const input=document.getElementById('home-sidebar-search');
 const output=document.getElementById('home-global-search-results');
 if(!form||!input||!output)return;
 let indexPromise;
 const normalize=value=>String(value||'').toLocaleLowerCase('ar').normalize('NFKC').trim();
 const loadIndex=()=>indexPromise||(indexPromise=fetch('/search-index.json',{credentials:'same-origin'}).then(response=>{if(!response.ok)throw new Error('Search index unavailable');return response.json()}).catch(error=>{indexPromise=null;throw error}));
 const render=(items,term)=>{
  output.replaceChildren();
  const heading=document.createElement('p');heading.className='home-search-status';heading.textContent=items.length?'نتائج البحث عن «'+term+'» ('+items.length+')':'لا توجد نتائج مطابقة في محتوى الموقع.';output.append(heading);
  items.slice(0,12).forEach(item=>{
   const link=document.createElement('a');link.className='home-search-result';link.href=item.url;
   const title=document.createElement('strong');title.textContent=item.title;
   const type=document.createElement('small');type.textContent=item.type;
   link.append(title,type);output.append(link);
  });
  output.hidden=false;
 };
 form.addEventListener('submit',async event=>{
  event.preventDefault();
  const term=input.value.trim();
  if(!term){input.focus();return;}
  output.hidden=false;output.textContent='جارٍ البحث في محتوى الموقع...';
  try{
   const index=await loadIndex(),needle=normalize(term);
   const results=index.map(item=>({item,haystack:normalize([item.title,item.type,item.terms,item.text].join(' '))}))
    .filter(entry=>entry.haystack.includes(needle))
    .sort((a,b)=>Number(normalize(b.item.title).includes(needle))-Number(normalize(a.item.title).includes(needle)))
    .map(entry=>entry.item);
   render(results,term);
  }catch(error){output.textContent='تعذر تحميل فهرس البحث. أعد المحاولة بعد قليل.';console.error(error);}
 });
})();

/* Progressive video library: reveal six more videos on demand. */
(()=>{'use strict';
 const button=document.querySelector('[data-video-load-more]');
 const grid=document.getElementById('videoLibraryGrid');
 if(!button||!grid)return;
 const status=document.querySelector('[data-video-more-status]');
 const label=button.querySelector('[data-video-more-label]');
 button.addEventListener('click',()=>{
  const hidden=[...grid.querySelectorAll('[data-video-hidden="true"]')].slice(0,6);
  hidden.forEach(card=>{card.hidden=false;card.removeAttribute('data-video-hidden');});
  const remaining=grid.querySelector('[data-video-hidden="true"]');
  button.setAttribute('aria-expanded',remaining?'false':'true');
  if(status)status.textContent=hidden.length?'تم عرض '+hidden.length+' فيديوهات إضافية.':'';
  if(!remaining){button.remove();return;}
  if(label)label.textContent='مشاهدة المزيد';
 });
})();
