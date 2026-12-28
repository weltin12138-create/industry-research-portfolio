import React, { useCallback, useEffect, useLayoutEffect, useRef, useState } from 'react';
import { createRoot } from 'react-dom/client';
import AccordionGallery from './AccordionGallery.jsx';
import './album.css';

const modulo = (n, total) => ((n % total) + total) % total;
const useReduced = () => {
  const mq = useRef(window.matchMedia('(prefers-reduced-motion: reduce)'));
  const [value, setValue] = useState(mq.current.matches);
  useEffect(() => {
    const q = mq.current, read = () => setValue(q.matches);
    q.addEventListener('change',read);
    return () => q.removeEventListener('change',read);
  }, []);
  return value;
};
function Icon({ name }) {
  return <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8"
    strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">{({
      prev: <path d="m14.5 5.5-6.5 6.5 6.5 6.5"/>,
      next: <path d="m9.5 5.5 6.5 6.5-6.5 6.5"/>,
      pause:<><path d="M8.5 5.5v13"/><path d="M15.5 5.5v13"/></>,
      play:<path d="m8 5 10 7-10 7z"/>
    })[name]}</svg>;
}
function Album({ items, parent, en, onReady }) {
  const n = items.length, root = useRef(null);
  const [cursor, setCursor] = useState(0);
  const selected = modulo(cursor,n);
  const active = items[selected];
  const reduced = useReduced(), [playing,setPlaying] = useState(!reduced);
  const [span, setSpan] = useState(() => window.innerWidth < 600 ? 3 : 5);
  const [pointing,hover] = useState(false), [focusWithin,focus] = useState(false);
  const [override, setOverride] = useState(false), [visible,setVisible] = useState(true);
  const [documentVisible,setDocumentVisible] = useState(!document.hidden);
  const [announce,setAnnounce] = useState(false);
  const refocus = useRef(false), touchStart=useRef(null), blockClick=useRef(0);
  const words = en ? {
    group:'Featured research covers',prev:'Previous report',next:'Next report',
    play:'Play the gallery',pause:'Pause the gallery',
    featured:'Featured study',spotlight:'Study spotlight',
    asOf:'Data as of ',read:'Read report'
  } : {group:'研究报告封面',prev:'上一份报告',next:'下一份报告',play:'继续轮播',pause:'暂停轮播',
    featured:'精选研究',spotlight:'研究封面',asOf:'数据截至 ',read:'阅读全文'};
  useLayoutEffect(() => {onReady();},[onReady]);
  useLayoutEffect(() => {
    const el = root.current;
    const measure = () => setSpan(el.clientWidth < 510 ? 3 : 5);
    measure();
    if (!window.ResizeObserver) { window.addEventListener('resize',measure); return () => window.removeEventListener('resize',measure); }
    const ro=new ResizeObserver(measure);ro.observe(el); return () => ro.disconnect();
  }, []);
  useEffect(()=>{
    if(!window.IntersectionObserver) return;
    const watcher=new IntersectionObserver(([entry]) => setVisible(entry.isIntersecting), {threshold:0.1});
    watcher.observe(root.current);return () => watcher.disconnect();
  },[]);
  useEffect(()=>{
    const cb=()=>setDocumentVisible(!document.hidden);
    document.addEventListener('visibilitychange',cb);return()=>document.removeEventListener('visibilitychange',cb);
  },[]);
  useEffect(()=>{if(reduced){setPlaying(false);setOverride(false);}},[reduced]);
  const step = useCallback((delta, moveFocus=false, manual=true) => {
    refocus.current=moveFocus;
    setAnnounce(manual);
    setCursor(prev=>prev+delta);
  },[]);
  useEffect(()=>{
    if(!playing||!documentVisible||!visible||((pointing||focusWithin)&&!override))return;
    const t=setTimeout(()=>step(1,false,false),5000);
    return ()=>clearTimeout(t);
  },[selected,playing,visible,documentVisible,pointing,focusWithin,override,step]);
  useLayoutEffect(()=>{
    parent.dataset.activeIndex=String(selected);
    parent.dataset.playing=String(playing);
    if(refocus.current){
      refocus.current=false;
      root.current.querySelector('[data-report-index="'+selected+'"]')?.focus({preventScroll:true});
    }
  },[selected,playing,parent]);
  useEffect(()=>{
    const stage=root.current.querySelector('.wr-accordion__stage');if(!stage)return;
    let total=0,last=0,taken=false,sign=0;
    const wheel=e=>{
      if(e.ctrlKey||e.metaKey)return;
      const dx=e.shiftKey && !e.deltaX ? e.deltaY : e.deltaX;
      if(!dx||(!e.shiftKey&&Math.abs(dx)<=Math.abs(e.deltaY)*1.35))return;
      const now=performance.now(),dir=Math.sign(dx);
      if(now-last>180||dir!==sign){total=0;taken=false;}
      last=now;sign=dir;e.preventDefault();
      if(taken)return;
      total+=Math.abs(dx)*(e.deltaMode===1?16:e.deltaMode===2?stage.clientWidth:1);
      if(total>=28){taken=true;step(dir);}
    };
    stage.addEventListener('wheel',wheel,{passive:false});
    return ()=>stage.removeEventListener('wheel',wheel);
  },[step]);
  return <div className="wr-accordion" ref={root} data-motion-album="" 
    onPointerEnter={e=>{if(e.pointerType==='mouse'){hover(true);setOverride(false);}}}
    onPointerLeave={e=>{if(e.pointerType==='mouse'){hover(false);setOverride(false);}}}
    onFocus={e=>{focus(true);if(!e.target.closest('[data-album-play]'))setOverride(false);}}
    onBlur={e=>{if(!e.currentTarget.contains(e.relatedTarget)){focus(false);setOverride(false);}}}>
    <div className="wr-accordion__stage"
      onPointerDownCapture={e=>{if((e.pointerType==='touch'||e.pointerType==='pen')&&!e.target.closest('button'))touchStart.current={x:e.clientX,y:e.clientY,id:e.pointerId};}}
      onPointerCancel={()=>{touchStart.current=null;}}
      onPointerUpCapture={e=>{const p=touchStart.current;touchStart.current=null;if(!p||p.id!==e.pointerId)return;const dx=e.clientX-p.x,dy=e.clientY-p.y;if(Math.abs(dx)>44&&Math.abs(dx)>Math.abs(dy)*1.45){blockClick.current=performance.now()+440;step(dx<0?1:-1);}}}
      onClickCapture={e=>{if(performance.now()<blockClick.current){e.preventDefault();e.stopPropagation();}}}>
      <AccordionGallery items={items} cursor={cursor} span={span} onStep={step}
        reducedMotion={reduced} groupLabel={words.group} expandRatio={.54}
        overlayColor="#0b0b0c" accentColor="#e9f5ef" duration={.72}
        radius={19} gap={span===3?7:10} height="var(--wr-album-height)"/>
      <div className="wr-accordion__edge-controls">
        <button type="button" className="wr-album-edge wr-album-prev" data-album-prev="" onClick={()=>step(-1)} aria-label={words.prev}><Icon name="prev"/></button>
        <button type="button" className="wr-album-edge wr-album-next" data-album-next="" onClick={()=>step(1)} aria-label={words.next}><Icon name="next"/></button>
      </div>
    </div>
    <div className="wr-accordion__toolbar">
      <div aria-hidden="true" className="wr-album-progress">{items.map((_,i)=><span key={i} data-current={i===selected?'yes':undefined}/>)}</div>
      <button type="button" className="wr-album-play" data-album-play="" aria-label={playing?words.pause:words.play}
        onClick={()=>{setPlaying(!playing);setOverride(!playing);}}><Icon name={playing?'pause':'play'}/></button>
    </div>
    <div className="wr-album-spotlight" data-album-spotlight="" aria-live="off">
      <div className="wr-spotlight-copy">
        {items.map((item, idx) => (
          <div className="wr-spotlight-sizer" key={'sizer-'+idx} aria-hidden="true">
            <p className="wr-spotlight-meta">
              <span className="wr-spotlight-badge">{item.featured?words.featured:words.spotlight}</span>
              {item.sector && <span>{item.sector}</span>}
              {item.date && <span>{words.asOf}{item.date}</span>}
              <span className="wr-spotlight-counter">{String(idx+1).padStart(2,'0')} / {String(n).padStart(2,'0')}</span>
            </p>
            <p className="wr-spotlight-title">{item.label}</p>
            {item.brief && <p className="wr-spotlight-brief">{item.brief}</p>}
          </div>
        ))}
        <div className="wr-spotlight-live">
          <p className="wr-spotlight-meta">
            <span className={'wr-spotlight-badge'+(active.featured?' is-featured':'')}>{active.featured?words.featured:words.spotlight}</span>
            {active.sector && <span>{active.sector}</span>}
            {active.date && <span>{words.asOf}{active.date}</span>}
            <span className="wr-spotlight-counter">{String(selected+1).padStart(2,'0')} / {String(n).padStart(2,'0')}</span>
          </p>
          <h2 className="wr-spotlight-title"><a href={active.link}>{active.label}</a></h2>
          {active.brief && <p className="wr-spotlight-brief">{active.brief}</p>}
        </div>
      </div>
      <div className="wr-spotlight-actions">
        <a className="wr-spotlight-link" href={active.link} aria-label={active.linkLabel}>{words.read}</a>
      </div>
    </div>
    <span className="wr-album-sr" aria-live={announce?'polite':'off'} aria-atomic="true">{active.label}</span>
  </div>;
}
export function mountAlbum() {
  const album = document.querySelector('[data-album]');
  if (!album || album.dataset.accordionMounted) return;
  const oldChildren = [...album.children];
  const items = [...album.querySelectorAll('[data-album-slide]:not([data-album-clone])')].map((slide,index)=>{
    const a = slide.querySelector('a.album-photo'), img = a?.querySelector('img');
    if(!a||!img)return null;
    return {index, image:img.getAttribute('src'), link:a.getAttribute('href'),
      label:a.querySelector('.album-name')?.textContent.trim() || a.title,
      linkLabel:a.getAttribute('aria-label') || a.title, alt:img.alt,
      sector:slide.dataset.sector || '',
      date:slide.dataset.date || '',
      brief:slide.dataset.brief || '',
      featured:slide.dataset.featured==='true'};
  }).filter(Boolean);
  if(items.length<2)return;
  const host = document.createElement('div');
  host.className='wr-album-host';album.append(host);
  album.dataset.accordionMounted='pending';
  const root=createRoot(host);
  const onReady=()=>{oldChildren.forEach(node=>node.remove());album.dataset.accordionMounted='true';};
  root.render(<Album items={items} parent={album} en={document.documentElement.lang.startsWith('en')} onReady={onReady}/>);
  return ()=>{root.unmount();host.remove();oldChildren.forEach(node=>album.append(node));delete album.dataset.accordionMounted;delete album.dataset.activeIndex;delete album.dataset.playing;};
}