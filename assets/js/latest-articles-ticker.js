(()=> {
 'use strict';
 const tickers=[...document.querySelectorAll('.global-news-ticker')];
 if(!tickers.length)return;
 const reducedMotion=window.matchMedia('(prefers-reduced-motion: reduce)');
 tickers.forEach(ticker=>{
  if(ticker.dataset.tickerInitialized==='true')return;
  const track=ticker.querySelector('.home-news-track');
  const group=ticker.querySelector('.home-news-group:not([aria-hidden="true"])');
  if(!track||!group)return;
  ticker.dataset.tickerInitialized='true';
  let animation=null,lastDistance=0,frame=0;
  const stop=()=>{
   if(animation){animation.cancel();animation=null;}
   track.style.animation='none';
   track.style.transform='translate3d(0,0,0)';
  };
  const sync=()=>{
   cancelAnimationFrame(frame);
   frame=requestAnimationFrame(()=>{
    if(!ticker.isConnected)return;
    if(reducedMotion.matches){stop();return;}
    const distance=Math.ceil(group.getBoundingClientRect().width);
    if(!Number.isFinite(distance)||distance<=1){stop();lastDistance=0;return;}
    if(distance===lastDistance&&animation)return;
    lastDistance=distance;
    if(animation){animation.cancel();animation=null;}
    track.style.animation='none';
    track.style.transform='';
    const duration=Math.max(18000,distance/38*1000);
    if(typeof track.animate==='function'){
     animation=track.animate(
      [{transform:'translate3d(0,0,0)'},{transform:'translate3d(-'+distance+'px,0,0)'}],
      {duration,iterations:Infinity,easing:'linear'}
     );
     if(document.hidden)animation.pause();
    }else{
     track.style.setProperty('--ticker-distance',distance+'px');
     track.style.animation='homeTicker '+Math.max(18,distance/38)+'s linear infinite';
     if(document.hidden)track.style.animationPlayState='paused';
     else track.style.animationPlayState='running';
    }
   });
  };
  const onVisibility=()=>{
   if(document.hidden){if(animation)animation.pause();else track.style.animationPlayState='paused';}
   else if(reducedMotion.matches){stop();}
   else if(animation){animation.play();}
   else{track.style.animationPlayState='running';sync();}
  };
  if('ResizeObserver' in window){
   const observer=new ResizeObserver(sync);
   observer.observe(group);
  }
  window.addEventListener('resize',sync,{passive:true});
  document.addEventListener('visibilitychange',onVisibility);
  if(typeof reducedMotion.addEventListener==='function')reducedMotion.addEventListener('change',sync);
  else if(typeof reducedMotion.addListener==='function')reducedMotion.addListener(sync);
  if(document.fonts&&document.fonts.ready)document.fonts.ready.then(sync).catch(()=>{});
  sync();
 });
})();
