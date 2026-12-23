(()=> {
 'use strict';
 const tickers=[...document.querySelectorAll('.global-news-ticker')];
 if(!tickers.length)return;
 const motionQuery=window.matchMedia('(prefers-reduced-motion: reduce)');
 tickers.forEach(ticker=>{
  if(ticker.dataset.tickerInitialized==='true')return;
  const track=ticker.querySelector('.home-news-track');
  const group=ticker.querySelector('.home-news-group:not([aria-hidden="true"])');
  if(!track||!group)return;
  ticker.dataset.tickerInitialized='true';
  let distance=0,offset=0,lastFrame=0,frameId=0,visible=true;
  const speed=38;
  const measure=()=>{
   const width=group.getBoundingClientRect().width;
   if(Number.isFinite(width)&&width>1){
    distance=width;
    offset=offset%distance;
    render();
   }else{
    distance=0;
    offset=0;
    render();
   }
  };
  const render=()=>{track.style.transform='translate3d('+(-offset)+'px,0,0)';};
  const stop=()=>{
   if(frameId){cancelAnimationFrame(frameId);frameId=0;}
   lastFrame=0;
  };
  const shouldRun=()=>!document.hidden&&visible&&!motionQuery.matches&&distance>1;
  const tick=now=>{
   frameId=0;
   if(!shouldRun())return;
   if(lastFrame){
    const delta=Math.min(64,Math.max(0,now-lastFrame));
    offset=(offset+delta*speed/1000)%distance;
    render();
   }
   lastFrame=now;
   frameId=requestAnimationFrame(tick);
  };
  const start=()=>{
   if(!shouldRun()||frameId)return;
   lastFrame=0;
   frameId=requestAnimationFrame(tick);
  };
  const refresh=()=>{
   measure();
   if(motionQuery.matches){stop();offset=0;render();return;}
   start();
  };
  const onVisibility=()=>{
   if(document.hidden)stop();
   else start();
  };
  const onMotionChange=()=>{
   if(motionQuery.matches){stop();offset=0;render();}
   else{measure();start();}
  };
  if('ResizeObserver' in window){
   const observer=new ResizeObserver(measure);
   observer.observe(group);
   observer.observe(ticker);
  }else{
   window.addEventListener('resize',measure,{passive:true});
  }
  if('IntersectionObserver' in window){
   const observer=new IntersectionObserver(entries=>{
    const entry=entries[entries.length-1];
    visible=Boolean(entry&&entry.isIntersecting);
    if(visible)start();else stop();
   },{threshold:0});
   observer.observe(ticker);
  }
  document.addEventListener('visibilitychange',onVisibility);
  if(typeof motionQuery.addEventListener==='function')motionQuery.addEventListener('change',onMotionChange);
  else if(typeof motionQuery.addListener==='function')motionQuery.addListener(onMotionChange);
  if(document.fonts&&document.fonts.ready)document.fonts.ready.then(refresh).catch(()=>{});
  refresh();
 });
})();