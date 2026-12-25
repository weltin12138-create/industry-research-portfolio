(() => {
  'use strict';
  const menus=[...document.querySelectorAll('details[data-nav]')];
  let timer=0;
  const closeOthers=(menu)=>menus.forEach(m=>{if(m!==menu)m.open=false;});
  menus.forEach(m=>{
    m.addEventListener('toggle',()=>{if(m.open)closeOthers(m);});
    m.addEventListener('pointerenter',e=>{
      if(e.pointerType!=='mouse'||m.classList.contains('nav-mobile'))return;
      clearTimeout(timer);closeOthers(m);m.open=true;
    });
    m.addEventListener('pointerleave',e=>{
      if(e.pointerType!=='mouse'||m.classList.contains('nav-mobile'))return;
      clearTimeout(timer);timer=setTimeout(()=>{if(!m.contains(document.activeElement))m.open=false;},160);
    });
    m.addEventListener('focusout',()=>queueMicrotask(()=>{if(!m.contains(document.activeElement)&&!m.matches(':hover'))m.open=false;}));
    m.addEventListener('keydown',e=>{if(e.key==='Escape'&&m.open){e.preventDefault();m.open=false;m.querySelector('summary').focus();}});
    m.querySelectorAll('a').forEach(a=>a.addEventListener('click',()=>{m.open=false;}));
  });
  document.addEventListener('pointerdown',e=>{if(!menus.some(m=>m.contains(e.target)))closeOthers(null);});
  window.addEventListener('resize',()=>menus.forEach(m=>{if(!m.getClientRects().length)m.open=false;}));
  // A hover/focus summary is dismissible without moving the pointer or losing keyboard focus.
  const summaries=[...document.querySelectorAll('.card:has(.card-peek)')];
  summaries.forEach(card=>{
    card.addEventListener('pointerleave',()=>{if(!card.contains(document.activeElement))delete card.dataset.peekDismissed;});
    card.addEventListener('pointerenter',()=>{delete card.dataset.peekDismissed;});
    card.addEventListener('focusout',()=>queueMicrotask(()=>{if(!card.contains(document.activeElement)&&!card.matches(':hover'))delete card.dataset.peekDismissed;}));
  });
  document.addEventListener('keydown',e=>{
    if(e.key!=='Escape')return;
    const active=summaries.find(c=>c.contains(document.activeElement))||summaries.find(c=>c.matches(':hover'));
    if(active){active.dataset.peekDismissed='true';}
  });
  // Short exposure transitions, without hiding content before it is available.
  if('IntersectionObserver' in window&&!matchMedia('(prefers-reduced-motion: reduce)').matches){
    const ob=new IntersectionObserver(entries=>entries.forEach(e=>{if(e.isIntersecting){e.target.classList.add('entry-motion');ob.unobserve(e.target);}}),{threshold:.08});
    document.querySelectorAll('.card,.insight-intro,.resource-box').forEach(x=>ob.observe(x));
  }
})();
