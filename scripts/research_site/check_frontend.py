#!/usr/bin/env python3
"""Actual Chromium: grouped navigation, the data explorer, direct photo links and responsive visuals."""
import os, threading, json
from pathlib import Path
from http.server import ThreadingHTTPServer
from playwright.sync_api import sync_playwright
from check_browser import Handler, PREFIX,ROOT
def run():
    server=ThreadingHTTPServer(('127.0.0.1',0),Handler);threading.Thread(target=server.serve_forever,daemon=True).start()
    base=f'http://127.0.0.1:{server.server_port}'+PREFIX
    catalog=json.loads((ROOT/'scripts/research_site/catalog.json').read_text());expected={r['slug'] for r in catalog}
    shots=os.environ.get('SITE_SCREENSHOTS')
    if shots:Path(shots).mkdir(parents=True,exist_ok=True)
    chrome=os.environ.get('CHROMIUM_BIN');args={'executable_path':chrome} if chrome else {}
    def width(p):
        w=p.evaluate('()=>[document.documentElement.scrollWidth,innerWidth]')
        assert w[0]<=w[1]+1,(p.url,w)
    with sync_playwright() as pw:
        b=pw.chromium.launch(headless=True,**args)
        for w in [360,768,1440]:
            ctx=b.new_context(viewport={'width':w,'height':920},device_scale_factor=1)
            p=ctx.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
            p.on('response',lambda r:errors.append(str(r.status)+' '+r.url) if r.url.startswith(base) and r.status>=400 else None)
            for locale in ['', 'en/']:
                assert p.goto(base+locale).status==200;width(p)
                assert p.locator('.brand').inner_text()=='Weltin Research'
                assert p.locator('#data [role="tab"]').count()==3
                assert p.locator('#data .insight-panel:visible').count()==1
                if shots and locale=='' and w in (360,1440):p.screenshot(path=str(Path(shots)/f'home-{w}.png'))
                if w>760:
                    summary=p.locator('.nav-desktop details').first.locator('summary')
                    summary.hover();p.wait_for_function("document.querySelector('.nav-desktop details').open")
                    assert p.locator('.nav-research .nav-item:visible').count()==len(catalog)
                    summary.focus();p.keyboard.press('Escape');assert not p.locator('.nav-desktop details').first.evaluate('x=>x.open')
                else:
                    m=p.locator('.nav-mobile summary');m.click()
                    assert p.locator('.nav-mobile details').count()==0
                    assert p.locator('.nav-mobile .nav-item:visible').count()>=len(catalog)
                    m.click();assert not p.locator('.nav-mobile').evaluate('x=>x.open')
                p.locator('.insight').scroll_into_view_if_needed();p.locator('#tab-market').click()
                assert '603,307' in p.locator('#panel-market').inner_text() and '354,226' in p.locator('#panel-market').inner_text()
                if shots and locale=='' and w in (360,1440):p.locator('#data').screenshot(path=str(Path(shots)/f'data-market-{w}.png'),animations='disabled')
                p.locator('#tab-market').press('ArrowRight');assert p.locator('#tab-compute').get_attribute('aria-selected')=='true'
                assert '≈27,600' in p.locator('#panel-compute').inner_text() and '≈9,900' in p.locator('#panel-compute').inner_text()
                assert p.locator('#panel-compute').is_visible();width(p)
                if shots and locale=='' and w in (360,1440):p.locator('#data').screenshot(path=str(Path(shots)/f'data-compute-{w}.png'),animations='disabled')
                p.locator('#tab-compute').press('End');assert p.locator('#tab-cost').get_attribute('aria-selected')=='true'
                assert '1,236.35' in p.locator('#panel-cost').inner_text() and '1,390.00' in p.locator('#panel-cost').inner_text();width(p)
                if shots and locale=='' and w in (360,1440):p.locator('#data').screenshot(path=str(Path(shots)/f'data-cost-{w}.png'),animations='disabled')
                for key,slug in [('market','industrial-humanoid-robots'),('compute','semiconductor-substitution'),('cost','humanoid-components-cost')]:
                    p.locator('#tab-'+key).click()
                    panel=p.locator('#panel-'+key)
                    assert panel.locator('.insight-report').get_attribute('href').endswith('/reports/'+slug+'/') or panel.locator('.insight-report').get_attribute('href').endswith('reports/'+slug+'/')
                    assert panel.locator('a').nth(1).get_attribute('href').endswith('.csv')
                p.locator('#panel-cost .insight-report').click();assert p.url.endswith(locale+'reports/humanoid-components-cost/')
                assert p.locator('.prose').is_visible()
            assert not errors,errors;ctx.close()
        # Ensure all catalog photos, in both languages, really link to the same slug as the actual slide photo.
        ctx=b.new_context(viewport={'width':1440,'height':920},reduced_motion='reduce')
        p=ctx.new_page()
        for locale in ['', 'en/']:
            seen=set()
            for n in range(len(catalog)):
                p.goto(base+locale);p.locator(f'[data-album-go="{n}"]').click()
                a=p.locator('.album-slide.is-current a')
                dest=a.get_attribute('href')
                image=a.locator('img').get_attribute('src');slug=image.split('/')[-2]
                assert dest.endswith('reports/'+slug+'/'),(image,dest)
                seen.add(slug);a.click();assert p.url.endswith(locale+'reports/'+slug+'/')
            assert seen==expected
        ctx.close()
        # Progressive enhancement: native details opens, each data panel and all report cards accessible without JS.
        ctx=b.new_context(viewport={'width':360,'height':800},java_script_enabled=False,reduced_motion='reduce')
        p=ctx.new_page();p.goto(base);assert p.locator('.insight-panel:visible').count()==3 and p.locator('.card:visible').count()==len(catalog)
        p.locator('.nav-mobile summary').click();assert p.locator('.nav-mobile').evaluate('x=>x.open')
        p.locator('.nav-mobile .nav-item').first.click();assert '/reports/' in p.url
        ctx.close();b.close()
    server.shutdown()
    print('Frontend passed: desktop hover/Escape and mobile click navigation, all three keyboard-operated bilingual data panels with exact displayed values/linked reports, no horizontal overflow at 360/768/1440, every album photo opens its matching report in both languages, and native no-JS navigation/data access.')
if __name__=='__main__':run()
