#!/usr/bin/env python3
"""Pixel contrast of text across decorative backdrop, intermediate navigation and catalog growth."""
import os, threading, io, re, json
from PIL import Image
from http.server import ThreadingHTTPServer
from playwright.sync_api import sync_playwright
from check_browser import Handler, PREFIX, ROOT
def lum(c):
    s=[v/255 for v in c]
    return sum(w*(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for w,x in zip((.2126,.7152,.0722),s))
def ratio(c,d):
    l=sorted((lum(c),lum(d)));return (l[1]+.05)/(l[0]+.05)
def run():
    srv=ThreadingHTTPServer(('127.0.0.1',0),Handler);threading.Thread(target=srv.serve_forever,daemon=True).start()
    options={'executable_path':os.environ['CHROMIUM_BIN']} if os.environ.get('CHROMIUM_BIN') else {}
    base=f'http://127.0.0.1:{srv.server_port}'+PREFIX
    worst=100
    catalog=json.loads((ROOT/'scripts/research_site/catalog.json').read_text())
    with sync_playwright() as pw:
        browser=pw.chromium.launch(headless=True,**options)
        for w in [320,390,650,651,700,701,760,761,768,900,1024,1120,1121,1440]:
            for mode in ['light','dark']:
                p=browser.new_page(viewport={'width':w,'height':1050},color_scheme=mode,reduced_motion='reduce',device_scale_factor=1)
                for lang in ['', 'en/']:
                    p.goto(base+lang)
                    # Open each desktop menu at its actual breakpoint.
                    if w>760:
                        for menu in p.locator('.nav-desktop [data-nav]').all():
                            menu.locator('summary').hover()
                            p.wait_for_function("el=>el.open",arg=menu.element_handle())
                            bounds=menu.locator('.nav-panel').bounding_box()
                            assert bounds['x']>=-1 and bounds['x']+bounds['width']<=w+1,(w,mode,lang,bounds)
                            menu.locator('summary').focus();p.keyboard.press('Escape')
                        p.mouse.move(0,0)
                    menu=p.locator('.nav-desktop [data-nav]').first if w>760 else p.locator('.nav-mobile[data-nav]')
                    if w>760:menu.locator('summary').hover()
                    else:menu.locator('summary').click()
                    panel=menu.locator('.nav-panel')
                    panel.wait_for(state='visible')
                    report_links=panel.locator('.nav-cluster .nav-item')
                    assert report_links.count()==len(catalog)
                    last=report_links.last
                    last.scroll_into_view_if_needed()
                    bounds=last.bounding_box()
                    assert bounds['x']>=-1 and bounds['x']+bounds['width']<=w+1 and bounds['y']>=0 and bounds['y']+bounds['height']<=1051,(w,mode,lang,bounds)
                    menu.locator('summary').focus();p.keyboard.press('Escape')
                    p.reload()
                    # Verify the actual complete catalogue; no synthetic indicators.
                    assert p.locator('.album-dot').count()==len(catalog)
                    bounds=p.locator('.album-controls').evaluate("""e=>[...e.querySelectorAll('button')].map(b=>({l:b.getBoundingClientRect().left,r:b.getBoundingClientRect().right,w:b.getBoundingClientRect().width,h:b.getBoundingClientRect().height}))""")
                    assert all(x['l']>=-1 and x['r']<=w+1 and x['w']>=23.9 and x['h']>=23.9 for x in bounds),(w,mode,lang,bounds)
                    p.reload()
                    # Take a screenshot of the actual background under text without text occlusion.
                    selectors=['.hero h1','.hero-lede','.hero-secondary']
                    vals={}
                    for sel in selectors:
                        color=p.locator(sel).evaluate('e=>getComputedStyle(e).color')
                        rects=p.locator(sel).evaluate("""e=>{let r=document.createRange();r.selectNodeContents(e);return [...r.getClientRects()].map(x=>({l:x.left,t:x.top,r:x.right,b:x.bottom}))}""")
                        vals[sel]=([int(v) for v in re.findall(r'\d+',color)[:3]],rects)
                    p.add_style_tag(content=','.join(selectors)+'{color:transparent!important;text-shadow:none!important}')
                    im=Image.open(io.BytesIO(p.screenshot())).convert('RGB');pix=im.load()
                    for sel,(c,boxes) in vals.items():
                        rs=[]
                        for box in boxes:
                            for y in range(max(0,int(box['t'])), min(im.height,int(box['b'])),2):
                                for x in range(max(0,int(box['l'])),min(im.width,int(box['r'])),2):
                                    rs.append(ratio(c,pix[x,y]))
                        if rs:
                            worst=min(worst,min(rs))
                            assert min(rs)>=4.5,(w,mode,lang,sel,round(min(rs),2))
                p.close()
        browser.close()
    srv.shutdown()
    print(f'Pixel contrast: lowest {worst:.2f}:1, two languages, two modes and 14 widths. Mid-width menus fully inside viewport; {len(catalog)} topic indicators and play controls remain visible at >=24px.')
if __name__=='__main__':run()

