from pathlib import Path
from http.server import ThreadingHTTPServer
from functools import partial
import sys,threading,json
sys.path.insert(0,str(Path.cwd()/'web-motion'))
from check_browser import Quiet,DOCS
from playwright.sync_api import sync_playwright
srv=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(DOCS)));threading.Thread(target=srv.serve_forever,daemon=True).start()
site=f'http://127.0.0.1:{srv.server_port}/';catalog=json.loads(Path('scripts/research_site/catalog.json').read_text('utf-8'));n=len(catalog)
with sync_playwright() as pw:
 browser=pw.chromium.launch(headless=True,executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe')
 for lang,width,theme in [('',1440,'light'),('en/',390,'dark'),('en/',320,'light')]:
  ctx=browser.new_context(viewport={'width':width,'height':900},color_scheme=theme,reduced_motion='reduce');p=ctx.new_page();errs=[];p.on('pageerror',lambda ex:errs.append(str(ex)));p.goto(site+lang)
  assert p.locator('article.card:visible').count()==15;assert p.locator('[data-accordion-mounted=true]').count()==1
  total=(n+14)//15
  p.locator(f'[data-report-pagination] button[data-page="{total}"]').first.click()
  assert p.locator('article.card:visible').count()==n-15*(total-1)
  assert f'page={total}' in p.url
  target=p.locator('.card:visible .card-title a').last;url=target.get_attribute('href');target.click();assert p.url.endswith(url.split('reports/')[-1])
  p.go_back();assert p.locator('article.card:visible').count()==n-15*(total-1)
  # Language link preserves the page parameter.
  p.locator('a.lang-link').click();assert f'page={total}' in p.url and p.locator('article.card:visible').count()==n-15*(total-1)
  if n==33:
   p.locator('button[data-filter=company]').click();assert p.locator('article.card:visible').count()==13 and 'page=' not in p.url
  p.locator('button[data-filter=all]').click();p.locator('#q').fill(catalog[-1]['short'][1]);p.wait_for_function("document.querySelector('.controls').getAttribute('aria-busy')==='false'");assert any(catalog[-1]['slug'] in a for a in p.locator('article.card:visible .card-title a').evaluate_all('els=>els.map(e=>e.href)'))
  # Lookup a non-title phrase drawn from the body index; it must select a matching result.
  corpus=json.loads(Path('docs/assets/search-index.json').read_text('utf-8')); slug=catalog[-1]['slug']
  import re
  term=next((v for v in re.findall('[a-zA-Z]{9,}',corpus[slug]) if sum(v.lower() in s.lower() for s in corpus.values())==1),None)
  if term:
   p.locator('#q').fill(term);p.wait_for_function("document.querySelector('.controls').getAttribute('aria-busy')==='false'");assert any(slug in a for a in p.locator('article.card:visible .card-title a').evaluate_all('els=>els.map(e=>e.href)'))
  p.locator('#q').fill('thisdoesnotmatch098765');assert p.locator('article.card:visible').count()==0 and p.locator('.empty').is_visible()
  p.locator('#reset').click();assert p.locator('article.card:visible').count()==15
  assert p.evaluate('document.documentElement.scrollWidth<=innerWidth+1') and not errs,errs
  print('pagination, full text, cross language/back, narrow layout pass',lang,width,theme,flush=True);ctx.close()
 ctx=browser.new_context(java_script_enabled=False);p=ctx.new_page();p.goto(site);assert p.locator('article.card:visible').count()==15;p.locator('.report-directory summary').click();assert p.locator('.report-directory a:visible').count()==n;ctx.close();browser.close()
srv.shutdown()

