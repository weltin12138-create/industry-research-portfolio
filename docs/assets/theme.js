(() => {
  'use strict';
  const root=document.documentElement;
  const KEY='weltin-research-appearance';
  const choices=new Set(['system','light','dark']);
  const media=window.matchMedia('(prefers-color-scheme: dark)');
  function read() {
    try { const v=localStorage.getItem(KEY); return choices.has(v)?v:'system'; }
    catch(_) { return 'system'; }
  }
  let preference=read();
  let select, control;
  function apply() {
    const mode=preference==='system'?(media.matches?'dark':'light'):preference;
    root.dataset.theme=mode;
    root.dataset.preference=preference;
    if(select) select.value=preference;
    if(control) control.dataset.mode=preference;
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
    select=document.querySelector('[data-theme-select]');
    control=document.querySelector('[data-theme-control]');
    if(!select||!control)return;
    apply();
    control.hidden=false;
    select.addEventListener('change',()=>{
      if(!choices.has(select.value))return;
      preference=select.value;
      try {
        if(preference==='system')localStorage.removeItem(KEY);
        else localStorage.setItem(KEY,preference);
      } catch(_) { /* Still works in the current tab if storage is unavailable. */ }
      apply();
    });
  }
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',mount,{once:true});
  else mount();
})();
