#!/usr/bin/env python3
"""Browser interaction tests for autoplay, circular slides and accessible controls."""
import os, threading, time
from pathlib import Path
from http.server import ThreadingHTTPServer
from playwright.sync_api import sync_playwright
from check_browser import Handler, PREFIX, ROOT
def run():
    import json
    catalog=json.loads((ROOT/'scripts/research_site/catalog.json').read_text())
    server=ThreadingHTTPServer(('127.0.0.1',0),Handler)
    threading.Thread(target=server.serve_forever,daemon=True).start()
    base=f'http://127.0.0.1:{server.server_port}'+PREFIX
    args={}
    chrome=os.environ.get('CHROMIUM_BIN')
    if chrome:args['executable_path']=chrome
    def active(p): return int(p.locator('[data-album]').get_attribute('data-active-index'))
    def wait(p,k):
        p.wait_for_function("(k)=>{let a=document.querySelector('[data-album]');return +a.dataset.activeIndex===k && a.dataset.animating!=='true'}",arg=k,timeout=8000)
        assert p.locator('.album-slide.is-current').count()==1
        assert p.locator('.album-slide.is-neighbor').count()==2
        assert p.locator('.album-slide a[tabindex="0"]').count()==1
        # The active card must always be centered, including the normalized wrap copy.
        coords=p.locator('.album-window').evaluate("w=>{const a=w.querySelector('.is-current').getBoundingClientRect(),b=w.getBoundingClientRect();return [a.x+a.width/2,b.x+b.width/2]}")
        assert abs(coords[0]-coords[1])<=1.5,coords
    def image_visibility(p):
        vals=p.locator('.album-window').evaluate("""w=>{
          const b=w.getBoundingClientRect(),m=w.querySelector('.is-current').getBoundingClientRect();
          return [...w.querySelectorAll('.is-neighbor')].map(s=>{
            let r=s.getBoundingClientRect();
            let visible=s.classList.contains('is-previous')?m.left-Math.max(b.left,r.left):Math.min(b.right,r.right)-m.right;
            let overlap=Math.min(r.right,m.right)-Math.max(r.left,m.left);
            return [visible,overlap,+getComputedStyle(s).opacity,+getComputedStyle(s).zIndex]
          })
        }""")
        assert all(v[0]>=17 and v[1]>50 and 0<v[2]<1 and v[3]==2 for v in vals),vals
        arrows=p.locator('.album-window').evaluate("""w=>{
          let m=w.querySelector('.is-current').getBoundingClientRect();
          let a=w.querySelector('[data-album-prev]').getBoundingClientRect(),b=w.querySelector('[data-album-next]').getBoundingClientRect();
          return [a.x+a.width/2<m.x,b.x+b.width/2>m.right,Math.abs(a.y+a.height/2-m.y-m.height/2)<9,Math.abs(b.y+b.height/2-m.y-m.height/2)<9]
        }""")
        assert all(arrows),arrows
    def exposed_point(p,side):
        curr=p.locator('.album-slide.is-current').bounding_box()
        side_box=p.locator('.album-slide.is-neighbor').first.bounding_box() if side=='left' else p.locator('.album-slide.is-neighbor').last.bounding_box()
        win=p.locator('.album-window').bounding_box()
        lo,hi=(max(win['x'],side_box['x']),curr['x']) if side=='left' else (curr['x']+curr['width'],min(win['x']+win['width'],side_box['x']+side_box['width']))
        return (lo+hi)/2,side_box['y']+side_box['height']*.22
    with sync_playwright() as pw:
        b=pw.chromium.launch(headless=True,**args)
        ctx=b.new_context(viewport={'width':1440,'height':950})
        p=ctx.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
        assert p.goto(base).status==200;wait(p,0);image_visibility(p)
        # Real browser clock: slide cannot advance early, and automatically advances around five seconds.
        started=time.monotonic();p.wait_for_timeout(4400);assert active(p)==0
        wait(p,1);assert 4.8<=time.monotonic()-started<7.8
        # Mouseover freezes autoplay across a full interval.
        p.locator('.album-slide.is-current .album-photo').hover();p.wait_for_timeout(5400);assert active(p)==1
        p.mouse.move(0,0);p.locator('[data-album-play]').click()
        assert p.locator('[data-album]').get_attribute('data-playing')=='false'
        # Forward wrap 1->...->5->0 and backward wrap 0->5, repeat.
        for k in list(range(2,len(catalog)))+[0]+list(range(1,len(catalog)))+[0]:
            p.locator('[data-album-next]').click();wait(p,k)
        for k in list(range(len(catalog)-1,-1,-1))+[len(catalog)-1]:
            p.locator('[data-album-prev]').click();wait(p,k)
        p.locator('[data-album-go="0"]').click();wait(p,0)
        p.locator('[data-album-go="3"]').click();wait(p,3)
        # Focused image supports arrow keys and transfers focus to the new current image.
        p.locator('.is-current a').focus();p.keyboard.press('ArrowRight');wait(p,4)
        assert p.evaluate("document.activeElement===document.querySelector('.is-current a')")
        p.keyboard.press('ArrowLeft');wait(p,3)
        # Hover over visible neighboring slice to check it's interactive, then click it.
        right=p.locator('.album-slide.is-neighbor').last
        x,y=exposed_point(p,'right')
        p.mouse.move(x,y);p.wait_for_timeout(260)
        assert float(right.evaluate("s=>getComputedStyle(s).opacity"))>.49
        # The visible neighbor itself now opens its own report, rather than only rotating.
        report=right.locator('a').get_attribute('href')
        p.mouse.click(x,y);p.wait_for_url('**/'+report.lstrip('./'));assert p.url.endswith(report.lstrip('./'))
        p.goto(base);wait(p,0)
        # Same for left preview and the centered photograph.
        left=p.locator('.album-slide.is-neighbor').first
        x,y=exposed_point(p,'left')
        report=left.locator('a').get_attribute('href')
        p.mouse.click(x,y);p.wait_for_url('**/'+report.lstrip('./'));assert p.url.endswith(report.lstrip('./'))
        p.goto(base);wait(p,0)
        report=p.locator('.is-current a').get_attribute('href')
        p.locator('.is-current a').click();assert p.url.endswith(report.lstrip('./'))
        p.goto(base);wait(p,0)
        # Focus pause; focus-within remains paused even when mouse leaves.
        p.locator('[data-album-next]').focus();p.mouse.move(0,0);p.wait_for_timeout(5250);assert active(p)==0
        p.locator('h1').evaluate("e=>{e.tabIndex=-1;e.focus()}");wait(p,1)
        # Simulate visibilitychange while document reports background, exercise scheduling branch.
        p.evaluate("Object.defineProperty(document,'hidden',{configurable:true,get:()=>true});document.dispatchEvent(new Event('visibilitychange'))")
        p.wait_for_timeout(5250);assert active(p)==1
        p.evaluate("delete document.hidden;document.dispatchEvent(new Event('visibilitychange'))")
        wait(p,2)
        p.goto(base+'en/');wait(p,0);assert p.locator('.brand').inner_text()=='Weltin Research'
        p.locator('.site-footer a').first.click();assert p.url.endswith('/en/photo-credits/')
        assert p.locator('.credit-item').count()==len(catalog)
        p.locator('a.lang-link').click();assert p.url.endswith('/photo-credits/') and '/en/photo-credits/' not in p.url
        assert p.locator('.credit-item').count()==len(catalog)
        assert not errors,errors;ctx.close()
        # Actual mobile pointer sequence via Chromium touch events.
        ctx=b.new_context(viewport={'width':390,'height':844},has_touch=True,is_mobile=True,device_scale_factor=1)
        p=ctx.new_page();p.goto(base);wait(p,0);image_visibility(p)
        bb=p.locator('.album-window').bounding_box();x=bb['x']+bb['width']*.65;y=bb['y']+bb['height']*.5
        cdp=ctx.new_cdp_session(p)
        cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x,'y':y}]})
        for d in (20,45,75,115):
            cdp.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':x-d,'y':y}]})
            p.wait_for_timeout(22)
        cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})
        wait(p,1);assert p.url==base
        play=p.locator('[data-album-play]')
        # Touch clicks may retain focus; explicit Play must really resume anyway.
        play.tap();assert p.locator('[data-album]').get_attribute('data-playing')=='false'
        play.tap();assert p.locator('[data-album]').get_attribute('data-playing')=='true'
        wait(p,2);ctx.close()
        # Reduced motion begins paused; manual clicks switch without animated translate.
        ctx=b.new_context(viewport={'width':768,'height':950},reduced_motion='reduce')
        p=ctx.new_page();p.goto(base);wait(p,0);assert p.locator('[data-album]').get_attribute('data-playing')=='false'
        p.locator('[data-album-next]').click();wait(p,1)
        assert float(p.locator('.album-track').evaluate("s=>parseFloat(getComputedStyle(s).transitionDuration)"))==0;ctx.close()
        # No JS: single lead image still links correctly, full report index and credits remain available.
        ctx=b.new_context(java_script_enabled=False,viewport={'width':360,'height':800})
        p=ctx.new_page();p.goto(base);assert p.locator('.album-slide:visible').count()==1 and p.locator('.card:visible').count()==len(catalog)
        assert not p.locator('.album-controls').is_visible() and not p.locator('.album-edges').is_visible()
        p.locator('.site-footer a').first.click();assert p.locator('.credit-item').count()==len(catalog)
        ctx.close();b.close()
    server.shutdown()
    print('Album passed: measured autoplay, hover/focus pause, simulated visibility state, explicit pause, repeated forward/back wraps, dots, keyboard/focus, side hover/click, working article links, CDP touchscreen swipe, reduced motion, no-JS and bilingual attribution pages.')
if __name__=='__main__':run()
