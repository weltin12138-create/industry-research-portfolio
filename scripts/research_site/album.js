(() => {
  'use strict';
  const album = document.querySelector('[data-album]');
  if (!album) return;
  const viewport = album.querySelector('.album-window'), track=album.querySelector('.album-track');
  const originals = [...track.querySelectorAll('[data-album-slide]')], n=originals.length;
  if (n < 2) return;
  const controls=album.querySelector('.album-controls'), dots=[...album.querySelectorAll('[data-album-go]')];
  const play=album.querySelector('[data-album-play]'), status=album.querySelector('[data-album-status]');
  const reduced=window.matchMedia('(prefers-reduced-motion: reduce)');
  let index=n, busy=false, playing=!reduced.matches, hovering=false, focusing=false, timer=0, finishTimer=0;
  let pending=0, touchStart=null, suppressClickUntil=0, overrideHover=false,overrideFocus=false;
  const mod = k => ((k % n) + n) % n;
  const cloneGroup=() => {
    const f=document.createDocumentFragment();
    originals.forEach(x=>{
      const clone=x.cloneNode(true);
      clone.dataset.albumClone='true';
      clone.querySelector('img')?.removeAttribute('loading');
      f.appendChild(clone);
    });
    return f;
  };
  // Two identical neighbor strips make wrapping a continuation of the same physical motion.
  track.prepend(cloneGroup());
  track.append(cloneGroup());
  const slides=[...track.querySelectorAll('[data-album-slide]')];
  slides.forEach(x => {
    const img=x.querySelector('img'); img.draggable=false; img.removeAttribute('loading');
  });
  album.classList.add('is-enhanced');controls.hidden=false;album.querySelector('.album-edges').hidden=false;
  function show(manual=false){
    const moveFocus=track.contains(document.activeElement);
    slides.forEach((s,k)=>{
      const current=k===index;
      s.classList.toggle('is-current',current);
      s.classList.toggle('is-neighbor',Math.abs(k-index)===1);
      s.classList.toggle('is-previous',k===index-1);
      s.classList.toggle('is-next',k===index+1);
      s.setAttribute('aria-hidden',String(!current));
      s.querySelector('a').tabIndex=current?0:-1;
    });
    dots.forEach((d,k)=>d.setAttribute('aria-current',String(k===mod(index-n))));
    album.dataset.activeIndex=String(mod(index-n));
    if(moveFocus)slides[index].querySelector('a').focus({preventScroll:true});
    status.setAttribute('aria-live',manual?'polite':'off');
    status.textContent=originals[mod(index-n)].querySelector('.album-photo').getAttribute('aria-label');
  }
  function position(animate){
    const current=slides[index];
    const moving=animate && !reduced.matches;
    track.classList.toggle('is-sliding',moving);
    if(!moving)track.classList.add('is-snapping');
    const left=viewport.clientWidth/2-(current.offsetLeft+current.offsetWidth/2);
    track.style.transform='translate3d('+left+'px,0,0)';
    if (!moving){track.getBoundingClientRect();track.classList.remove('is-snapping');}
  }
  function updatePlay(){
    play.setAttribute('aria-label',playing?play.dataset.pauseLabel:play.dataset.playLabel);
    play.querySelector('[data-pause-icon]').toggleAttribute('hidden',!playing);
    play.querySelector('[data-play-icon]').toggleAttribute('hidden',playing);
    album.dataset.playing=String(playing);
  }
  function schedule(){
    clearTimeout(timer);
    if (!playing || (hovering && !overrideHover) || (focusing && !overrideFocus) || document.hidden || busy) return;
    timer=setTimeout(()=>advance(1,false),5000);
  }
  function finish(){
    if (!busy) return;
    clearTimeout(finishTimer);
    busy=false;
    // Switch only between exactly overlapping copies after the animation completes.
    if(index<n || index>=2*n){
      index=n+mod(index-n);
      show();position(false);
    }
    album.dataset.animating='false';
    if(pending){const next=pending;pending=0;advance(next,true);} else schedule();
  }
  function advance(delta,manual=true){
    if(!delta) return;
    clearTimeout(timer);
    if(busy){if(manual)pending=delta;return;}
    busy=true;
    album.dataset.animating='true';
    index+=delta;
    if(index<0 || index>=slides.length) index=n+mod(index-n);
    show(manual);position(!reduced.matches);
    if(reduced.matches){finish();return;}
    finishTimer=setTimeout(finish,1280); // 950ms visual easing; fallback for interrupted transitions.
  }
  track.addEventListener('transitionend',e=>{if(e.target===track && e.propertyName==='transform')finish();});
  album.querySelector('[data-album-prev]').addEventListener('click',()=>advance(-1));
  album.querySelector('[data-album-next]').addEventListener('click',()=>advance(1));
  dots.forEach((d,k)=>d.addEventListener('click',()=>{
    let step=k-mod(index-n);
    if(step>n/2)step-=n;else if(step < -n/2)step+=n;
    if(step)advance(step);
  }));
  play.addEventListener('click',()=>{
    playing=!playing;
    // Explicit Play resumes even if the control itself retains focus or the mouse is over it.
    // A later pointer re-entry / change of keyboard focus restores passive pause.
    overrideHover=playing && hovering;
    overrideFocus=playing && focusing;
    updatePlay();schedule();
  });
  album.addEventListener('pointerenter',e=>{if(e.pointerType!=='mouse')return;hovering=true;overrideHover=false;schedule();});
  album.addEventListener('pointerleave',e=>{if(e.pointerType!=='mouse')return;hovering=false;overrideHover=false;schedule();});
  album.addEventListener('focusin',e=>{focusing=true;if(e.target!==play)overrideFocus=false;schedule();});
  album.addEventListener('focusout',()=>queueMicrotask(()=>{focusing=album.contains(document.activeElement);if(!focusing)overrideFocus=false;schedule();}));
  document.addEventListener('visibilitychange',schedule);
  reduced.addEventListener('change',e=>{
    if(e.matches){playing=false; if(busy){position(false);finish();}}
    updatePlay();schedule();
  });
  album.addEventListener('keydown',e=>{
    if(e.altKey || e.ctrlKey || e.metaKey) return;
    if(e.key==='ArrowLeft' || e.key==='ArrowRight'){
      e.preventDefault();advance(e.key==='ArrowLeft'?-1:1);
    }
  });
  viewport.addEventListener('pointerdown',e=>{
    if(e.pointerType==='touch' || e.pointerType==='pen'){
      touchStart={x:e.clientX,y:e.clientY,id:e.pointerId};
    }
  },{passive:true});
  viewport.addEventListener('pointercancel',()=>{touchStart=null;});
  viewport.addEventListener('pointerup',e=>{
    const p=touchStart;touchStart=null;
    if(!p || p.id!==e.pointerId) return;
    const dx=e.clientX-p.x,dy=e.clientY-p.y;
    if(Math.abs(dx)>44 && Math.abs(dx)>1.25*Math.abs(dy)){
      suppressClickUntil=performance.now()+450;advance(dx<0?1:-1);
    }
  },{passive:true});
  track.addEventListener('click',e=>{
    const a=e.target.closest('.album-photo');
    if(!a)return;
    if(performance.now()<suppressClickUntil){e.preventDefault();return;}
    // All visible photographs have their own report links. Arrows, dots and swipes move the album.
    const k=slides.indexOf(a.closest('[data-album-slide]'));
    if(Math.abs(k-index)>1)e.preventDefault();
  });
  const resize=()=>{
    if(busy){clearTimeout(finishTimer);pending=0;finish();}
    position(false);
  };
  if('ResizeObserver' in window)new ResizeObserver(resize).observe(viewport);
  else window.addEventListener('resize',resize);
  show();position(false);updatePlay();schedule();
})();
