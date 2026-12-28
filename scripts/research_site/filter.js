(() => {
'use strict';
const controls=document.querySelector('.controls'), nav=document.querySelector('[data-report-pagination]');
if(!controls||!nav)return;
const q=document.querySelector('#q'), buttons=[...document.querySelectorAll('[data-filter]')];
const cards=[...document.querySelectorAll('article.card[data-industry]')],status=document.querySelector('#matches'),empty=document.querySelector('.empty');
const en=document.documentElement.lang==='en', words=(zh,enText)=>en?enText:zh,PAGE_SIZE=15;
const key=card=>card.querySelector('[data-report-metrics]')?.dataset.reportMetrics||'';
const normalize=s=>String(s||'').normalize('NFKC').toLocaleLowerCase().replace(/\s+/g,' ').trim();
const basic=new Map(cards.map(c=>[key(c),normalize(c.dataset.search+' '+c.textContent)]));
const src=document.currentScript?.src||new URL('assets/filter.js',location.href).href;
let index={}, originals={}, loading=null, indexState='idle', industry='all', page=1;
const fromURL=()=>{
 const u=new URL(location.href);industry=buttons.some(b=>b.dataset.filter===u.searchParams.get('industry'))?u.searchParams.get('industry'):'all';
 q.value=(u.searchParams.get('q')||'').slice(0,150);
 const v=u.searchParams.get('page');page=v&&/^\d{1,8}$/.test(v)?Math.max(1,Number(v)):1;
};
function sync(save){
 let url=new URL(location.href), s=q.value.trim();
 for(const [k,v] of [['q',s],['industry',industry==='all'?'':industry],['page',page===1?'':String(page)]]){if(v)url.searchParams.set(k,v);else url.searchParams.delete(k);}
 if(save&&url.href!==location.href)history[save+'State'](null,'',url);
 let other=document.querySelector('a.lang-link');if(other){const alt=new URL(other.href);alt.search=url.search;other.href=alt.href;}
}
function ensureIndex(){
 if(indexState!=='idle')return;
 indexState='loading';loading=fetch(new URL('search-index.json',src),{cache:'default',credentials:'same-origin'}).then(r=>{if(!r.ok)throw Error('unavailable');return r.json();})
 .then(value=>{for(const k of basic.keys())if(typeof value[k]==='string'){originals[k]=value[k];index[k]=normalize(value[k]);}indexState='ready';}).catch(()=>indexState='fallback')
 .finally(()=>{loading=null;draw('replace',false);});
}
function go(n){
 page=n;draw('push',true);
}
function pageButton(label,n,{disabled=false,current=false,title='',arrow=''}={}){
 const b=document.createElement('button');b.type='button';b.className='pagination-button';
 if(arrow==='prev'){const s=document.createElement('span');s.setAttribute('aria-hidden','true');s.textContent='‹';b.append(s,document.createTextNode(' '+label));}
 else if(arrow==='next'){const s=document.createElement('span');s.setAttribute('aria-hidden','true');s.textContent='›';b.append(document.createTextNode(label+' '),s);}
 else b.textContent=label;
 b.disabled=disabled;b.dataset.page=String(n);
 if(title)b.setAttribute('aria-label',title);if(current)b.setAttribute('aria-current','page');
 b.addEventListener('click',()=>go(n));return b;
}
function paintNav(pages){
 nav.replaceChildren();
 nav.hidden=pages<2;
 if(pages<2)return;
 nav.append(pageButton(words('上一页','Previous'),page-1,{disabled:page===1,arrow:'prev'}));
 for(let n=1;n<=pages;n++)nav.append(pageButton(String(n),n,{current:n===page,title:words('第 '+n+' 页','Page '+n)}));
 nav.append(pageButton(words('下一页','Next'),page+1,{disabled:page===pages,arrow:'next'}));
}
const fields='.card-title a,.card-visible-brief,.card-tags li,.card-sector';
const escRe=s=>s.replace(/[.*+?^$\x7b}()|[\]\\]/g,'\\$&');
function addMarks(el,terms){
 const raw=el.textContent;el.replaceChildren();
 if(!terms.length){el.textContent=raw;return false;}
 const regex=new RegExp(terms.map(escRe).join('|'),'giu');let m,end=0,any=false;
 for(const hit of raw.matchAll(regex)){let start=hit.index;el.append(document.createTextNode(raw.slice(end,start)));let mark=document.createElement('mark');mark.textContent=hit[0];el.append(mark);end=start+hit[0].length;any=true;}
 el.append(document.createTextNode(raw.slice(end)));return any;
}
function excerpts(card,terms){
 const out=card.querySelector('.match-excerpt');if(!out)return;
 let fieldsEls=[...card.querySelectorAll(fields)];if(!terms.length&&!out.dataset.last)return;
 const ts=[...new Set(terms)].sort((a,b)=>b.length-a.length);const last=ts.join(' ')+(indexState==='ready'?'!':'');
 if(ts.length&&out.dataset.last===last)return;
 for(const el of fieldsEls)addMarks(el,ts);
 out.replaceChildren();out.hidden=true;
 if(!ts.length){delete out.dataset.last;return;}out.dataset.last=last;
 const visible=fieldsEls.map(el=>normalize(el.textContent)).join(' ');
 const misses=ts.filter(t=>!visible.includes(t));if(!misses.length&&card.querySelector('.card-title mark,.card-visible-brief mark,.card-tags mark,.card-sector mark'))return;
 const raw=originals[key(card)]||'', alias=card.dataset.alias||'',fullInfo=card.dataset.search||'';
 // The combined original stores Chinese before English. Prefer this page’s language
 // where both contain the same company name or numeric term.
 const enStart=raw.indexOf(' # ',2);const parts=enStart>0?[raw.slice(0,enStart),raw.slice(enStart+1)]:[raw];
 const pools=[...(en?parts.reverse():parts).map(v=>[v,words('正文匹配','In the report')]),[alias,words('相关检索词','Matched keyword')],[fullInfo,words('报告资料匹配','Report metadata')]];
 for(const term of (misses.length?misses:ts)){
   let found=null;
   for(const [v,label] of pools){let plain=v.normalize('NFKC').replace(/[#*_<>|]/g,' ').replace(/\s+/g,' ');let pos=plain.toLowerCase().indexOf(term);if(pos<0)continue;
     let left=Math.max(0,pos-35),right=Math.min(plain.length,pos+term.length+70);found=[(left?'…':'')+plain.slice(left,right)+(right<plain.length?'…':''),label];break;}
   if(!found)continue;
   const row=document.createElement('p'),label=document.createElement('small'),snip=document.createElement('span');label.textContent=found[1];snip.textContent=found[0];addMarks(snip,ts);row.append(label,snip);out.append(row);out.hidden=false;
   // Distinct keywords may be in independent paragraphs. Show up to two short samples.
   if(out.children.length>=2)break;
 }
}
function draw(save='replace',ensureFocus=false){
 let terms=normalize(q.value).split(' ').filter(Boolean),matched=cards.filter(card=>(industry==='all'||card.dataset.industry===industry)&&terms.every(t=>(basic.get(key(card))+' '+(index[key(card)]||'')).includes(t)));
 let total=matched.length,pages=Math.max(1,Math.ceil(total/PAGE_SIZE));
 // While first fetching the body index, preserve requested page for a deep link.
 if(indexState!=='loading'||!terms.length)page=Math.min(Math.max(1,page),pages);
 let visible=new Set(matched.slice((page-1)*PAGE_SIZE,page*PAGE_SIZE));
 for(const card of cards){const hide=!visible.has(card);if(hide&&!card.hidden)card.dispatchEvent(new CustomEvent('weltin:card-hidden'));card.hidden=hide;if(!hide||!terms.length)excerpts(card,terms);}
 for(const b of buttons)b.setAttribute('aria-pressed',String(b.dataset.filter===industry));
 empty.hidden=total!==0||!!terms.length&&indexState==='loading';
 const from=total&&visible.size?(page-1)*PAGE_SIZE+1:0,till=from?Math.min(total,page*PAGE_SIZE):0;
 status.textContent=(en? (total?'Showing '+from+'–'+till+' of '+total:'No matching reports')+(total!==cards.length?' · '+cards.length+' reports in library':' reports') : (total?'显示 '+from+'–'+till+' / '+total+' 篇报告':'没有匹配的报告')+(total!==cards.length?'，作品集共 '+cards.length+' 篇':''))
 +(terms.length&&indexState==='loading'?words(' · 正在检索正文…',' · Searching report text…'):'');
 controls.setAttribute('aria-busy',String(!!terms.length&&indexState==='loading'));
 paintNav(pages);sync(save);
 if(ensureFocus){const title=document.querySelector('#library .section-head h2');if(title){title.setAttribute('tabindex','-1');title.focus({preventScroll:true});title.scrollIntoView({block:'start',behavior:'auto'});}}
}
for(const b of buttons)b.addEventListener('click',()=>{industry=b.dataset.filter;page=1;if(q.value.trim())ensureIndex();draw('push');});
q.addEventListener('focus',ensureIndex,{once:true});
q.addEventListener('input',()=>{page=1;if(q.value.trim())ensureIndex();draw('replace');});
document.querySelector('#reset').addEventListener('click',()=>{industry='all';q.value='';page=1;draw('push');q.focus();});
window.addEventListener('popstate',()=>{fromURL();if(q.value.trim())ensureIndex();draw('replace');});
fromURL();if(q.value.trim())ensureIndex();controls.hidden=false;draw('replace');
})();
