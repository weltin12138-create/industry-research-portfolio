#!/usr/bin/env python3
"""Reproducible offline and optional real browser audit of the GEO pilot."""
import argparse, csv, hashlib, os, re, subprocess
from decimal import Decimal
from pathlib import Path
from urllib.parse import unquote, urlsplit
from html import unescape
from check_discovery import schema, verify, CANON, ROOT, DOCS
import geo_content

def check(base):
    verify(base)
    assert not subprocess.check_output(['git','diff',base,'--','reports','output','datasets','models'],cwd=ROOT)
    for lang in ('zh','en'):
        pre='en/' if lang=='en' else ''
        for slug,(section,zh,en,refs) in geo_content.FINDINGS.items():
            raw=(DOCS/pre/'reports'/slug/'index.html').read_text('utf8')
            item=re.search(r'<li id="key-finding">(.*?)</li>',raw,re.S)[1]
            assert unescape(zh if lang=='zh' else en) in unescape(item), slug
            links=re.findall(r'href="#([^"]+)"',item)
            assert links[0].startswith(f'{section:02d}-')
            assert links[1:]==['user-content-ref-'+str(ref) for ref in refs]
            assert all(f'id="{anchor}"' in raw for anchor in links)
            if slug in geo_content.ORIGINAL_MIRRORS:
                assert geo_content.ORIGINAL_MIRRORS[slug][0] in item
        route=geo_content.dataset_path(lang)
        raw=(DOCS/route/'index.html').read_text('utf8')
        ds=schema(raw)['mainEntity']
        catalog=schema((DOCS/pre/'data/index.html').read_text('utf8'))['mainEntity']['dataset']
        assert ds==next(obj for obj in catalog if obj['@id']==CANON+'data/#dataset-'+geo_content.DATASET_KEY)
        assert ds['url']==ds['sameAs']==CANON+route and ds['description'] in unescape(raw)
        csvpath=ROOT/'datasets'/(geo_content.DATASET_KEY+'.csv')
        csv_public=DOCS/'assets/data-files/datasets'/csvpath.name
        assert csv_public.read_bytes()==csvpath.read_bytes()
        rows={x['ticker']:x for x in csv.DictReader(csvpath.open(encoding='utf-8-sig'))}
        for ticker in ('300236.SZ','688019.SH'):
            record=rows[ticker]
            assert record['currency']=='CNY' and record['unit']=='billion' and record['fiscal_year_end']=='2025-12-31'
            rev,cost=map(Decimal,(record['revenue'],record['cost_of_sales_or_revenue']))
            margin=(rev-cost)/rev*100
            assert f'{rev:.6f}</td><td>{cost:.6f}</td><td>{margin:.2f}%</td>' in raw
            assert record['source_url'] in raw
    assert hashlib.sha256((DOCS/'assets/data-files/datasets'/f'{geo_content.DATASET_KEY}.csv').read_bytes()).digest()==hashlib.sha256((ROOT/'datasets'/f'{geo_content.DATASET_KEY}.csv').read_bytes()).digest()
    print('10 evidence guide anchors; 2 Dataset detail pages; matching JSON-LD and visible description; exact worked example from 2 CSV rows. Report and dataset sources unchanged.')

