(()=>{'use strict';
const $=(selector,root=document)=>root.querySelector(selector);
const $$=(selector,root=document)=>[...root.querySelectorAll(selector)];
document.documentElement.classList.add('dark');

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
  const text=['مرحباً Larache Web Dev،','الاسم: '+name,'الخدمة: '+service,'التفاصيل: '+message].join('\\n');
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
})();),'')||'/';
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