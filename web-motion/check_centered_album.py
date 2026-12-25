"""Ensure the active cover travels into the middle instead of just expanding in place."""
import os, sys, threading
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from playwright.sync_api import sync_playwright

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*args): pass
    def handle(self):
        try: super().handle()
        except (ConnectionResetError,ConnectionAbortedError,BrokenPipeError): pass

def metrics(page):
    return page.locator('.accordion-gallery--wheel').evaluate("""g=>{
      const mid=x=>{const b=x.getBoundingClientRect();return b.x+b.width/2};
      const card=g.querySelector('[aria-current=true]'), cards=[...g.querySelectorAll('[data-report-index]')];
      return {offset:Math.abs(mid(card)-mid(g)), index:Number(card.dataset.reportIndex),
              sides:[cards.filter(x=>mid(x)<mid(card)-1).length,cards.filter(x=>mid(x)>mid(card)+1).length],
              url:card.href};}""")

def centered(page,i):
    m=metrics(page);assert m['offset']<1.1 and m['index']==i and m['sides'][0]==m['sides'][1] and m['sides'][0]>0,m
    return round(m['offset'],3)

def run():
    docs=Path(__file__).resolve().parents[1]/'docs'
    srv=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(docs))); srv.daemon_threads=True
    threading.Thread(target=srv.serve_forever,daemon=True).start()
    base=(sys.argv[1] if len(sys.argv)>1 else 'http://127.0.0.1:%d/'%srv.server_port).rstrip('/')+'/'
    exe=os.environ.get('CHROMIUM_BIN') or os.path.join(os.getenv('ProgramFiles',''),'Google/Chrome/Application/chrome.exe')
    with sync_playwright() as pw:
        browser=pw.chromium.launch(headless=True,**({'executable_path':exe} if os.path.isfile(exe) else {}),args=['--disable-webgl'])
        for width,lang,theme,rm in [(1380,'','light',False),(390,'en/','dark',True)]:
            ctx=browser.new_context(viewport={'width':width,'height':900},color_scheme=theme,reduced_motion='reduce' if rm else 'no-preference')
            page=ctx.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
            assert page.goto(base+lang,wait_until='domcontentloaded').ok
            page.locator('[data-accordion-mounted=true]').wait_for();g=page.locator('.accordion-gallery--wheel')
            if not rm: page.locator('.wr-accordion [data-album-play]').click()
            page.wait_for_timeout(80)
            after=900 if not rm else 50
            n=page.locator('.wr-album-progress span').count(); assert n>=5
            i=metrics(page)['index'];errs=[centered(page,i)]
            for d in (1,-1,-1,-1,-1,1):
                j=(i+d)%n
                # Preserve the actual element through both directions and the seam.
                item=g.locator('[data-report-index="%s"]'%j).element_handle()
                original=item.bounding_box()
                page.locator('.wr-accordion [data-album-'+('next' if d>0 else 'prev')+']').click()
                if not rm:
                    page.wait_for_timeout(180);interim=item.bounding_box()
                    assert abs(interim['x']+interim['width']/2-original['x']-original['width']/2)>2,(original,interim)
                page.wait_for_timeout(after)
                assert item.evaluate("e=>e.isConnected && e.getAttribute('aria-current')==='true'")
                errs.append(centered(page,j));i=j
            if not rm and g.locator('[data-report-index]').count()>=5:
                for d in (2,-2):
                    far=g.locator('[data-report-index="%s"]'%((i+d)%n))
                    opposite=g.locator('[data-report-index="%s"]'%((i-d)%n)).element_handle()
                    far.evaluate('e=>e.click()')
                    page.wait_for_timeout(120);assert opposite.evaluate('e=>e.isConnected')
                    page.wait_for_timeout(after);i=(i+d)%n;errs.append(centered(page,i))
            # Keyboard, a deliberate side click, horizontal wheel; no vertical trap.
            g.locator('[aria-current=true]').focus();page.keyboard.press('ArrowRight');page.wait_for_timeout(after);i=(i+1)%n
            errs.append(centered(page,i))
            j=(i-1)%n;preview=g.locator('[data-report-index="%s"]'%j)
            preview.evaluate('e=>e.click()');page.wait_for_timeout(after);errs.append(centered(page,j));i=j
            wheel="""(g,a)=>!g.dispatchEvent(new WheelEvent('wheel',{bubbles:true,cancelable:true,deltaX:a[0],deltaY:a[1]}))"""
            assert not g.evaluate(wheel,[0,120]);assert g.evaluate(wheel,[90,1])
            page.wait_for_timeout(after);i=(i+1)%n;errs.append(centered(page,i))
            assert page.locator('article.card:visible').count()==15
            dest=metrics(page)['url'];g.locator('[aria-current=true]').click();page.wait_for_url(dest)
            assert not errors,errors
            print(f'{lang or "zh"} {width}px {theme}: {n} reports, max center error {max(errs)}px; cyclic motion, link and input checks OK',flush=True)
            ctx.close()
        browser.close()
    srv.shutdown()
if __name__=='__main__': run()
