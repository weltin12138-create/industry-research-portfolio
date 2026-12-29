#!/usr/bin/env python3
"""Verify the dedicated research themes and navigation without external traffic."""
import argparse
from html import unescape
import re
from urllib.parse import urljoin,unquote
from check_discovery import schema, ROOT, DOCS, CANON
from check_geo import check as check_geo
from topic_content import TOPICS, route

def check(base):
    check_geo(base)
    for lang in ('zh','en'):
        pre='en/' if lang=='en' else ''
        home=(DOCS/pre/'index.html').read_text('utf8')
        for key,item in TOPICS.items():
            p=route(lang,key)
            raw=(DOCS/p/'index.html').read_text('utf8')
            assert f'href="{CANON+p}"' in raw
            assert f'lang="{("en" if lang=="en" else "zh-CN")}"' in raw
            assert p in home and schema(raw)['url']==CANON+p
            assert 'data-report-metrics' not in raw and 'engagement.js' not in raw
            visible=unescape(re.sub(r'<[^>]+>',' ',raw))
            i=int(lang=='en')
            for case in item['cases']:
                assert f'id="{case["id"]}"' in raw and case['body'][i] in visible
                for num in case['refs']:
                    assert f'reports/{case["report"]}/#user-content-ref-{num}' in raw
                for src,_,_ in case['primary']:
                    assert src in unescape(raw)
            assert item['decision'][i] in visible
    print('6 thematic pages, 14 case sections, real report and source links, visible evidence and decisions; no metrics scripting on new pages.')

def browser():
    from functools import partial
    from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
    from threading import Thread
    from playwright.sync_api import sync_playwright
    import os
    class Quiet(SimpleHTTPRequestHandler):
        def log_message(self,*args):pass
        def copyfile(self,source,outputfile):
            try:super().copyfile(source,outputfile)
            except (BrokenPipeError,ConnectionResetError):pass
    srv=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(DOCS)))
    Thread(target=srv.serve_forever,daemon=True).start()
    origin=f'http://127.0.0.1:{srv.server_port}/'
    try:
        with sync_playwright() as pw:
            opts={'executable_path':os.environ['CHROMIUM_BIN']} if os.environ.get('CHROMIUM_BIN') else {}
            browser=pw.chromium.launch(args=['--no-sandbox','--disable-gpu','--disable-dev-shm-usage'],**opts)
            for lang in ('zh','en'):
                pre='en/' if lang=='en' else ''
                for width,height in ((390,844),(1440,900)):
                    ctx=browser.new_context(viewport={'width':width,'height':height},color_scheme='light',reduced_motion='reduce',extra_http_headers={'DNT':'1','Sec-GPC':'1'})
                    ctx.route('**/*',lambda r:r.continue_() if r.request.url.startswith(origin) and r.request.method in ('GET','HEAD') else r.abort())
                    page=ctx.new_page();errors=[];page.on('pageerror',lambda err:errors.append(str(err)))
                    for key,item in TOPICS.items():
                        assert page.goto(origin+pre).status==200
                        nav=page.locator('.nav-mobile' if width<760 else '.nav-desktop .nav-group').first
                        if width<760:
                            nav.locator('summary').click()
                        else:
                            nav.locator('summary').hover()
                        assert nav.get_attribute('open') is not None
                        link=nav.locator(f'a[href$="{route(lang,key)}"]')
                        assert link.count()==1
                        link.click()
                        assert page.url==origin+route(lang,key)
                        assert page.locator('h1').is_visible() and page.locator('#decisions').is_visible()
                        assert page.locator('main section').count()==len(item['cases'])+1
                        for mode in ('light','dark','system'):
                            page.locator(f'[data-theme-option="{mode}"]').click()
                            assert page.locator(f'[data-theme-option="{mode}"]').get_attribute('aria-checked')=='true'
                            assert page.evaluate('document.documentElement.scrollWidth<=window.innerWidth+1')
                        for case in item['cases']:
                            link=page.locator(f'#{case["id"]} a[href*="reports/{case["report"]}/#"]').first
                            href=link.get_attribute('href')
                            target,anchor=urljoin(page.url,href).split('#',1)
                            response=ctx.request.get(target)
                            assert response.ok and f'id="{unquote(anchor)}"' in response.text()
                        page.locator('.lang-link').click()
                        assert page.url==origin+route('en' if lang=='zh' else 'zh',key)
                    assert not errors,errors
                    ctx.close()
            for lang in ('zh','en'):
                ctx=browser.new_context(java_script_enabled=False,viewport={'width':390,'height':844})
                ctx.route('**/*',lambda r:r.continue_() if r.request.url.startswith(origin) and r.request.method in ('GET','HEAD') else r.abort())
                page=ctx.new_page()
                for key in TOPICS:
                    assert page.goto(origin+route(lang,key)).status==200
                    assert page.locator('h1').is_visible() and page.locator('#decisions').is_visible()
                ctx.close()
            browser.close()
    finally:srv.shutdown()
    print('12 topic visits from live homepage navigation, CN/EN x desktop/mobile, 3 theme modes, original section GETs, bilingual switching, 6 additional no-JS reads, no external traffic or production writes.')

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--compare-base',required=True);p.add_argument('--browser',action='store_true')
    args=p.parse_args()
    check(args.compare_base)
    if args.browser:browser()
