import React, { useLayoutEffect, useRef, useState } from 'react';
import { createRoot } from 'react-dom/client';
import FlipCard from './FlipCard.jsx';
import './report-flip.css';

const strings = {
  zh: { open: '翻看简介', close: '返回封面', caption: '报告简介', read: '阅读全文' },
  en: { open: 'Flip for brief', close: 'Back to cover', caption: 'Research brief', read: 'Read report' }
};

function TurnMark() {
  return <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.6"
    strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
    <path d="M4 9.2A8.2 8.2 0 0 1 18 6l2 2.5m0-5v5h-5M20 14.8A8.2 8.2 0 0 1 6 18l-2-2.5m0 5v-5h5"/>
  </svg>;
}

function ReportFlip({ article, media, img, title, summary, href, copy, summaryId }) {
  const [back, setBack] = useState(false);
  const backRef = useRef(false);
  const group = useRef(null);
  // There is no synthetic initial event; only a deliberate pointer, key or assistive
  // activation flips a card. The site's existing engagement layer owns the dwell test.
  const change = (next) => {
    if (backRef.current === next) return;
    backRef.current = next;
    setBack(next);
    article.dispatchEvent(new CustomEvent('weltin:flip', { bubbles: true, detail: { flipped: next } }));
  };
  useLayoutEffect(() => {
    media.dataset.flipReady = 'true';
    const hide = () => change(false);
    article.addEventListener('weltin:card-hidden',hide);
    return () => { delete media.dataset.flipReady; article.removeEventListener('weltin:card-hidden',hide); };
  }, [media,article]);
  useLayoutEffect(() => {
    const flip = group.current?.querySelector('.flip-card');
    if (!flip) return;
    if (back) flip.setAttribute('aria-describedby', summaryId);
    else flip.removeAttribute('aria-describedby');
  }, [back, summaryId]);
  const resetOnEscape = (event) => {
    if (event.key !== 'Escape' || !backRef.current) return;
    event.preventDefault();
    change(false);
    group.current?.querySelector('.flip-card')?.focus({ preventScroll: true });
  };
  return <div className="wr-flip-group" ref={group} onKeyDown={resetOnEscape} data-showing={back ? 'back' : 'front'}>
    <FlipCard
      front={<><img className="wr-flip-photo" src={img.src} srcSet={img.srcset} sizes={img.sizes}
        width={img.width} height={img.height} alt={img.alt} loading="lazy" decoding="async" draggable="false"/>
        <span className="wr-flip-hint" aria-hidden="true"><TurnMark/>{copy.open}</span></>}
      back={<div className="wr-flip-back">
        <div className="wr-flip-overline">{copy.caption}</div>
        <p className="wr-flip-summary" data-flip-summary="" id={summaryId}>{summary}</p>
      </div>}
      flipped={back} onFlipChange={change}
      axis="y" flipOnClick draggable dragDistance={0} tilt tiltMax={12} glare glareOpacity={0.22}
      hoverScale={1.03} perspective={1100} stiffness={170} damping={20} width={300} height={400}
      radius={22} background="var(--wr-flip-bg, #1c1c1e)" color="var(--wr-flip-fg, #f5f5f5)"
      shadow shadowColor="#000000" shadowOpacity={0.45}
      ariaLabel={`${back ? copy.close : copy.open} · ${title}`}/>
    {back && <a className="wr-flip-read" aria-label={`${copy.read} · ${title}`} href={href}>{copy.read} <span aria-hidden="true">→</span></a>}
  </div>;
}

export function mountFlips() {
  const copy = document.documentElement.lang.toLowerCase().startsWith('en') ? strings.en : strings.zh;
  const mounted = [];
  document.querySelectorAll('article.card').forEach((article) => {
    const media = article.querySelector('figure.card-media');
    const link = media?.querySelector('a.card-image[href]');
    const image = link?.querySelector('img[src]');
    const desc = media?.querySelector('.card-peek p[id]');
    const title = article.querySelector('.card-title')?.textContent.trim();
    const summary = desc?.textContent.trim();
    if (!media || media.querySelector('.wr-flip-host') || !link || !image || !title || !summary) return;
    const host = document.createElement('div');
    host.className = 'wr-flip-host';
    media.appendChild(host);
    const root = createRoot(host);
    const img = { src: image.getAttribute('src'), srcset: image.getAttribute('srcset') || undefined,
      sizes: image.getAttribute('sizes') || undefined, alt: image.alt, width: image.getAttribute('width') || undefined,
      height: image.getAttribute('height') || undefined };
    root.render(<ReportFlip article={article} media={media} img={img} title={title} summary={summary}
      summaryId={`${desc.id}-flip`} href={link.getAttribute('href')} copy={copy}/>);
    mounted.push({ root, host });
  });
  return () => mounted.forEach(({root, host}) => { root.unmount(); host.remove(); });
}
