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
  const state = new Map(), chains = new Map(), busy = new Set(), revision = new Map();
  const generation=slug=>revision.get(slug)||0;
  const bump=slug=>revision.set(slug,generation(slug)+1);
  let init = false, timer;
  // Same-origin Web Locks serialize one browser's actual writes (across CN/EN
  // and tabs), while per-tab queues cover browsers without Web Locks.
  const locked=(key, fn)=>navigator.locks?.request
    ? navigator.locks.request('weltin-metrics:'+base+':'+key,fn) : fn();
  function ordered(slug, fn) {
    const next=(chains.get(slug)||Promise.resolve()).catch(()=>{}).then(()=>locked(slug,fn));
    chains.set(slug,next);
    const release=()=>{if(chains.get(slug)===next)chains.delete(slug);scheduleRefresh();};
    next.then(release,release);
    return next;
  }
  const eventId=()=>{
    if(crypto.randomUUID)return crypto.randomUUID();
    const a=crypto.getRandomValues(new Uint8Array(16));a[6]=(a[6]&15)|64;a[8]=(a[8]&63)|128;
    const h=Array.from(a,n=>n.toString(16).padStart(2,'0')).join('');
    return h.slice(0,8)+'-'+h.slice(8,12)+'-'+h.slice(12,16)+'-'+h.slice(16,20)+'-'+h.slice(20);
  };
  const episode=()=>({id:eventId(),done:false,pending:false});
  let articleEpisode=privacy?null:episode();
  const managed = window.WELTIN_METRICS_AUTH === 'client';
  let client, readOnly=privacy||managed;
  async function identity() {
    if(!managed||privacy)return;
    try {
      await locked('browser-identity',()=>{
        const key='weltin.metrics.client.v1', stored=localStorage.getItem(key);
        if (/^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/i.test(stored || '')) client=stored;
        else {const fresh=eventId();localStorage.setItem(key,fresh);if(localStorage.getItem(key)===fresh)client=fresh;}
      });
    } catch {/* Storage blocked: public totals only. */}
    readOnly=privacy||!client;
  }
  const api = async (route, method='GET', data, keepalive=false, retried=false) => {
    const opts={method,credentials:(managed||privacy)?'omit':'include',cache:'no-store',mode:'cors',keepalive,referrerPolicy:'no-referrer',
      headers:{...(data?{'Content-Type':'application/json'}:{}),...(client?{'X-Weltin-Client':client}:{})}, body:data?JSON.stringify(data):undefined};
    let response;
    try { response=await fetch(base+route,{...opts,signal:AbortSignal.timeout(8500)}); }
    catch(err){
      // Replay only idempotent event writes, with the SAME UUID, on a transient transport failure.
      if(data?.event_id&&!retried&&!keepalive&&document.visibilityState==='visible')return api(route,method,data,keepalive,true);
      throw err;
    }
    if (!response.ok) throw Error('Unavailable');
    return response.json();
  };
  const paint = (slug,r) => {
    if(!valid(r)) return;state.set(slug,r);const el=cards.get(slug);if(!el)return;el.hidden=false;
    const eye=el.querySelector('[data-metric-views]'),heart=el.querySelector('[data-metric-like]');
    const reads=eye.querySelector('[data-count]'),likes=heart.querySelector('[data-count]');
    reads.textContent=fmt.format(r.views);likes.textContent=fmt.format(r.likes);
    // Only a confirmed numerical zero gets the editorial launch label. An
    // unavailable service remains “—”, and positive actual totals are visible.
    reads.hidden=r.views===0;
    eye.querySelector('.report-views-label').hidden=r.views===0;
    eye.querySelector('.report-views-empty').hidden=r.views!==0;
    likes.hidden=r.likes===0;
    const viewed=text('统计启用后的阅读次数：','Reads since tracking began: ')+fmt.format(r.views);
    const note=viewed+text('（主动阅读简介或正文；重新打开可再次计入）。无需账号；浏览器记住喜欢。GPC/DNT 开启时仅显示统计。',' (intentional summary or article views; repeat visits count). No account needed; this browser remembers your like. GPC/DNT switches to read-only.');
    eye.title=(r.views===0?text('统计新上线。','Statistics newly enabled. '):'')+note;eye.setAttribute('aria-label',note);
    heart.disabled=readOnly;heart.setAttribute('aria-pressed',String(r.liked));
    const label=(r.liked?text('取消喜欢','Remove your like'):text('喜欢这篇研究','Like this study'))+' · '+text('喜欢次数：','Likes: ')+fmt.format(r.likes);
    const finalLabel=readOnly?text('只读统计，未记录互动。','Read-only statistics; interactions are not recorded. ')+text('喜欢次数：','Likes: ')+fmt.format(r.likes):label;heart.title=finalLabel;heart.setAttribute('aria-label',finalLabel);
  };
  // A cross-tab signal only invalidates a cache; NEVER accept counts or liked
  // flags from browser messages. The authoritative state always comes from API responses.
  const noticeKey='weltin.metrics.refresh.v1';
  let channel;
  try {channel=new BroadcastChannel('weltin-metrics:'+base);} catch {}
  const seen=new Set(), wanted=new Set();let refreshing=false,refreshTimer,lastRefresh=0,identityDone=false;
  function scheduleRefresh() {
    if(!identityDone||refreshing||refreshTimer||document.visibilityState!=='visible'||![...wanted].some(slug=>!chains.has(slug)))return;
    refreshTimer=setTimeout(()=>{refreshTimer=null;refresh();},90);
  }
  function requestRefresh(slugs=cards.keys()) {
    for(const slug of slugs)if(cards.has(slug))wanted.add(slug);
    scheduleRefresh();
  }
  async function refresh() {
    if(refreshing||document.visibilityState!=='visible')return;
    const slugs=[...wanted].filter(slug=>!chains.has(slug));
    if(!slugs.length)return;
    slugs.forEach(slug=>wanted.delete(slug));
    const started=new Map(slugs.map(slug=>[slug,generation(slug)]));refreshing=true;lastRefresh=Date.now();
    try {
      const all=await api('/reports');if(!all?.reports)throw Error('Invalid');
      for(const slug of slugs) {
        if(started.get(slug)!==generation(slug)||chains.has(slug)){wanted.add(slug);continue;}
        const r=all.reports[slug];if(valid(r))paint(slug,r);
      }
      init=true;read();
    } catch {/* Preserve confirmed values on a transient failure; next focus may revalidate. */}
    finally {refreshing=false;scheduleRefresh();}
  }
  function invalidate(message) {
    if(message?.base!==base||!cards.has(message.slug)||typeof message.id!=='string'||message.id.length>64||seen.has(message.id))return;
    seen.add(message.id);if(seen.size>256)seen.delete(seen.values().next().value);
    bump(message.slug);requestRefresh([message.slug]);
  }
  if(channel)channel.addEventListener('message',e=>invalidate(e.data));
  window.addEventListener('storage',e=>{
    if(e.key===noticeKey&&e.newValue){try{invalidate(JSON.parse(e.newValue));}catch{}}
  });
  function committed(slug,r,before) {
    // A newer invalidation may arrive while the request is outstanding. Never
    // let an older reply revert another tab's confirmed like or totals.
    if(before===generation(slug))paint(slug,r);
    else requestRefresh([slug]);
    bump(slug);
    const message={base,slug,id:eventId()};
    try {channel?.postMessage(message);} catch {}
    // Same-origin storage event fallback, immediately remove the transient marker.
    try {localStorage.setItem(noticeKey,JSON.stringify(message));localStorage.removeItem(noticeKey);}catch{}
  }
  const focusRefresh=()=>{
    if(document.visibilityState==='visible'){
      if(Date.now()-lastRefresh>=1200)requestRefresh();
      else scheduleRefresh();
    }
  };
  const markRead=async (slug,ev,surface)=>{
    if(readOnly||!state.has(slug)||!init||!ev||ev.done||ev.pending||document.visibilityState!=='visible')return;
    ev.pending=true;
    try{await ordered(slug,async()=>{const before=generation(slug);const r=await api('/reports/'+encodeURIComponent(slug)+'/view','POST',{event_id:ev.id,surface});if(r.slug===slug&&valid(r)){ev.done=true;committed(slug,r,before);}});}
    catch {/* A telemetry failure has no effect on reading. */}finally{ev.pending=false;}
  };
  const cancelRead=()=>{clearTimeout(timer);timer=null;};
  const read = () => {
    if(document.visibilityState!=='visible'){cancelRead();return;}
    if(!timer&&!readOnly&&init&&article&&state.has(article)&&articleEpisode&&!articleEpisode.done&&!articleEpisode.pending)
      timer=setTimeout(()=>{timer=null;markRead(article,articleEpisode,'article');},1800);
  };
  const visible=el=>{
    if(!el || document.visibilityState!=='visible') return false;
    const box=el.getBoundingClientRect(),style=getComputedStyle(el);
    if(style.display==='none'||style.visibility!=='visible'||Number(style.opacity)<.9||box.width<8||box.height<7)return false;
    const height=Math.max(0,Math.min(box.bottom,innerHeight)-Math.max(box.top,0)),width=Math.max(0,Math.min(box.right,innerWidth)-Math.max(box.left,0));
    return height*width/(box.height*box.width)>=.80;
  };
  for(const [slug,el] of cards){
    const card=el.closest('article.card');if(!card)continue;
    const details=card.querySelector('.card-brief'),hover=card.querySelector('.card-peek'),media=card.querySelector('.card-media');
    let hoverTimer,briefTimer,hoverActive=false,focusActive=false,peekEpisode=null,briefEpisode=null;
    const schedulePeek=()=>{clearTimeout(hoverTimer);if(!peekEpisode)peekEpisode=episode();const ev=peekEpisode;hoverTimer=setTimeout(()=>{
      if(ev===peekEpisode&&(hoverActive||focusActive)&&!card.hasAttribute('data-peek-dismissed')&& !((details?.open)&&visible(details.querySelector('p'))) && visible(hover))markRead(slug,ev,'summary');
    },2550);};
    const closePeek=()=>{if(!hoverActive&&!focusActive){clearTimeout(hoverTimer);peekEpisode=null;}};
    media?.addEventListener('pointerenter',e=>{if(e.pointerType!=='touch'){hoverActive=true;schedulePeek();}});
    media?.addEventListener('pointerleave',()=>{hoverActive=false;closePeek();});
    card.addEventListener('focusin',e=>{if(e.target.closest('.card-image,.card-title')){focusActive=true;schedulePeek();}});
    card.addEventListener('focusout',e=>{if(!e.relatedTarget || !card.contains(e.relatedTarget) || !e.relatedTarget.closest?.('.card-image,.card-title a')){focusActive=false;closePeek();}});
    // Summaries are already printed on the front of the new editorial cards. Require
    // a deliberate pointer dwell on the actual paragraph, not an impression or a heart hover.
    const front=card.querySelector('.card-visible-brief');
    let frontTimer,frontEpisode=null;
    const leaveFront=()=>{clearTimeout(frontTimer);frontEpisode=null;};
    front?.addEventListener('pointermove',e=>{
      if(!e.isTrusted||e.pointerType==='touch'||frontEpisode||readOnly||!init)return;
      frontEpisode=episode();const ev=frontEpisode;
      frontTimer=setTimeout(()=>{
        if(frontEpisode===ev&&front.matches(':hover')&&!card.hidden&&visible(front))markRead(slug,ev,'summary');
      },2550);
    });
    front?.addEventListener('pointerleave',leaveFront);
    card.addEventListener('weltin:card-hidden',leaveFront);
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
    if(!article||!init||readOnly||!e.isTrusted||(e.type==='auxclick'&&e.button!==1))return;
    const a=e.target.closest?.('a[href]');if(!a||e.defaultPrevented)return;
    let u;try{u=new URL(a.href,location.href);}catch{return;}
    const own=(u.origin===location.origin && u.pathname.includes('/downloads/')) ||
      (u.origin==='https://raw.githubusercontent.com' && u.pathname.startsWith('/weltin12138-create/industry-research-portfolio/main/'));
    if(!own)return;
    const filename=u.pathname.split('/').pop(),lang=filename===article+'-report-zh.pdf'?'zh':filename===article+'-report-en.pdf'?'en':null;
    if(!lang)return;
    // Do not block navigation or claim a transfer has completed.
    api('/reports/'+encodeURIComponent(article)+'/download','POST',{language:lang,event_id:eventId()},true).catch(()=>{});
  };
  document.addEventListener('click',onDownload);document.addEventListener('auxclick',onDownload);
  for(const [slug,el] of cards) el.querySelector('[data-metric-like]').addEventListener('click',async event=>{
    event.stopPropagation();const r=state.get(slug),status=el.querySelector('[data-metric-status]'),btn=event.currentTarget;
    if (!event.isTrusted||readOnly||!r||busy.has(slug))return;busy.add(slug);btn.setAttribute('aria-busy','true');
    try {
      const result=await ordered(slug,async()=>{
        // Revalidate inside the shared lock, so a stale open article can cancel a
        // like from another tab on its FIRST click. Never blindly toggle cache.
        const all=await api('/reports');const fresh=all?.reports?.[slug];
        if(!valid(fresh))throw Error('Unavailable');
        const before=generation(slug);
        const updated=await api('/reports/'+encodeURIComponent(slug)+'/like','PUT',{liked:!fresh.liked,...(managed?{event_id:eventId()}:{})});
        if(updated.slug!==slug||!valid(updated))throw Error('Invalid');
        committed(slug,updated,before);return {updated,wasLiked:fresh.liked};
      });
      const {updated,wasLiked}=result;
      btn.removeAttribute('data-burst');
      if(updated.liked&&!wasLiked&&btn.getAttribute('aria-pressed')==='true'&&!matchMedia('(prefers-reduced-motion: reduce)').matches){btn.dataset.burst='';setTimeout(()=>btn.removeAttribute('data-burst'),850);}
      status.textContent=updated.liked?text('已喜欢','Liked'):text('已取消喜欢','Like removed');
    } catch {status.textContent=text('暂时无法保存，请稍后重试。','Could not save. Please try again later.');}
    finally {busy.delete(slug);btn.removeAttribute('aria-busy');}
  });
  document.addEventListener('visibilitychange',()=>{read();focusRefresh();});
  window.addEventListener('focus',focusRefresh);
  window.addEventListener('pagehide',cancelRead);
  window.addEventListener('pageshow',e=>{
    if(e.persisted){articleEpisode=readOnly?null:episode();requestRefresh();read();}
  });
  identity().then(()=>{identityDone=true;requestRefresh();});
})();
