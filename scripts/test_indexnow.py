"""Offline regression suite: no network access or live IndexNow submission."""
import importlib.util, json, os, subprocess, tempfile, unittest
from pathlib import Path
from unittest.mock import patch

spec=importlib.util.spec_from_file_location('idx',Path(__file__).with_name('indexnow.py'))
mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
U=mod.ORIGIN+'/reports/report-a/'; KU=mod.ORIGIN+'/'+'0'*32+'.txt'; KEY='0'*32
CSV=mod.ORIGIN+'/assets/data-files/datasets/finance.csv'
def html(u,w,extra='',footer=''):
    return (f'<html><head><link rel="canonical" href="{u}">{extra}</head><body><header>Nav</header>'
      f'<main><nav>Links</nav>{w}</main><footer>{footer}</footer></body></html>').encode()
class MockHTTP:
    def __init__(self,status=200): self.calls=[];self.responses={KU:(200,KEY.encode()),U:(200,b'content'),CSV:(200,b'data'),mod.ENDPOINT:(status,b'')}
    def __call__(self,url,body=None):
        self.calls.append((url,body));return self.responses[url]
class Tests(unittest.TestCase):
    def test_route_allowlist(self):
        for u in [U,mod.ORIGIN+'/en/data/key-1/',mod.ORIGIN+'/topics/topic-a/']: self.assertTrue(mod.route(u))
        for u in [U+'?a=1',U+'#anchor',U.replace('.cn','.cn.attacker'),U.replace('https:','http:'),U.replace('report-a','../report-a'),mod.ORIGIN+'/',mod.ORIGIN+'/privacy/',mod.ORIGIN+'/data/',mod.ORIGIN+'/assets/data.csv']: self.assertFalse(mod.route(u))
    def test_material(self):
        a=html(U,'<p>100 USD</p><span data-report-metrics="">3</span>',footer='old')
        b=html(U,'<p class="new">100 USD</p><span data-report-metrics="">30</span>',footer='Privacy notice')
        self.assertEqual(mod.Content(a).content(),mod.Content(b).content())
        self.assertNotEqual(mod.Content(a).content(),mod.Content(b.replace(b'100 USD',b'101 USD')).content())
    def test_zero_no_io(self):
        self.assertEqual(mod.notify({},KEY,lambda u: self.fail('no IO'))['count'],0)
    def test_status_and_payload(self):
        for status in [200,202]:
            h=MockHTTP(status);r=mod.notify({U:b'content'},KEY,h,dependencies={CSV:b'data'})
            self.assertEqual(r['http'],status)
            self.assertEqual([u for u,b in h.calls],[KU,U,CSV,mod.ENDPOINT])
            self.assertEqual(json.loads(h.calls[-1][1]),dict(host=mod.HOST,key=KEY,keyLocation=KU,urlList=[U]))
    def test_fail_closed(self):
        for url,value in [(KU,(404,b'missing')),(KU,(200,b'wrong')),(U,(200,b'stale')),(U,(301,b'redirect')),(CSV,(200,b'stale'))]:
            h=MockHTTP();h.responses[url]=value
            with self.assertRaises(ValueError): mod.notify({U:b'content'},KEY,h,dependencies={CSV:b'data'})
            self.assertNotIn(mod.ENDPOINT,[u for u,b in h.calls])
    def test_no_retry(self):
        h=MockHTTP(429)
        with self.assertRaises(ValueError): mod.notify({U:b'content'},KEY,h)
        self.assertEqual([u for u,b in h.calls].count(mod.ENDPOINT),1)
    def test_allowlisted_requests(self):
        for docs in [{'https://private.example/':b'x'},{mod.ORIGIN+'/reports/x'+str(i)+'/':b'x' for i in range(251)}]:
            with self.assertRaises(ValueError):mod.notify(docs,KEY,lambda u:self.fail('no IO'))
    def test_csv_whitespace(self):
        self.assertEqual(mod.series({CSV:b'a,b\n1,2\n'}),mod.series({CSV:b'a,b\r\n1,2\r\n'}))
        self.assertNotEqual(mod.series({CSV:b'a,b\n1,2\n'}),mod.series({CSV:b'a,b\n1,3\n'}))
    def test_canonical_valid(self):
        self.assertEqual(mod.Content(html(U,'a')).canon,[U])
        self.assertTrue(mod.Content(html(U,'a','<meta name="robots" content="noindex,follow">')).noindex)
    def test_rejected_event(self):
        for e in [{},{'action':'requested'},{'action':'completed','workflow_run':{'path':'fake'}}]:
            with self.assertRaises(ValueError):mod.previous(e)
    def test_deployment_event(self):
        w=dict(path=mod.PAGES_PATH,conclusion='success',head_branch='main',head_repository={'full_name':mod.REPO},head_sha='a'*40,name='pages build and deployment',workflow_id=mod.PAGES_WORKFLOW_ID,id=22,run_number=2,run_attempt=1)
        e={'action':'completed','repository':{'full_name':mod.REPO},'workflow_run':w}
        prior=dict(w,head_sha='b'*40,run_number=1,id=21)
        with patch.object(mod,'git',return_value=('a'*40).encode()),patch.object(mod,'fetch',return_value=(200,json.dumps({'workflow_runs':[w,prior]}).encode())):
            self.assertEqual(mod.previous(e),('b'*40,'a'*40))
        with patch.object(mod,'git',return_value=('b'*40).encode()):
            with self.assertRaises(ValueError): mod.previous(e)
        with patch.object(mod,'git',return_value=('a'*40).encode()),patch.object(mod,'fetch',return_value=(200,json.dumps({'workflow_runs':[dict(prior,run_number=3)]}).encode())):
            with self.assertRaises(ValueError): mod.previous(e)
    def test_pages_alias_and_numeric_identity(self):
        w=dict(path=mod.PAGES_PATH,name='pages build and deployment',conclusion='success',head_branch='main',
               head_repository={'full_name':mod.REPO},head_sha='a'*40,workflow_id=mod.PAGES_WORKFLOW_ID,id=22,run_number=2,run_attempt=1)
        prior=dict(w,head_sha='b'*40,run_number=1,id=21)
        for event_name in mod.PAGES_NAMES:
            e={'action':'completed','repository':{'full_name':mod.REPO},'workflow_run':dict(w,name=event_name)}
            with patch.object(mod,'git',return_value=('a'*40).encode()),patch.object(mod,'fetch',return_value=(200,json.dumps({'workflow_runs':[w,prior]}).encode())):
                self.assertEqual(mod.previous(e),('b'*40,'a'*40))
        for mutation in (dict(workflow_id=9999),dict(path='fake'),dict(name='Another Pages'),dict(head_branch='other'),dict(head_repository={'full_name':'foreign/repo'}),dict(conclusion='failure')):
            e={'action':'completed','repository':{'full_name':mod.REPO},'workflow_run':dict(w,**mutation)}
            with patch.object(mod,'git',return_value=('a'*40).encode()),patch.object(mod,'fetch',side_effect=AssertionError('invalid event must not call network')):
                with self.assertRaises(ValueError):mod.previous(e)
        e={'action':'completed','repository':{'full_name':mod.REPO},'workflow_run':w}
        for official in (dict(w,workflow_id=9999),dict(w,head_sha='c'*40),dict(w,run_attempt=2),dict(w,head_repository={'full_name':'foreign/repo'})):
            with patch.object(mod,'git',return_value=('a'*40).encode()),patch.object(mod,'fetch',return_value=(200,json.dumps({'workflow_runs':[official,prior]}).encode())):
                with self.assertRaises(ValueError):mod.previous(e)
    def test_missing_named_post_receipt_fail_closed(self):
        preflight='Verify notification cursor and live public bytes (zero POST)'
        h='a'*40
        def job(outcome,steps,started='timestamp',status='completed'):
            return dict(name='IndexNow '+h,status=status,conclusion=outcome,steps=steps,started_at=started)
        def step(name,outcome):return dict(name=name,status='completed',conclusion=outcome,started_at='timestamp')
        # No named POST, but a success or preflight success then truncated/renamed
        # history is not a verified zero-POST event.
        for j in (job('success',[]),job('success',[step(preflight,'success')]),
                  job('success',[step(preflight,'success'),step('Renamed send','success')]),
                  job('failure',[step(preflight,'success')]),job('cancelled',[step(preflight,'success')]),
                  job('failure',[])):
            with self.assertRaises(ValueError):mod.job_receipt([j])
        self.assertIsNone(mod.job_receipt([job('failure',[step(preflight,'failure')])]))
        self.assertIsNone(mod.job_receipt([job('cancelled',[],started=None)]))
        self.assertIsNone(mod.job_receipt([job(None,[],started=None,status='queued')]))
        self.assertIsNone(mod.job_receipt([job('failure',[step(preflight,'failure'),step(mod.POST_STEP,'skipped')])]))
        self.assertEqual(mod.job_receipt([job('success',[step(preflight,'success'),step(mod.POST_STEP,'success')])]),h)
    def test_receipt_ledger_topologies(self):
        h1,h2,h3='a'*40,'b'*40,'c'*40
        def run(n,attempt=1,status='completed'):
            return dict(id=n,workflow_id=55,run_number=n,run_attempt=attempt,
                        path=mod.NOTIFY_PATH,event='workflow_run',status=status)
        def job(h,post):
            steps=[dict(name='Verify notification cursor and live public bytes (zero POST)',status='completed',conclusion='success')]
            if post is not None: steps.append(dict(name=mod.POST_STEP,status='completed',conclusion=post,started_at='timestamp'))
            return dict(name='IndexNow '+h,status='completed',steps=steps)
        safe=job(h1,'skipped')
        ok=job(h1,'success')
        ambiguous=job(h1,'failure')
        def probe(runs,results,cur,attempt,head,empty=None):
            def get(path):
                if path==f'runs/{cur}':return next(r for r in runs if r['id']==cur)
                if path.startswith('workflows/55/runs?'):return {'workflow_runs':runs}
                import re
                m=re.fullmatch(r'runs/(\d+)/attempts/(\d+)/jobs\?per_page=100',path)
                if m:
                    j=results[tuple(map(int,m.groups()))]
                    return {'total_count':len(j),'jobs':j}
                m=re.fullmatch(r'runs/(\d+)/attempts/(\d+)',path)
                if m:return empty[tuple(map(int,m.groups()))]
                raise AssertionError(path)
            with patch.object(mod.subprocess,'run') as g:return mod.cursor(cur,attempt,head,get=get)
        # First event; initial preflight failed -> next deployment preserves its whole initial batch.
        self.assertIsNone(probe([run(1,status='in_progress')],{},1,1,h1))
        self.assertIsNone(probe([run(2,status='in_progress'),run(1)],{(1,1):[safe]},2,1,h2))
        # GitHub cancelled a pending notification in a burst; remaining newest run catches up.
        self.assertIsNone(probe([run(3,status='in_progress'),run(2),run(1)],{(2,1):[],(1,1):[safe]},3,1,h3,
                              empty={(2,1):{'status':'completed','conclusion':'cancelled'}}))
        self.assertEqual(probe([run(3,status='in_progress'),run(2),run(1)],{(2,1):[job(h2,'skipped')],(1,1):[ok]},3,1,h3),h1)
        # Preflight-only failure can safely rerun same workflow attempt.
        self.assertIsNone(probe([run(1,2,'in_progress')],{(1,1):[safe]},1,2,h1))
        # A received, accepted or zero-change POST step success serves as cursor; never resubmit.
        self.assertEqual(probe([run(1,2,'in_progress')],{(1,1):[ok]},1,2,h1),h1)
        # Interrupted or failed POST has ambiguous receipt, not allowed to retry.
        for prior in (ambiguous,job(h1,'cancelled'),job(h1,'timed_out')):
            with self.assertRaises(ValueError):probe([run(2,status='in_progress'),run(1)],{(1,1):[prior]},2,1,h2)
        # Missing historical run or unknown job blocks; no reset-to-bootstrap.
        with self.assertRaises(ValueError):probe([run(3,status='in_progress'),run(1)],{(1,1):[safe]},3,1,h3)
        with self.assertRaises(ValueError):probe([run(2,status='in_progress'),run(1)],{(1,1):[]},2,1,h2,empty={(1,1):{'status':'completed','conclusion':'success'}})
        with self.assertRaises(ValueError):probe([run(2),run(1,status='in_progress')],{(2,1):[ok]},1,1,h1)
    def test_release_cursor_catchup(self):
        a,b,c='a'*40,'b'*40,'c'*40
        ua=mod.ORIGIN+'/reports/asml-lithography-installed-base/'
        ub=mod.ORIGIN+'/en/reports/costco-membership-warehouse-economics/'
        uc=mod.ORIGIN+'/topics/topic-a/'
        def mockplan(base,head):
            if base==mod.BOOTSTRAP_BASE:return {ua:b'A',ub:b'B',uc:b'C',U:b'old unrelated'} if head==c else {ua:b'A'}
            if base==a:return {ub:b'B',uc:b'C'} if head==c else {ub:b'B'}
            if base==b:return {uc:b'C'} if head==c else {}
            if base==head:return {}
            raise AssertionError((base,head))
        def mockurls(rev):
            if rev==mod.BOOTSTRAP_BASE:return {U}
            return {ua,ub,uc,U}
        with patch.object(mod,'plan',side_effect=mockplan),patch.object(mod,'urls',side_effect=mockurls):
            # Initial workflow installed after first batch. Failed preflight leaves same installation base.
            self.assertEqual(set(mod.release_plan(a,c,None)),{ua,ub,uc})
            # First notification received at b; only C gets a notification. No bootstrap duplication.
            self.assertEqual(set(mod.release_plan(b,c,b)),{uc})
            self.assertEqual(mod.release_plan(c,c,c),{})
            # A subsequent failure between accepted a and newest c includes both B and C.
            self.assertEqual(set(mod.release_plan(a,c,a)),{ub,uc})
    def test_real_git_two_batch_bootstrap_and_cursor(self):
        old_cwd=os.getcwd()
        with tempfile.TemporaryDirectory() as d:
            try:
                os.chdir(d)
                def git(*args):return subprocess.check_output(['git',*args],stderr=subprocess.DEVNULL).decode().strip()
                def write(p,v):p=Path(p);p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(v)
                def commit():git('add','.');git('-c','user.name=fixture','-c','user.email=fixture@localhost','commit','-qm','fixture');return git('rev-parse','HEAD')
                git('init','-q')
                all_urls=set()
                def report(pair):
                    for lang in ('','en/'):
                        u=mod.ORIGIN+'/'+lang+'reports/'+pair+'/'
                        write('docs/'+lang+'reports/'+pair+'/index.html',html(u,'Content '+pair));all_urls.add(u)
                def sitemap():
                    write('docs/sitemap.xml',('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>'+u+'</loc></url>' for u in sorted(all_urls))+'</urlset>').encode())
                report('old-archive');sitemap();baseline=commit()
                slugs=sorted(mod.BOOTSTRAP_SLUGS)
                for slug in slugs[:8]:report(slug)
                sitemap();first=commit()
                write(mod.NOTIFY_PATH,b'Workflow')
                install=commit()
                for slug in slugs[8:]:report(slug)
                sitemap();second=commit()
                topic=mod.ORIGIN+'/en/topics/new-topic/'
                write('docs/en/topics/new-topic/index.html',html(topic,'New proper topic'))
                all_urls.add(topic);sitemap();third=commit()
                with patch.object(mod,'BOOTSTRAP_BASE',baseline):
                    parent=mod.first_base(third);self.assertEqual(parent,first)
                    # First live snapshot may arrive one batch early or after a preflight miss.
                    self.assertEqual(len(mod.release_plan(parent,install,None)),16)
                    self.assertEqual(len(mod.release_plan(parent,second,None)),32)
                    self.assertEqual(len(mod.release_plan(parent,third,None)),33)
                    self.assertEqual(len(mod.release_plan(install,second,install)),16)
                    self.assertEqual(set(mod.release_plan(second,third,second)),{topic})
                    self.assertEqual(mod.release_plan(third,third,third),{})
            finally:os.chdir(old_cwd)
    def test_git_fixture(self):
        old_cwd=os.getcwd()
        with tempfile.TemporaryDirectory() as d:
            try:
                os.chdir(d)
                def git(*args):return subprocess.check_output(['git',*args],stderr=subprocess.DEVNULL).decode().strip()
                def write(p,v):p=Path(p);p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(v)
                def commit():git('add','.');git('-c','user.name=fixture','-c','user.email=fixture@localhost','commit','-qm','fixture');return git('rev-parse','HEAD')
                git('init','-q')
                report=U;ds=mod.ORIGIN+'/data/finance/';topic=mod.ORIGIN+'/en/topics/first/'
                def sm(urls):return ('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>'+u+'</loc></url>' for u in urls)+'</urlset>').encode()
                write('docs/sitemap.xml',sm([report,ds]));write('docs/reports/report-a/index.html',html(report,'<p>A</p>'));write('docs/data/finance/index.html',html(ds,'<a href="'+CSV+'">Data</a>'));write('docs/assets/data-files/datasets/finance.csv',b'count\n1\n');a=commit()
                write('docs/assets/data-files/datasets/finance.csv',b'count\n2\n');write('docs/reports/report-a/index.html',html(report,'<p>A</p>',footer='New notice'));write('docs/en/topics/first/index.html',html(topic,'<p>Topic</p>'));write('docs/sitemap.xml',sm([report,ds,topic]));b=commit()
                self.assertEqual(set(mod.plan(a,b)),{ds,topic})
                write('docs/reports/report-a/index.html',html(report,'<p>New fact 2026</p>'));c=commit();self.assertEqual(set(mod.plan(b,c)),{report})
                write('docs/reports/report-a/index.html',html(report,'Wrong','<meta name="robots" content="noindex">'));z=commit()
                with self.assertRaises(ValueError):mod.plan(c,z)
            finally:os.chdir(old_cwd)
if __name__=='__main__':unittest.main(verbosity=2)