def browser():
    from functools import partial
    from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
    from threading import Thread
    from playwright.sync_api import sync_playwright
    class Quiet(SimpleHTTPRequestHandler):
        def log_message(self,*args):pass
        def copyfile(self, source, outputfile):
            try:
                super().copyfile(source, outputfile)
            except (BrokenPipeError, ConnectionResetError):
                pass
    server=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(DOCS)))
    Thread(target=server.serve_forever,daemon=True).start()
    origin=f'http://127.0.0.1:{server.server_port}/'
    try:
        with sync_playwright() as pw:
            opts={'executable_path':os.environ['CHROMIUM_BIN']} if os.environ.get('CHROMIUM_BIN') else {}
            b=pw.chromium.launch(args=['--no-sandbox','--disable-gpu','--disable-dev-shm-usage'],**opts)
            for lang in ('zh','en'):
                for width,height in ((1440,900),(390,844)):
                    ctx=b.new_context(viewport={'width':width,'height':height},color_scheme='light',reduced_motion='reduce',extra_http_headers={'DNT':'1','Sec-GPC':'1'})
                    # No production metrics, social network requests or external writes.
                    ctx.route('**/*', lambda r: r.continue_() if r.request.url.startswith(origin) else r.abort())
                    pg=ctx.new_page();errors=[];pg.on('pageerror',lambda err:errors.append(str(err)))
                    prefix='en/' if lang=='en' else ''
                    cat=origin+prefix+'data/'
                    assert pg.goto(cat).status==200
                    item=pg.locator('#dataset-'+geo_content.DATASET_KEY)
                    details=item.locator('a[href$="/data/'+geo_content.DATASET_KEY+'/"]')
                    assert details.count()==1
                    details.click()
                    assert pg.url==origin+geo_content.dataset_path(lang)
                    assert pg.locator('main h1').is_visible()
                    assert pg.locator('#example').is_visible()
                    assert pg.locator('table tbody tr').count()==2
                    for mode in ('light','dark','system'):
                        pg.locator('[data-theme-option="'+mode+'"]').click()
                        assert pg.locator('[data-theme-option="'+mode+'"]').get_attribute('aria-checked')=='true'
                        assert pg.evaluate('document.documentElement.scrollWidth <= window.innerWidth+1')
                        assert pg.locator('main h1').is_visible()
                    csv_href=pg.locator('a[download="'+geo_content.DATASET_KEY+'.csv"]').get_attribute('href')
                    from urllib.parse import urljoin
                    get=ctx.request.get(urljoin(pg.url,csv_href))
                    assert get.ok and get.body()==(ROOT/'datasets'/f'{geo_content.DATASET_KEY}.csv').read_bytes()
                    alt=pg.locator('a.lang-link')
                    alt.click(); assert pg.url==origin+geo_content.dataset_path('zh' if lang=='en' else 'en')
                    for slug,(section,zh,en,refs) in geo_content.FINDINGS.items():
                        assert pg.goto(origin+prefix+'reports/'+slug+'/').status==200
                        block=pg.locator('#key-finding'); assert block.count()==1
                        for href in block.locator('a').evaluate_all('(aa)=>aa.map(a=>a.getAttribute("href"))'):
                            if href.startswith('#'):
                                assert pg.evaluate('(id)=>Boolean(document.getElementById(id))',unquote(href[1:]))
                            else:
                                assert href==geo_content.ORIGINAL_MIRRORS[slug][0]
                        assert pg.evaluate('document.documentElement.scrollWidth <= window.innerWidth+1')
                    assert not errors,errors
                    ctx.close()
            b.close()
    finally:
        server.shutdown()
    # JS-disabled access preserves the text/data pathway independent of app scripts.
    with sync_playwright() as pw:
        opts={'executable_path':os.environ['CHROMIUM_BIN']} if os.environ.get('CHROMIUM_BIN') else {}
        b=pw.chromium.launch(args=['--no-sandbox','--disable-gpu','--disable-dev-shm-usage'],**opts)
        ctx=b.new_context(java_script_enabled=False,viewport={'width':390,'height':844})
        page=ctx.new_page()
        for lang in ('zh','en'):
            page.goto((DOCS/geo_content.dataset_path(lang)/'index.html').as_uri())
            assert page.locator('#example').is_visible() and page.locator('a[download]').count()==1
        ctx.close();b.close()
    print('Browser: CN/EN x desktop/mobile, 3 themes, catalogue/detail navigation, language switching, exact CSV download, 20 guide pages, JS-disabled static access; no external network.')

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--compare-base',required=True);p.add_argument('--browser',action='store_true')
    args=p.parse_args();check(args.compare_base)
    if args.browser:browser()
