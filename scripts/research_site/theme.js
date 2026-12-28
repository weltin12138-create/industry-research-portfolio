(() => {
  'use strict';
  const root=document.documentElement;
  const KEY='weltin-research-appearance';
  const order=['system','light','dark'];
  const choices=new Set(order);
  const media=window.matchMedia('(prefers-color-scheme: dark)');
  function read() {
    try { const v=localStorage.getItem(KEY); return choices.has(v)?v:'system'; }
    catch(_) { return 'system'; }
  }
  let preference=read();
  let control, buttons=[];
  function persist(next) {
    try {
      if(next==='system')localStorage.removeItem(KEY);
      else localStorage.setItem(KEY,next);
    } catch(_) { /* Still works in the current tab if storage is unavailable. */ }
  }
  function apply() {
    const mode=preference==='system'?(media.matches?'dark':'light'):preference;
    root.dataset.theme=mode;
    root.dataset.preference=preference;
    if(control) control.dataset.mode=preference;
    if(buttons.length) {
      buttons.forEach(btn=>{
        const active=btn.dataset.themeOption===preference;
        btn.setAttribute('aria-checked',String(active));
        btn.tabIndex=active?0:-1;
      });
    }
  }
  function choose(next, moveFocus=false) {
    if(!choices.has(next))return;
    preference=next;
    persist(preference);
    apply();
    if(moveFocus){
      const target=buttons.find(btn=>btn.dataset.themeOption===next);
      target?.focus();
    }
  }
  // Runs in <head> before CSS to prevent a flash of the opposite theme.
  apply();
  function syncSystem(){ if(preference==='system')apply(); }
  if(typeof media.addEventListener==='function')media.addEventListener('change',syncSystem);
  else if(typeof media.addListener==='function')media.addListener(syncSystem);
  window.addEventListener('storage',event=>{
    if(event.key===KEY||event.key===null){preference=read();apply();}
  });
  function mount() {
    control=document.querySelector('[data-theme-control]');
    if(!control)return;
    buttons=[...control.querySelectorAll('[data-theme-option]')];
    if(!buttons.length)return;
    apply();
    control.hidden=false;
    buttons.forEach(btn=>{
      btn.addEventListener('click',()=>choose(btn.dataset.themeOption));
    });
    control.addEventListener('keydown',event=>{
      const currentIdx=order.indexOf(preference);
      let nextIdx=-1;
      if(event.key==='ArrowRight'||event.key==='ArrowDown') nextIdx=(currentIdx+1)%order.length;
      else if(event.key==='ArrowLeft'||event.key==='ArrowUp') nextIdx=(currentIdx-1+order.length)%order.length;
      else if(event.key==='Home') nextIdx=0;
      else if(event.key==='End') nextIdx=order.length-1;
      else return;
      event.preventDefault();
      choose(order[nextIdx],true);
    });
  }
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',mount,{once:true});
  else mount();
})();
