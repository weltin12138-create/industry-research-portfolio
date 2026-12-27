// Fade the one fixed backdrop in direct proportion to native scroll distance.
(() => {
  const main=document.querySelector('.home-main');
  const stage=main?.querySelector('.home-stage');
  const art=stage?.querySelector('[data-hero-backdrop]');
  const shelf=main?.querySelector('#library');
  if(!art || !shelf || !window.matchMedia) return;
  const reduce=matchMedia('(prefers-reduced-motion: reduce)');
  const forced=matchMedia('(forced-colors: active)');
  let raf=0, dirty=true, end=1, last=-1;
  const paint=() => {
    raf=0;
    if(reduce.matches || forced.matches) {
      main.removeAttribute('data-drawer-ready'); main.removeAttribute('data-drawer-state');
      art.style.removeProperty('--drawer-alpha');
      last=-1; dirty=true; return;
    }
    const y=Math.max(0,window.scrollY);
    if(dirty) {
      const height=Math.max(1,document.documentElement.clientHeight);
      const top=shelf.getBoundingClientRect().top+window.scrollY;
      end=Math.max(1,top-Math.min(80,height*.10));
      dirty=false; last=-1;
    }
    const raw=Math.max(0,Math.min(1,y/end));
    if(raw===last) return;
    // Photo, tint and live rays all inherit this one opacity. Keep their viewport
    // coordinates unchanged, and avoid rounding small positive opacity to zero.
    art.style.setProperty('--drawer-alpha',String(1-raw));
    main.dataset.drawerState=raw===1?'closed':raw===0?'open':'drawing';
    main.dataset.drawerReady='';
    last=raw;
  };
  const schedule=() => { if(!raf) raf=requestAnimationFrame(paint); };
  const measure=() => { dirty=true; schedule(); };
  addEventListener('scroll',schedule,{passive:true});
  addEventListener('resize',measure,{passive:true});
  addEventListener('pageshow',measure);
  if(window.ResizeObserver) { const ro=new ResizeObserver(measure); ro.observe(stage); }
  document.fonts?.ready.then(measure);
  for(const q of [reduce,forced]) q.addEventListener?.('change',measure);
  paint();
})();
