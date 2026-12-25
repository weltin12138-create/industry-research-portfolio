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
let index={}, loading=null, indexState='idle', industry='all', page=1;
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
 .then(value=>{for(const k of basic.keys())if(typeof value[k]==='string')index[k]=normalize(value[k]);indexState='ready';}).catch(()=>indexState='fallback')
 .finally(()=>{loading=null;draw('replace',false);});
}
function go(n){
 page=n;draw('push',true);
}
function pageButton(label,n,{disabled=false,current=false,title='' }={}){
 const b=document.createElement('button');b.type='button';b.className='pagination-button';
 b.textContent=label;b.disabled=disabled;b.dataset.page=String(n);
 if(title)b.setAttribute('aria-label',title);if(current)b.setAttribute('aria-current','page');
 b.addEventListener('click',()=>go(n));return b;
}
function paintNav(pages){
 nav.replaceChildren();
 nav.hidden=pages<2;
 if(pages<2)return;
 nav.append(pageButton(words('上一页','Previous'),page-1,{disabled:page===1}));
 for(let n=1;n<=pages;n++)nav.append(pageButton(String(n),n,{current:n===page,title:words('第 '+n+' 页','Page '+n)}));
 nav.append(pageButton(words('下一页','Next'),page+1,{disabled:page===pages}));
}
function draw(save='replace',ensureFocus=false){
 let terms=normalize(q.value).split(' ').filter(Boolean),matched=cards.filter(card=>(industry==='all'||card.dataset.industry===industry)&&terms.every(t=>(basic.get(key(card))+' '+(index[key(card)]||'')).includes(t)));
 let total=matched.length,pages=Math.max(1,Math.ceil(total/PAGE_SIZE));
 // While first fetching the body index, preserve requested page for a deep link.
 if(indexState!=='loading'||!terms.length)page=Math.min(Math.max(1,page),pages);
 let visible=new Set(matched.slice((page-1)*PAGE_SIZE,page*PAGE_SIZE));
 for(const card of cards){const hide=!visible.has(card);if(hide&&!card.hidden)card.dispatchEvent(new CustomEvent('weltin:card-hidden'));card.hidden=hide;}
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
