"""Integration test against the private Workerd/D1 loopback fixture only."""
from pathlib import Path
from threading import Thread
from functools import partial
from http.server import ThreadingHTTPServer
from playwright.sync_api import sync_playwright
from check_browser import ROOT,DOCS,Quiet
import os,shutil,urllib.request,json
api='http://127.0.0.1:8383/api/v1';origin='http://127.0.0.1:8382'
rows=json.loads((ROOT/'scripts/research_site/catalog.json').read_text('utf8'));slug=rows[0]['slug']
def stats():
 req=urllib.request.Request(api+'/reports',headers={'Origin':origin})
 with urllib.request.urlopen(req,timeout=5) as response:return json.load(response)['reports'][slug]
assert stats()['views']==0 and stats()['likes']==0
srv=ThreadingHTTPServer(('127.0.0.1',8382),partial(Quiet,directory=str(DOCS)));Thread(target=srv.serve_forever,daemon=True).start()
try:
 with sync_playwright() as pw:
  exe=os.getenv('CHROMIUM_BIN') or shutil.which('google-chrome') or next((str(x) for x in [Path(os.getenv('ProgramFiles',''))/'Google/Chrome/Application/chrome.exe'] if x.is_file()),None)
  b=pw.chromium.launch(headless=True,**({'executable_path':exe} if exe else {}))
  c=b.new_context(viewport={'width':1150,'height':800},reduced_motion='reduce')
  c.route('**/*',lambda r:r.continue_() if r.request.url.startswith((origin+'/',api+'/')) else r.abort('blockedbyclient'))
  c.route('**/assets/engagement-config.js*',lambda r:r.fulfill(content_type='application/javascript',body="window.WELTIN_METRICS_API="+json.dumps(api)+";window.WELTIN_METRICS_AUTH='client';"))
  p1=c.new_page();p2=c.new_page();errors=[];p1.on('pageerror',lambda e:errors.append(str(e)));p2.on('pageerror',lambda e:errors.append(str(e)))
  logs=[];c.on('request',lambda req:logs.append((req.method,req.url,req.post_data_json)) if req.url.startswith(api) else None)
  ok=lambda p,liked:p.wait_for_function("document.querySelector('[data-metric-like]').getAttribute('aria-pressed')==="+json.dumps(str(liked).lower())+"&&!document.querySelector('[data-metric-like]').disabled",timeout=10000)
  try:
   assert p1.goto(origin+'/').ok;assert p2.goto(origin+'/en/reports/'+slug+'/').ok
   p2.bring_to_front();ok(p1,False);ok(p2,False);assert p1.locator('article.card').first.locator('[data-metric-like] [data-count]').is_hidden();p2.wait_for_timeout(2400)
   assert stats()['views']==1,stats()
   assert p1.evaluate("localStorage.getItem('weltin.metrics.client.v1')") == p2.evaluate("localStorage.getItem('weltin.metrics.client.v1')")
   p1.bring_to_front();ck=p1.locator('article.card').first.locator('[data-metric-like]');rk=p2.locator('[data-metric-like]')
   ck.click();ok(p1,True);p2.bring_to_front();ok(p2,True);assert stats()['likes']==1 and stats()['views']==1
   rk.click();ok(p2,False);p1.bring_to_front();ok(p1,False);assert stats()['likes']==0 and stats()['views']==1
   # Even with rapid consecutive clicks in two tabs, both commit against
   # authoritative shared state; no duplicate count/incorrect first cancel.
   ck.click();p2.bring_to_front();rk.click()
   ok(p2,False);p1.bring_to_front();ok(p1,False);p1.wait_for_timeout(500)
   assert stats()['likes']==0 and stats()['views']==1,stats()
   ck.click();ok(p1,True);p2.bring_to_front();ok(p2,True);p2.reload();ok(p2,True);p2.wait_for_timeout(2300)
   assert stats()['likes']==1 and stats()['views']==2,stats()
   rk.click();ok(p2,False);p1.bring_to_front();ok(p1,False);assert stats()['likes']==0 and stats()['views']==2
   assert not errors,errors
   print('PASS Workerd+D1 zero-start integration: CN catalogue ↔ EN article (without reload), shared UUID, rapid same-client writes, repeat genuine reload, no tab-switch double-count, final server totals',stats(),flush=True)
  finally:c.close();b.close()
finally:srv.shutdown()
