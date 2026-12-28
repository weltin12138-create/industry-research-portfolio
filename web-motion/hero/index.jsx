import React from 'react';
import { createRoot } from 'react-dom/client';
import ParticleRays from './ParticleRays.jsx';
import TechText from './TechText.jsx';
import './hero.css';

// Wrap by the browser's real text layout, not by guessed breakpoints or English word counts.
function linesOf(heading) {
  const walker = document.createTreeWalker(heading, NodeFilter.SHOW_TEXT);
  const range = document.createRange();
  const lines = [];
  let prevTop = null, node;
  while ((node = walker.nextNode())) {
    let i = 0;
    for (const ch of Array.from(node.textContent)) {
      range.setStart(node, i);
      range.setEnd(node, i += ch.length);
      const rect = range.getBoundingClientRect();
      if (!rect.height) continue;
      if (prevTop === null || Math.abs(rect.top - prevTop) > 2) {
        lines.push(''); prevTop = rect.top;
      }
      lines[lines.length - 1] += ch;
    }
  }
  return lines.map(s => s.trim()).filter(Boolean);
}

export function mountHero() {
  const hero = document.querySelector('main .hero');
  const h = hero?.querySelector('h1');
  const copy = h?.parentElement;
  const art = hero?.querySelector('[data-hero-backdrop], .hero-backdrop');
  if (!h || !art || !copy || hero.dataset.wmHero !== undefined ||
      !window.IntersectionObserver || !window.ResizeObserver || !window.MutationObserver ||
      !window.matchMedia) return;
  hero.dataset.wmHero = '';
  const layer = document.createElement('div'), title = document.createElement('div');
  layer.className = 'wm-rays-layer'; title.className = 'wm-hero-title';
  layer.setAttribute('aria-hidden', 'true'); title.setAttribute('aria-hidden', 'true');
  art.append(layer); h.after(title);
  const rays = createRoot(layer), tech = createRoot(title);
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  const forced = matchMedia('(forced-colors: active)');
  const scheme = matchMedia('(prefers-color-scheme: dark)');
  const narrow = matchMedia('(max-width: 700px)');
  const medium = matchMedia('(max-width: 1000px)');
  const connection = navigator.connection;
  const has2d = !!document.createElement('canvas').getContext('2d');
  let live = false, raf = 0, closed = false;

  const restore = () => { h.classList.remove('wm-title-rendered'); title.classList.remove('is-painted'); };
  const checkPaint = () => {
    const canvases = title.querySelectorAll('canvas');
    const ready = canvases.length && [...canvases].every(c => c.dataset.painted === '1');
    if (live && ready) { h.classList.add('wm-title-rendered'); title.classList.add('is-painted'); }
    else restore();
  };
  const render = () => {
    raf = 0;
    if (closed) return;
    live = !reduced.matches && !forced.matches;
    if (!live) { restore(); tech.render(null); rays.render(null); return; }
    const choice = document.documentElement.dataset.theme;
    const light = choice === 'light' || (choice !== 'dark' && !scheme.matches);
    if (!connection?.saveData) {
      rays.render(<ParticleRays color={light ? "#4A64BE" : "#10b989"} particleColor={light ? "#B8623B" : "#ff9270"} angle={0} spread={1.5}
        particleCount={narrow.matches ? 5000 : medium.matches ? 10500 : 19000}
        sparkle={light ? 1.65 : 1.35} rippleStrength={1} intro intensity={light ? 1.55 : 1.05} length={1.4} rayCount={17}
        particleSize={light ? 1.48 : 1.25} speed={light ? 1.55 : 1.1} lightMode={light} />);
    } else rays.render(null);
    if (!has2d) return;
    const r = h.getBoundingClientRect(), p = copy.getBoundingClientRect();
    if (r.width < 1 || r.height < 1) return;
    const cs = getComputedStyle(h), lines = linesOf(h);
    if (!lines.length) return;
    Object.assign(title.style, {
      left: (r.left - p.left) + 'px', top: (r.top - p.top) + 'px',
      width: r.width + 'px', height: r.height + 'px', color: cs.color, fontFamily: cs.fontFamily
    });
    const isEn = document.documentElement.lang.toLowerCase().startsWith('en');
    tech.render(<>{lines.map((line, i) => <div className="wm-tech-line" key={line}
      style={{top: (100 * i / lines.length) + '%', height: (100 / lines.length) + '%'}}>
      <TechText text={line} align="left" fontFamily={cs.fontFamily} fontSize={150}
        fontWeight={600} letterSpacing={isEn ? -0.025 : 0} reveal="letter" dashLength={4} dashGap={2} specks={15}
        intro="none" sweep={false} draggable={false} clickKick={false} guides={false} bounce={0.5} />
    </div>)}</>);
  };
  const schedule = () => { if (!closed && !raf) raf = requestAnimationFrame(render); };
  const watchPaint = new MutationObserver(checkPaint);
  watchPaint.observe(title, {childList:true, subtree:true, attributes:true, attributeFilter:['data-painted']});
  const watchTheme = new MutationObserver(schedule);
  watchTheme.observe(document.documentElement, {attributes:true, attributeFilter:['data-theme','data-preference']});
  const sizes = new ResizeObserver(schedule); sizes.observe(h); sizes.observe(copy);
  for (const mq of [reduced, forced, scheme, narrow, medium]) mq.addEventListener('change', schedule);
  connection?.addEventListener?.('change', schedule);
  document.fonts?.ready.then(schedule);
  render();
  return () => {
    closed = true; cancelAnimationFrame(raf); sizes.disconnect(); watchPaint.disconnect(); watchTheme.disconnect();
    for (const mq of [reduced, forced, scheme, narrow, medium]) mq.removeEventListener('change', schedule);
    connection?.removeEventListener?.('change', schedule);
    rays.unmount(); tech.unmount(); restore(); layer.remove(); title.remove(); delete hero.dataset.wmHero;
  };
}