'use client';

import {useLayoutEffect, useRef} from 'react';
import {gsap} from 'gsap';
import './AccordionGallery.css';

const wrap=(i,n)=>((i%n)+n)%n;

// Adaptation of the supplied React Bits AccordionGallery. Virtual positions, not
// report IDs or viewport slots, key each cover as it moves around the ring.
// Offstage buffers keep departing covers mounted, even when the outermost
// preview is selected directly rather than with a single arrow step.
export default function AccordionGallery({items,cursor,onStep,groupLabel,reducedMotion,
  span=5,height=460,gap=10,radius=16,expandRatio=.52,duration=.72,
  ease='power2.inOut',parallax=.5,tilt=8,accentColor='#ffffff',
  overlayColor='#060010',textColor='#ffffff'}) {
  const root=useRef(null), previous=useRef(null), tl=useRef(null);
  const half=(span-1)/2, positions=Array.from({length:span+2*half},(_,i)=>cursor+i-2*half);
  useLayoutEffect(()=>{
    const el=root.current;
    const render=(animate)=>{
      const width=el.clientWidth;if(!width)return;
      const available=width-gap*(span-1);
      const wide=available*expandRatio, slim=(available-wide)/(span-1);
      const offset=d=>d===0?0:Math.sign(d)*((wide+slim)/2+gap+(Math.abs(d)-1)*(slim+gap));
      const before=previous.current;
      const motion=animate&&!reducedMotion&&before!=null&&before!==cursor;
      const dt=motion?duration:0;
      tl.current?.kill();
      const line=gsap.timeline();tl.current=line;
      el.style.setProperty('--ag-media-size',Math.ceil(wide*1.22)+'px');
      for(const panel of el.children) {
        const pos=Number(panel.dataset.position), d=pos-cursor;
        const media=panel.querySelector('.ag-panel__media');
        const label=panel.querySelector('.ag-panel__label');
        const shape=v=>({x:offset(v),xPercent:-50,width:v===0?wide:slim,rotationY:v===0?0:-Math.sign(v)*tilt});
        const photo=v=>({xPercent:-50,yPercent:-50,
          x:-Math.max(-1.5,Math.min(1.5,v))*parallax*wide*.075,
          '--ag-gray':v===0?0:1});
        if(!panel.dataset.placed) {
          const from=motion?pos-before:d;
          gsap.set(panel,shape(from));gsap.set(media,photo(from));
          gsap.set(label,{autoAlpha:from===0?1:0,x:from===0?0:-10});
          panel.dataset.placed='1';
        }
        line.to(panel,{...shape(d),duration:dt,ease},0);
        line.to(media,{...photo(d),duration:dt,ease},0);
        line.to(label,{autoAlpha:d===0?1:0,x:d===0?0:-10,duration:dt*.85,ease},0);
      }
      previous.current=cursor;
    };
    render(true);
    // Ignore ResizeObserver's initial callback: it must not finish a running
    // turn early. Apply size changes before the next paint without animating.
    let w=el.clientWidth;
    const resize=()=>{const next=el.clientWidth;if(w!==next){w=next;render(false);}};
    const ro=window.ResizeObserver?new ResizeObserver(resize):null;
    if(ro)ro.observe(el);else window.addEventListener('resize',resize);
    return ()=>{ro?.disconnect();window.removeEventListener('resize',resize);tl.current?.kill();};
  },[cursor,span,gap,reducedMotion,expandRatio,duration,ease,parallax,tilt]);
  return <div ref={root} className="accordion-gallery accordion-gallery--wheel"
    role="group" aria-label={groupLabel}
    style={{'--ag-accent':accentColor,'--ag-overlay':overlayColor,'--ag-text':textColor,
      '--ag-gap':gap+'px','--ag-radius':radius+'px',height}}>
    {positions.map(pos=>{
      const d=pos-cursor,i=wrap(pos,items.length),item=items[i];
      const active=d===0,buffer=Math.abs(d)>half;
      return <a key={pos} href={item.link} data-position={pos}
        data-report-index={buffer?undefined:i} data-wheel-buffer={buffer?'true':undefined}
        className={'ag-panel'+(active?' ag-panel--active':'')}
        tabIndex={active?0:-1} aria-current={active?'true':undefined}
        aria-hidden={buffer?'true':undefined} aria-label={item.linkLabel||item.label}
        onClick={e=>{if(!active&&!e.altKey&&!e.ctrlKey&&!e.metaKey&&!e.shiftKey){e.preventDefault();onStep(d);}}}
        onKeyDown={e=>{if(e.key==='ArrowRight'||e.key==='ArrowLeft'){e.preventDefault();onStep(e.key==='ArrowRight'?1:-1,true);}}}>
        <span className="ag-panel__frame"><span className="ag-panel__media">
          <img src={item.image} alt={item.alt||item.label} draggable="false"/>
        </span><span className="ag-panel__overlay" aria-hidden="true"/></span>
        <span className="ag-panel__label" aria-hidden="true">
          <span className="ag-panel__bar"/><span className="ag-panel__text">{item.label}</span>
        </span>
      </a>;
    })}
  </div>;
}
