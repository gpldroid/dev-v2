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


const mountTabBar=()=>{
  $$('.tab-bar').forEach(element=>element.remove());
  const template=document.createElement('template');
  template.innerHTML=`<nav class="tab-bar" aria-label="التنقل السريع">
    <a href="/" data-page="index.html"><i class="fa-solid fa-house" aria-hidden="true"></i><span>الرئيسية</span></a>
    <a href="/services.html" data-page="services.html"><i class="fa-solid fa-code" aria-hidden="true"></i><span>الخدمات</span></a>
    <a href="/platforms.html" data-page="platforms.html"><i class="fa-solid fa-layer-group" aria-hidden="true"></i><span>المنصات</span></a>
    <a href="/books/" data-page="books"><i class="fa-solid fa-book-open" aria-hidden="true"></i><span>الكتب</span></a>
    <a href="/blog/" data-page="blog/index.html"><i class="fa-solid fa-newspaper" aria-hidden="true"></i><span>المقالات</span></a>
    <a href="/tools/" data-page="tools"><i class="fa-solid fa-screwdriver-wrench" aria-hidden="true"></i><span>الأدوات</span></a>
  </nav>`;
  document.body.append(template.content.cloneNode(true));
  return $('.tab-bar');
};
const tabBar=mountTabBar();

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
  const update=()=>{
    const max=document.documentElement.scrollHeight-innerHeight;
    progress.style.width=(max>0?scrollY/max*100:0)+'%';
  };
  addEventListener('scroll',update,{passive:true});
  update();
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
  const active=link.dataset.page===current||(link.dataset.page==='blog/index.html'&&path.startsWith('/blog/'))||(link.dataset.page==='books'&&(path==='/books'||path.startsWith('/books/')));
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
  const update=()=>{
    const maxScroll=Math.max(0,document.documentElement.scrollHeight-window.innerHeight);
    const current=window.scrollY||document.documentElement.scrollTop;
    controls.classList.toggle('visible',maxScroll>120);
    topButton.hidden=current<80;
    downButton.hidden=maxScroll-current<80;
  };
  topButton.addEventListener('click',()=>window.scrollTo({top:0,behavior}));
  downButton.addEventListener('click',()=>window.scrollTo({top:document.documentElement.scrollHeight,behavior}));
  window.addEventListener('scroll',update,{passive:true});
  window.addEventListener('resize',update,{passive:true});
  if('ResizeObserver' in window){
    const observer=new ResizeObserver(update);
    observer.observe(document.body);
  }
  update();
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
   hidden.forEach(card=>{card.classList.remove('is-hidden');card.removeAttribute('aria-hidden')});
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


/* Accessible, responsive latest-articles ticker. */
(()=>{
  'use strict';
  const initNewsTicker=()=>{
    document.querySelectorAll('.home-news').forEach(ticker=>{
      const track=ticker.querySelector('.home-news-track');
      const windowEl=ticker.querySelector('.home-news-window');
      const first=track&&track.querySelector('.home-news-group');
      if(!track||!windowEl||!first)return;

      const markClone=group=>{
        group.setAttribute('aria-hidden','true');
        group.querySelectorAll('a,button,[tabindex]').forEach(el=>el.setAttribute('tabindex','-1'));
        group.querySelectorAll('a').forEach(el=>el.removeAttribute('href'));
      };
      let groups=[...track.querySelectorAll('.home-news-group')];
      groups.slice(1).forEach(markClone);
      const sync=()=>{
        const distance=Math.ceil(first.getBoundingClientRect().width);
        const viewport=Math.ceil(windowEl.getBoundingClientRect().width);
        if(!distance||!viewport)return;

        /* Keep enough duplicate content to cover the viewport throughout the loop. */
        while(track.scrollWidth < viewport + distance){
          const clone=first.cloneNode(true);
          markClone(clone);
          track.appendChild(clone);
        }
        track.style.setProperty('--home-ticker-shift',distance+'px');
        const seconds=Math.max(22,Math.min(55,distance/42));
        if(track.dataset.tickerDuration!==String(seconds)){
          track.style.animationDuration=seconds+'s';
          track.dataset.tickerDuration=String(seconds);
        }
        track.classList.add('home-news-ready');
      };

      sync();
      if('ResizeObserver' in window){
        const observer=new ResizeObserver(sync);
        observer.observe(first);
        observer.observe(windowEl);
      }else{
        window.addEventListener('resize',sync,{passive:true});
      }
      if(document.fonts&&document.fonts.ready)document.fonts.ready.then(sync).catch(()=>{});
    });
  };
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',initNewsTicker,{once:true});
  else initNewsTicker();
})();
