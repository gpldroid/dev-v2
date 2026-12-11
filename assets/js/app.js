(()=>{'use strict';
const $=(selector,root=document)=>root.querySelector(selector);
const $$=(selector,root=document)=>[...root.querySelectorAll(selector)];
document.documentElement.classList.add('dark');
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
    <a href="/guides.html" data-page="guides.html"><i class="fa-solid fa-book-open" aria-hidden="true"></i><span>الأدلة</span></a>
    <a href="/blog/" data-page="blog/index.html"><i class="fa-solid fa-newspaper" aria-hidden="true"></i><span>المقالات</span></a>
    <a href="/contact.html" data-page="contact.html"><i class="fa-solid fa-message" aria-hidden="true"></i><span>تواصل</span></a>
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
  const active=link.dataset.page===current||(link.dataset.page==='blog/index.html'&&path.startsWith('/blog/'));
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
