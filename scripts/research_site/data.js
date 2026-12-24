(() => {
 'use strict';
 const section=document.querySelector('#data');if(!section)return;
 const list=section.querySelector('.insight-tabs'), tabs=[...list.querySelectorAll('[data-insight-tab]')], panels=[...section.querySelectorAll('[data-insight-panel]')];
 if(!tabs.length||tabs.length!==panels.length)return;
 list.hidden=false;list.setAttribute('role','tablist');list.setAttribute('aria-label',document.documentElement.lang==='en'?'Select a research data example':'选择研究数据示例');
 function set(key,focus=false){
   tabs.forEach(b=>{
     const on=b.dataset.insightTab===key;
     b.setAttribute('role','tab');b.setAttribute('aria-controls','panel-'+b.dataset.insightTab);b.setAttribute('aria-selected',String(on));b.tabIndex=on?0:-1;
     if(on&&focus)b.focus();
   });
   panels.forEach(p=>{
     const on=p.dataset.insightPanel===key;
     p.hidden=!on;p.setAttribute('role','tabpanel');p.setAttribute('aria-labelledby','tab-'+p.dataset.insightPanel);p.tabIndex=0;
     if(on){p.classList.remove('insight-enter');void p.offsetWidth;p.classList.add('insight-enter');}
   });
   section.dataset.activeInsight=key;
 }
 tabs.forEach((b,i)=>{
   b.addEventListener('click',()=>set(b.dataset.insightTab));
   b.addEventListener('keydown',e=>{
     let k;
     if(e.key==='ArrowRight')k=(i+1)%tabs.length;
     else if(e.key==='ArrowLeft')k=(i+tabs.length-1)%tabs.length;
     else if(e.key==='Home')k=0;
     else if(e.key==='End')k=tabs.length-1;
     else return;
     e.preventDefault();set(tabs[k].dataset.insightTab,true);
   });
 });
 set(tabs[0].dataset.insightTab);
})();
