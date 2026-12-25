#!/usr/bin/env python3
"""Chromium visual/functional checks for the flat research index and layered photo deck."""
import os,threading,json
from pathlib import Path
from http.server import ThreadingHTTPServer
from playwright.sync_api import sync_playwright
from check_browser import Handler,PREFIX,ROOT
def run():
    server=ThreadingHTTPServer(('127.0.0.1',0),Handler);threading.Thread(target=server.serve_forever,daemon=True).start()
    base=f'http://127.0.0.1:{server.server_port}'+PREFIX
    args={};chrome=os.environ.get('CHROMIUM_BIN')
    if chrome:args['executable_path']=chrome
    screenshots=os.environ.get('SITE_SCREENSHOTS')
    if screenshots:Path(screenshots).mkdir(parents=True,exist_ok=True)
    def width(p):
        a=p.evaluate('()=>[document.documentElement.scrollWidth,innerWidth]')
        assert a[0]<=a[1]+1,a
    with sync_playwright() as pw:
        b=pw.chromium.launch(headless=True,**args)
        for w,mobile in ((320,True),(390,True),(768,False),(1440,False)):
            ctx=b.new_context(viewport={'width':w,'height':900},has_touch=mobile,is_mobile=mobile,device_scale_factor=1)
            p=ctx.new_page()
            for lang in ('','en/'):
                p.goto(base+lang);p.wait_for_function("document.querySelector('[data-album]').dataset.activeIndex==='0'")
                p.locator('[data-album-play]').click();p.mouse.move(0,0)
                assert not p.locator('.eyebrow').count();width(p)
                categories=set(p.locator('.card-meta').all_text_contents())
                assert categories==({'半导体','具身智能','消费电子'} if not lang else {'Semiconductors','Embodied AI','Consumer electronics'}),categories
                assert p.locator('.hero-backdrop').count()==1
                card=p.locator('.card').first
                styles=card.evaluate("e=>{let s=getComputedStyle(e);return [s.backgroundColor,s.boxShadow,s.borderTopWidth]}")
                assert styles==['rgba(0, 0, 0, 0)','none','0px'],styles
                styles=p.locator('.insight').evaluate("e=>{let s=getComputedStyle(e);return [s.backgroundColor,s.borderRadius,s.borderRightWidth]}")
                assert styles==['rgba(0, 0, 0, 0)','0px','0px'],styles
                if not lang and screenshots:p.screenshot(path=str(Path(screenshots)/f'home-{w}.png'))
                if mobile:
                    brief=card.locator('.card-brief');assert brief.is_visible()
                    brief.locator('summary').tap()
                    assert brief.evaluate('e=>e.open') and brief.locator('p').is_visible()
                    text=brief.locator('p').inner_text();assert len(text)>20
                    brief.locator('summary').tap();assert not brief.evaluate('e=>e.open')
                else:
                    media=card.locator('.card-media')
                    peek=card.locator('.card-peek');assert float(peek.evaluate('e=>getComputedStyle(e).opacity'))==0
                    media.scroll_into_view_if_needed();media.hover();p.wait_for_timeout(420)
                    assert float(peek.evaluate('e=>getComputedStyle(e).opacity'))==0
                    p.wait_for_timeout(1200)
                    assert float(peek.evaluate('e=>getComputedStyle(e).opacity'))>=.97
                    assert peek.evaluate('e=>getComputedStyle(e).pointerEvents')=='none'
                    assert media.locator('img').evaluate("e=>new DOMMatrixReadOnly(getComputedStyle(e).transform).a")>1.015
                    if not lang and screenshots:card.screenshot(path=str(Path(screenshots)/f'hover-{w}.png'),animations='disabled')
                    p.mouse.move(0,0);p.wait_for_timeout(850)
                    assert float(peek.evaluate('e=>getComputedStyle(e).opacity'))<.04
                    card.locator('.card-image').focus();p.wait_for_timeout(1600)
                    assert float(peek.evaluate('e=>getComputedStyle(e).opacity'))>=.97
                    p.keyboard.press('Escape');p.wait_for_timeout(600)
                    assert float(peek.evaluate('e=>getComputedStyle(e).opacity'))<.05
                dest=card.locator('.card-image').get_attribute('href')
                card.locator('.card-image').click();p.wait_for_url('**/'+dest.lstrip('./'));assert p.url.endswith(dest.lstrip('./'))
                assert p.locator('.prose').is_visible()
            ctx.close()
        # The text disclosure is accessible without JavaScript on touch, reduced motion removes the delay.
        ctx=b.new_context(viewport={'width':390,'height':844},has_touch=True,is_mobile=True,java_script_enabled=False,reduced_motion='reduce')
        p=ctx.new_page();p.goto(base);p.locator('.card-brief summary').first.tap()
        assert p.locator('.card-brief p').first.is_visible()
        assert p.locator('.album-slide:visible').count()==1 and not p.locator('.album-edges').is_visible()
        ctx.close();b.close()
    server.shutdown()
    print('Editorial passed: category-only labels, flat layout, overlapping-photo structure, delayed hover + slight scale, non-blocking summaries, equivalent keyboard focus/touch/no-JS disclosure, reduced motion and actual article links in both languages.')
if __name__=='__main__':run()
