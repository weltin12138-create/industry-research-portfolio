(() => {
  'use strict';
  const controls = document.querySelector('.controls');
  if (!controls) return;
  const q = document.querySelector('#q'), buttons = [...document.querySelectorAll('[data-filter]')];
  const cards = [...document.querySelectorAll('.card[data-industry]')], status = document.getElementById('matches'), empty = document.querySelector('.empty');
  const u = new URL(location.href);
  let industry = buttons.some(b => b.dataset.filter === u.searchParams.get('industry')) ? u.searchParams.get('industry') : 'all';
  q.value = (u.searchParams.get('q') || '').slice(0,150);
  const normalize = s => s.normalize('NFKC').toLocaleLowerCase().replace(/\s+/g,' ').trim();
  const draw = (save=false) => {
    const terms = normalize(q.value).split(' ').filter(Boolean);
    let n=0;
    for(const card of cards){
      const corpus = normalize(card.dataset.search+' '+card.textContent);
      card.hidden = (industry !== 'all' && card.dataset.industry !== industry) || terms.some(t => !corpus.includes(t));
      if(!card.hidden) n++;
    }
    for(const b of buttons) b.setAttribute('aria-pressed',String(b.dataset.filter === industry));
    empty.hidden = n!==0;
    status.textContent = document.documentElement.lang === 'en' ? n+' of '+cards.length+' reports' : '显示 '+n+' / '+cards.length+' 篇报告';
    if(save){const url=new URL(location.href); const s=q.value.trim(); if(s) url.searchParams.set('q',s); else url.searchParams.delete('q'); if(industry==='all') url.searchParams.delete('industry'); else url.searchParams.set('industry',industry); history.replaceState(null,'',url);}
    const other = document.querySelector('a.lang-link');
    if(other){const alt=new URL(other.href);alt.search=location.search;other.href=alt.href;}
  };
  for(const b of buttons)b.addEventListener('click',()=>{industry=b.dataset.filter;draw(true);});
  q.addEventListener('input',()=>draw(true));
  document.querySelector('#reset').addEventListener('click',()=>{industry='all';q.value='';draw(true);q.focus();});
  controls.hidden=false;draw();
})();
