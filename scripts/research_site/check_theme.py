#!/usr/bin/env python3
"""Theme, responsive header and chart fidelity checks; no external network."""
import os, json, threading, hashlib, re
from pathlib import Path
from http.server import ThreadingHTTPServer
from playwright.sync_api import sync_playwright
from check_browser import ROOT, Handler, PREFIX
def run():
    server=ThreadingHTTPServer(('127.0.0.1',0),Handler);threading.Thread(target=server.serve_forever,daemon=True).start()
    base=f'http://127.0.0.1:{server.server_port}'+PREFIX
    catalog=json.loads((ROOT/'scripts/research_site/catalog.json').read_text())
    shots=Path(os.environ.get('SITE_SCREENSHOTS','/tmp/weltin-theme-v3-proof'));shots.mkdir(parents=True,exist_ok=True)
    options={'executable_path':os.environ['CHROMIUM_BIN']} if os.environ.get('CHROMIUM_BIN') else {}
    def assert_mode(p, mode, pref=None):
        want='rgb(18, 29, 32)' if mode=='dark' else 'rgb(248, 249, 245)'
        p.wait_for_function('(wanted)=>document.body&&getComputedStyle(document.body).backgroundColor===wanted',arg=want,timeout=3000)
        assert p.evaluate('()=>getComputedStyle(document.body).backgroundColor')==want,(p.url,mode)
        assert p.locator('html').get_attribute('data-theme')==mode
        if pref:
            assert p.locator('html').get_attribute('data-preference')==pref
            assert p.locator(f'[data-theme-option="{pref}"]').get_attribute('aria-checked')=='true'
            assert p.locator('[data-theme-control]').get_attribute('data-mode')==pref
    def check_art(p,mode):
        name='hero-background-dark.webp' if mode=='dark' else 'hero-background.webp'
        actual=p.locator('.hero-backdrop').evaluate('e=>getComputedStyle(e).backgroundImage')
        assert actual.count('url(')==1 and actual.endswith('/'+name+'")'),(mode,actual)
        decoded=p.evaluate("""async name=>{let im=new Image();im.src=new URL(name,document.querySelector('link[rel="icon"]').href);await im.decode();return [im.naturalWidth,im.naturalHeight]}""",name)
        assert decoded==[1774,887],(mode,decoded)
    def width(p):
        assert p.evaluate('()=>document.documentElement.scrollWidth<=innerWidth+1'),(p.url,p.viewport_size)
        assert p.evaluate('()=>{const a=document.querySelector(".brand").getBoundingClientRect(), b=document.querySelector(".header-links").getBoundingClientRect();return a.right<=b.left+1&&b.right<=innerWidth+1}'),('overlapping header',p.url,p.viewport_size)
    def contrast(p,selector):
        # Solids and transparent backgrounds up the ancestor chain; decorative hero background tested separately.
        value=p.locator(selector).first.evaluate("""el=>{function lum(c){let a=c.match(/[0-9.]+/g).slice(0,3).map(Number).map(v=>{v/=255;return v<=.04045?v/12.92:((v+.055)/1.055)**2.4});return .2126*a[0]+.7152*a[1]+.0722*a[2]}const f=getComputedStyle(el).color;let node=el,bg;while(node){let c=getComputedStyle(node).backgroundColor;if(!c.startsWith('rgba')||Number(c.match(/[0-9.]+/g)[3])>0.99){bg=c;break}node=node.parentElement}if(!bg)bg=getComputedStyle(document.body).backgroundColor;let ls=[lum(f),lum(bg)].sort((a,b)=>a-b);return {ratio:(ls[1]+.05)/(ls[0]+.05),f,bg}}""")
        assert value['ratio']>=4.5,(selector,p.url,value)
    with sync_playwright() as pw:
        browser=pw.chromium.launch(headless=True,**options)
        for w in [320,390,768,1440]:
            ctx=browser.new_context(viewport={'width':w,'height':900},color_scheme='dark',has_touch=w<=390,is_mobile=w<=390,device_scale_factor=1,reduced_motion='reduce')
            p=ctx.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
            p.on('response',lambda r:errors.append(str(r.status)+' '+r.url) if r.url.startswith(base) and r.status>=400 else None)
            for lang in ['', 'en/']:
                p.goto(base+lang);p.locator('[data-theme-option="system"]').click();assert_mode(p,'dark','system');width(p)
                assert p.locator('.hero-provenance').count()==0
                credits_link=p.locator('.site-footer a[href$="photo-credits/"]')
                assert credits_link.is_visible()
                check_art(p,'dark')
                for mode in ['light','dark']:
                    p.locator(f'[data-theme-option="{mode}"]').click();assert_mode(p,mode,mode);check_art(p,mode);width(p)
                    for s in ['.brand','.nav-mobile summary' if w<=760 else '.nav-desktop summary','.card-meta','.card-title a','.card-tail small','.insight-intro>p','.insight-tabs button[aria-selected=true]','.insight-kicker','.insight-number','.insight-note','.footer-items a']:
                        contrast(p,s)
                    if w in [390,1440] and not lang:
                        p.evaluate('scrollTo(0,0)');p.screenshot(path=str(shots/f'homepage-{w}-{mode}.png'))
                        p.locator('#data').screenshot(path=str(shots/f'data-{w}-{mode}.png'))
                    p.locator('a.lang-link').click();assert_mode(p,mode,mode);width(p);p.locator('a.lang-link').click()
                    p.reload();assert_mode(p,mode,mode)
                    p.locator('.card-title a').first.click();assert_mode(p,mode,mode);width(p)
                    for s in ['.prose p','.prose h2','.prose th','.prose td','.article-meta strong','.keyword' if p.locator('.keyword').count() else '.keywords','.resource-links a']:
                        if p.locator(s).count():contrast(p,s)
                    if p.locator('.chart-link').count():assert p.locator('.chart-link').first.evaluate('e=>getComputedStyle(e).backgroundColor')=='rgb(255, 255, 255)'
                    if w in [390,1440] and not lang:
                        p.evaluate('scrollTo(0,0)');p.screenshot(path=str(shots/f'reader-{w}-{mode}.png'))
                    p.locator('.site-footer a[href$="photo-credits/"]').click();assert_mode(p,mode,mode);width(p)
                    assert p.locator('.background-credit').count()==0 and p.locator('.rights-head p').is_visible() and 'AI' in p.locator('.rights-head p').inner_text()
                    p.locator('.brand').click();assert_mode(p,mode,mode)
                # Keyboard navigation on the segmented theme switcher.
                p.locator('[data-theme-option="system"]').click()
                p.locator('[data-theme-option="system"]').focus()
                p.keyboard.press('ArrowRight');assert_mode(p,'light','light')
                p.keyboard.press('ArrowRight');assert_mode(p,'dark','dark')
                p.keyboard.press('ArrowRight');assert_mode(p,'dark','system')
                # System changes take effect in-page, whereas an explicit mode does not.
                p.emulate_media(color_scheme='light',reduced_motion='reduce');p.wait_for_function("document.documentElement.dataset.theme==='light'");assert_mode(p,'light','system')
                p.locator('[data-theme-option="light"]').click()
                p.emulate_media(color_scheme='dark',reduced_motion='reduce');assert_mode(p,'light','light');check_art(p,'light')
                p.locator('[data-theme-option="system"]').click();assert_mode(p,'dark','system')
            assert not errors,errors;ctx.close()
        # Every bilingual report and credits page respects both preferences; chart bytes remain part of verify.py.
        ctx=browser.new_context(viewport={'width':1440,'height':900},color_scheme='light',reduced_motion='reduce')
        p=ctx.new_page();p.goto(base)
        for mode in ['light','dark']:
            p.locator(f'[data-theme-option="{mode}"]').click()
            for lang in ['', 'en/']:
                for row in catalog:
                    assert p.goto(base+lang+'reports/'+row['slug']+'/').status==200
                    assert_mode(p,mode,mode);width(p)
                    assert p.locator('.prose').is_visible()
                    contrast(p,'.prose p');contrast(p,'.prose h2')
        p2=ctx.new_page();p2.goto(base);assert_mode(p2,'dark','dark')
        p.locator('[data-theme-option="light"]').click();p2.wait_for_function("document.documentElement.dataset.theme==='light'");assert_mode(p2,'light','light')
        p2.locator('[data-theme-option="system"]').click();p.wait_for_function("document.documentElement.dataset.preference==='system'");assert_mode(p,'light','system')
        ctx.close()
        # JS-disabled system fallback; no broken appearance selector.
        ctx=browser.new_context(java_script_enabled=False,viewport={'width':320,'height':800},color_scheme='dark')
        p=ctx.new_page();p.goto(base);assert p.evaluate('()=>getComputedStyle(document.body).backgroundColor')=='rgb(18, 29, 32)'
        assert not p.locator('[data-theme-control]').is_visible();check_art(p,'dark');width(p)
        p.emulate_media(color_scheme='light');assert p.evaluate('()=>getComputedStyle(document.body).backgroundColor')=='rgb(248, 249, 245)';check_art(p,'light')
        ctx.close();browser.close()
    server.shutdown()
    print(f'Appearance validated: system, manual light/dark, reload, language, all {2*len(catalog)} article pages, credits, cross-tab, no JS, 320–1440px, 4.5 text contrast, intact report charts, AI-assisted decorative imagery attribution in the image credits introduction.')
if __name__=='__main__':run()

