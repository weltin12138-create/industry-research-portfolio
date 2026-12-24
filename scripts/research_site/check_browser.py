#!/usr/bin/env python3
"""Optional live browser smoke test: Python Playwright + Chromium, no remote server required."""
import json, os, shutil, tempfile, threading
from pathlib import Path
from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
from urllib.parse import unquote,urlparse
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[2]; DOCS=ROOT/'docs'; PREFIX='/industry-research-portfolio/'
class Handler(SimpleHTTPRequestHandler):
    def translate_path(self, request):
        path=unquote(urlparse(request).path)
        if not path.startswith(PREFIX): return str(DOCS/'_not_found_')
        rel=path[len(PREFIX):]; target=(DOCS/rel).resolve()
        return str(target if target.is_relative_to(DOCS) else DOCS/'_not_found_')
    def log_message(self,*a): pass
def run():
    srv=ThreadingHTTPServer(('127.0.0.1',0),Handler); t=threading.Thread(target=srv.serve_forever,daemon=True);t.start()
    base=f'http://127.0.0.1:{srv.server_port}'+PREFIX
    catalog=json.loads((ROOT/'scripts/research_site/catalog.json').read_text())
    screenshots=os.environ.get('SITE_SCREENSHOTS')
    if screenshots:Path(screenshots).mkdir(parents=True,exist_ok=True)
    with sync_playwright() as pw:
        extra={};chrom=os.environ.get('CHROMIUM_BIN')
        if chrom:extra['executable_path']=chrom
        b=pw.chromium.launch(headless=True,**extra)
        for w in (360,768,1440):
            c=b.new_context(viewport={'width':w,'height':950},device_scale_factor=1)
            p=c.new_page(); errors=[];p.on('pageerror',lambda ex:errors.append(str(ex)));p.on('response',lambda r:errors.append(str(r.status)+' '+r.url) if r.url.startswith(base) and r.status>=400 else None)
            assert p.goto(base).status==200
            assert p.locator('.card:visible').count()==len(catalog) and p.locator('.controls').is_visible()
            def width():
                sizes=p.evaluate('() => [document.documentElement.scrollWidth, innerWidth]')
                assert sizes[0]<=sizes[1]+1,(p.url,w,sizes)
            width()
            if screenshots and w in (360,1440):p.screenshot(path=str(Path(screenshots)/f'home-{w}.png'))
            p.get_by_role('button',name='具身智能',exact=True).click();assert p.locator('.card:visible').count()==sum(r['industry']=='embodied' for r in catalog)
            if any(r['industry']=='consumer' for r in catalog):
                p.get_by_role('button',name='消费电子',exact=True).click();assert p.locator('.card:visible').count()==sum(r['industry']=='consumer' for r in catalog)
            p.get_by_role('button',name='全部',exact=True).click();p.locator('#q').fill('寒武纪');assert p.locator('.card:visible').count()>=1; p.locator('#q').fill('优必选');before=p.locator('.card:visible').count();assert before>=1
            p.locator('a.lang-link').click();assert p.locator('html').get_attribute('lang')=='en' and p.locator('.card:visible').count()==before
            p.locator('#q').fill('no-such-issuer-000');assert p.locator('.empty').is_visible()
            p.locator('#reset').click();assert p.locator('.card:visible').count()==len(catalog)
            p.locator('.card-title a').first.click();assert f"/en/reports/{catalog[0]['slug']}/" in p.url
            for lang in ('','en/'):
                for row in catalog:
                    assert p.goto(base+lang+'reports/'+row['slug']+'/').status==200
                    width();assert p.locator('.prose h2').count()>=8
                    cover=p.locator('.cover-figure img');assert cover.is_visible()
                    cover.evaluate('img=>img.decode()')
                    assert cover.evaluate('x=>x.naturalWidth')>0
                    assert p.locator('#cover-caption').is_visible()
                    assert p.locator('[href="#photo-credit"]').is_visible()
                    p.locator('a.lang-link').click()
                    expected='' if lang=='en/' else 'en/'
                    assert p.url.endswith(expected+'reports/'+row['slug']+'/')
                    p.locator('a.lang-link').click()
                    assert p.url.endswith(lang+'reports/'+row['slug']+'/')
                    if w==360:
                        p.locator('.mobile-toc summary').click();p.locator('.mobile-toc a').nth(1).click();assert '#' in p.url
                    ref=p.locator('.prose a[href^="#user-content-ref"]').first;dest=ref.get_attribute('href')
                    ref.click();assert p.evaluate("document.getElementById(location.hash.slice(1))!==null")
                    for img in p.locator('.chart-link img').all():
                        img.scroll_into_view_if_needed();img.evaluate('img=>img.decode()');assert img.evaluate('x=>x.naturalWidth')>0
                    if row['slug']=='industrial-humanoid-robots' and lang=='' and screenshots and w in (360,1440):
                        p.evaluate('scrollTo(0,0)');p.screenshot(path=str(Path(screenshots)/f'reader-{w}.png'))
            assert not errors,errors;c.close()
        c=b.new_context(java_script_enabled=False,viewport={'width':360,'height':800})
        p=c.new_page();p.goto(base);assert p.locator('.card:visible').count()==len(catalog)
        p.locator('.card-title a').first.click();assert p.locator('.prose table').count()>3;c.close();b.close()
    srv.shutdown()
    print('Chromium: 360, 768, 1440 px; all bilingual full texts, chart loads, in-page references, mobile contents, industry/company search, zero-results reset, language switch, no-JS reading and page width passed.')
if __name__=='__main__':run()
