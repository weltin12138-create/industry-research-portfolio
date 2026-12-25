(() => {
  'use strict';
  const text = (zh, en) => document.documentElement.lang.startsWith('zh') ? zh : en;
  const cards = new Map([...document.querySelectorAll('[data-report-metrics]')].map(el => [el.dataset.reportMetrics, el]));
  const article = document.querySelector('meta[name="research-slug"]')?.content;
  if (!cards.size && !article) return;
  const privacy = navigator.globalPrivacyControl === true || navigator.doNotTrack === '1' || window.doNotTrack === '1';
  const config = window.WELTIN_METRICS_API;
  if (typeof config !== 'string' || !config.trim()) return;
  let base;
  try {
    const url = new URL(config, location.origin);
    if (!(url.protocol === 'https:' || (url.protocol === 'http:' && ['localhost','127.0.0.1','[::1]'].includes(url.hostname))) || url.username || url.password || url.search || url.hash) return;
    base = url.href.replace(/\/+$/, '');
  } catch { return; }
  const fmt = new Intl.NumberFormat(text('zh-CN','en'));
  const valid = r => r && typeof r.liked === 'boolean' && [r.views,r.likes,r.downloads].every(v=>Number.isSafeInteger(v) && v>=0);
  const state = new Map(); const busy = new Set(); let init = false, timer;
  const eventId=()=>{
    if(crypto.randomUUID)return crypto.randomUUID();
    const a=crypto.getRandomValues(new Uint8Array(16));a[6]=(a[6]&15)|64;a[8]=(a[8]&63)|128;
    const h=Array.from(a,n=>n.toString(16).padStart(2,'0')).join('');
    return h.slice(0,8)+'-'+h.slice(8,12)+'-'+h.slice(12,16)+'-'+h.slice(16,20)+'-'+h.slice(20);
  };
  const episode=()=>({id:eventId(),done:false,pending:false});
  let articleEpisode=episode();
  const api = async (route, method='GET', data, keepalive=false) => {
    const response = await fetch(base+route,{method,credentials:'include',cache:'no-store',mode:'cors',keepalive,referrerPolicy:'strict-origin-when-cross-origin',
      headers:data?{'Content-Type':'application/json'}:undefined, body:data?JSON.stringify(data):undefined,signal:AbortSignal.timeout(8500)});
    if (!response.ok) throw Error('Unavailable'); return response.json();
  };
  const paint = (slug,r) => {
    if(!valid(r)) return;state.set(slug,r);const el=cards.get(slug);if(!el)return;el.hidden=false;
    const eye=el.querySelector('[data-metric-views]'),heart=el.querySelector('[data-metric-like]');
    eye.querySelector('[data-count]').textContent=fmt.format(r.views);heart.querySelector('[data-count]').textContent=fmt.format(r.likes);
    const viewed=text('统计启用后的阅读次数：','Reads since tracking began: ')+fmt.format(r.views);
    const note=viewed+text('（主动阅读简介或正文；重新打开可再次计入）',' (intentional summary or article views; repeat visits count)');
    eye.title=note;eye.setAttribute('aria-label',note);
    const down=el.querySelector('[data-metric-downloads]'), downloads=text('PDF 下载点击：','PDF download clicks: ')+fmt.format(r.downloads)+text('（统计实际点击，不代表下载完成）',' (initiated PDF requests, not completed transfers)');
    down.querySelector('[data-count]').textContent=fmt.format(r.downloads);down.title=downloads;down.setAttribute('aria-label',downloads);heart.disabled=privacy;heart.setAttribute('aria-pressed',String(r.liked));
    const label=(r.liked?text('取消喜欢','Remove your like'):text('喜欢这篇研究','Like this study'))+' · '+text('喜欢次数：','Likes: ')+fmt.format(r.likes);
    const finalLabel=privacy?text('已尊重你的隐私偏好，不记录点赞。','Privacy preference active; likes disabled.'):label;heart.title=finalLabel;heart.setAttribute('aria-label',finalLabel);
  };
  const markRead=async (slug,ev,surface)=>{
    if(privacy||!init||!ev||ev.done||ev.pending||document.visibilityState!=='visible')return;
    ev.pending=true;
    try{const r=await api('/reports/'+encodeURIComponent(slug)+'/view','POST',{event_id:ev.id,surface});
      if(r.slug===slug&&valid(r)){ev.done=true;paint(slug,r);}}
    catch {/* A telemetry failure has no effect on reading. */}finally{ev.pending=false;}
  };
  const read = () => {
    clearTimeout(timer);
    if (!privacy && init && article && document.visibilityState==='visible')timer=setTimeout(()=>markRead(article,articleEpisode,'article'),1800);
  };
  const visible=el=>{
    if(!el || document.visibilityState!=='visible') return false;
    const box=el.getBoundingClientRect(),style=getComputedStyle(el);
    if(style.display==='none'||style.visibility!=='visible'||Number(style.opacity)<.9||box.width<8||box.height<7)return false;
    const height=Math.max(0,Math.min(box.bottom,innerHeight)-Math.max(box.top,0)),width=Math.max(0,Math.min(box.right,innerWidth)-Math.max(box.left,0));
    return height*width/(box.height*box.width)>=.80;
  };
  for(const [slug,el] of cards){
    const card=el.closest('article.card'),details=card.querySelector('.card-brief'),hover=card.querySelector('.card-peek'),media=card.querySelector('.card-media');
    let hoverTimer,briefTimer,hoverActive=false,focusActive=false,peekEpisode=null,briefEpisode=null;
    const schedulePeek=()=>{clearTimeout(hoverTimer);if(!peekEpisode)peekEpisode=episode();const ev=peekEpisode;hoverTimer=setTimeout(()=>{
      if(ev===peekEpisode&&(hoverActive||focusActive)&&!card.hasAttribute('data-peek-dismissed')&& !((details?.open)&&visible(details.querySelector('p'))) && visible(hover))markRead(slug,ev,'summary');
    },2550);};
    const closePeek=()=>{if(!hoverActive&&!focusActive){clearTimeout(hoverTimer);peekEpisode=null;}};
    media?.addEventListener('pointerenter',e=>{if(e.pointerType!=='touch'){hoverActive=true;schedulePeek();}});
    media?.addEventListener('pointerleave',()=>{hoverActive=false;closePeek();});
    card.addEventListener('focusin',e=>{if(e.target.closest('.card-image,.card-title')){focusActive=true;schedulePeek();}});
    card.addEventListener('focusout',e=>{if(!e.relatedTarget || !card.contains(e.relatedTarget) || !e.relatedTarget.closest?.('.card-image,.card-title a')){focusActive=false;closePeek();}});
    // The reverse of a report cover is another explicit summary-reading surface.
    let flipOpen=false, flipTimer;
    card.addEventListener('weltin:flip', e=>{
      const next=e.detail?.flipped;
      if(typeof next!=='boolean'||next===flipOpen)return;
      flipOpen=next;clearTimeout(flipTimer);
      if(flipOpen){const ev=episode();flipTimer=setTimeout(()=>{
        if(flipOpen&&!card.hidden&&visible(card.querySelector('[data-flip-summary]')))markRead(slug,ev,'summary');
      },700);}
    });
    let explicitOpen=false;
    // Paging/search/filter removal is not a deliberate interaction with a summary.
    card.addEventListener('weltin:card-hidden',()=>{
      clearTimeout(hoverTimer);clearTimeout(briefTimer);clearTimeout(flipTimer);
      hoverActive=focusActive=flipOpen=explicitOpen=false;
      peekEpisode=briefEpisode=null;
      if(details?.open)details.open=false;
    });
    details?.querySelector('summary')?.addEventListener('click',e=>{if(e.isTrusted)explicitOpen=!details.open;});
    details?.addEventListener('toggle',()=>{clearTimeout(briefTimer);briefEpisode=null;
      if(details.open&&explicitOpen){briefEpisode=episode();const ev=briefEpisode;briefTimer=setTimeout(()=>{
        // An explicit tap/key opening at the viewport edge counts even if its text extends below the fold.
        if(ev===briefEpisode&&details.open&&document.visibilityState==='visible')markRead(slug,ev,'summary');
      },700);} explicitOpen=false;});

  }
  const onDownload=e=>{
    if(!article||!init||privacy||!e.isTrusted||(e.type==='auxclick'&&e.button!==1))return;
    const a=e.target.closest?.('a[href]');if(!a||e.defaultPrevented)return;
    let u;try{u=new URL(a.href,location.href);}catch{return;}
    const own=(u.origin===location.origin && u.pathname.includes('/downloads/')) ||
      (u.origin==='https://raw.githubusercontent.com' && u.pathname.startsWith('/weltin12138-create/industry-research-portfolio/main/'));
    if(!own)return;
    const filename=u.pathname.split('/').pop(),lang=filename===article+'-report-zh.pdf'?'zh':filename===article+'-report-en.pdf'?'en':null;
    if(!lang)return;
    // Do not block navigation or claim a transfer has completed.
    api('/reports/'+encodeURIComponent(article)+'/download','POST',{language:lang,event_id:eventId()},true).then(r=>{if(r.slug===article&&valid(r))paint(article,r);}).catch(()=>{});
  };
  document.addEventListener('click',onDownload);document.addEventListener('auxclick',onDownload);
  for(const [slug,el] of cards) el.querySelector('[data-metric-like]').addEventListener('click',async event=>{
    event.stopPropagation();const r=state.get(slug),status=el.querySelector('[data-metric-status]'),btn=event.currentTarget;
    if (privacy||!r||busy.has(slug))return;busy.add(slug);btn.setAttribute('aria-busy','true');
    try {
      const updated=await api('/reports/'+encodeURIComponent(slug)+'/like','PUT',{liked:!r.liked});
      if(updated.slug!==slug||!valid(updated))throw Error('Invalid');
      paint(slug,updated);status.textContent=updated.liked?text('已喜欢','Liked'):text('已取消喜欢','Like removed');
    } catch {status.textContent=text('暂时无法保存，请稍后重试。','Could not save. Please try again later.');}
    finally {busy.delete(slug);btn.removeAttribute('aria-busy');}
  });
  document.addEventListener('visibilitychange',read);window.addEventListener('pagehide',()=>clearTimeout(timer));
  async function load(){
    try {const all=await api('/reports');if(!all||!all.reports)return;
      for(const [slug,r] of Object.entries(all.reports)) if(valid(r)) paint(slug,r);
      init=true; read();
    } catch { /* Service unavailable: keep unavailable values hidden. */ }
  }
  load();window.addEventListener('pageshow',e=>{if(e.persisted){articleEpisode=episode();load();}});
})();
