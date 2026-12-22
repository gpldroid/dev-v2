(()=>{
 'use strict';
 const tickers=[...document.querySelectorAll('.global-news-ticker')];
 if(!tickers.length)return;
 const reducedMotion=window.matchMedia('(prefers-reduced-motion: reduce)');
 tickers.forEach(ticker=>{
  const track=ticker.querySelector('.home-news-track');
  const group=ticker.querySelector('.home-news-group:not([aria-hidden="true"])');
  if(!track||!group)return;
  let animation=null,frame=0,observer=null;
  const cancel=()=>{if(animation){animation.cancel();animation=null;}};
  const setStatic=()=>{cancel();track.style.animation='none';track.style.transform='translate3d(0,0,0)';};
  const sync=()=>{
   cancelAnimationFrame(frame);
   frame=requestAnimationFrame(()=>{
    if(!ticker.isConnected)return;
    if(reducedMotion.matches||document.hidden){setStatic();return;}
    const distance=Math.ceil(group.getBoundingClientRect().width);
    if(!Number.isFinite(distance)||distance<=1){setStatic();return;}
    track.style.transform='';
    if(typeof track.animate==='function'){
     track.style.animation='none';
     animation=track.animate(
      [{transform:'translate3d(0,0,0)'},{transform:'translate3d(-'+distance+'px,0,0)'}],
      {duration:Math.max(18000,distance/38*1000),iterations:Infinity,easing:'linear'}
     );
    }else{
     track.style.animation='';
     track.style.setProperty('--ticker-distance',distance+'px');
     track.style.animationDuration=Math.max(18,distance/38)+'s';
    }
   });
  };
  const onVisibility=()=>{if(document.hidden){if(animation)animation.pause();else setStatic();}else sync();};
  if('ResizeObserver' in window){observer=new ResizeObserver(sync);observer.observe(group);}
  window.addEventListener('resize',sync,{passive:true});
  document.addEventListener('visibilitychange',onVisibility);
  if(typeof reducedMotion.addEventListener==='function')reducedMotion.addEventListener('change',sync);
  else reducedMotion.addListener(sync);
  if(document.fonts&&document.fonts.ready)document.fonts.ready.then(sync).catch(()=>{});
  sync();
 });
})();
