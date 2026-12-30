#!/usr/bin/env python3
"""Offline validation for every Page, asset, chapter, chart, citation and repository download."""
import argparse, collections, hashlib, json, re, struct
import geo_content
import topic_content
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse, urljoin, unquote
from site_url import site_url, DEFAULT_SITE_URL, LEGACY_SITE_URL
from xml.etree.ElementTree import parse
ROOT=Path(__file__).resolve().parents[2]; OUT=ROOT/'docs'
SITE=site_url()
SITE_HOST=urlparse(SITE).hostname
SITE_PREFIX=urlparse(SITE).path
GH='https://github.com/weltin12138-create/industry-research-portfolio/'
RAW='https://raw.githubusercontent.com/weltin12138-create/industry-research-portfolio/main/'
class Read(HTMLParser):
    def __init__(self):
        super().__init__();self.ids=[];self.links=[];self.images=[];self.count=collections.Counter();self.tags=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs);self.count[tag]+=1;self.tags.append((tag,a))
        if 'id' in a:self.ids.append(a['id'])
        if tag=='a' and 'href' in a:self.links.append(a['href'])
        if tag=='img':self.images.append(a.get('src',''));assert 'alt' in a
def verify(skip_companions=False):
    pages={}; catalog=json.loads((ROOT/'scripts/research_site/catalog.json').read_text())
    for f in OUT.rglob('*.html'):
        raw_html=f.read_text(encoding='utf8'); h=Read();h.feed(raw_html);pages[f]=h
        assert 'Weltin Research' in raw_html and 'Guanqi Research' not in raw_html,('Brand',f)
        assert not any(a.get('class')=='eyebrow' for t,a in h.tags),('Decorative heading marker',f)
        assert any(t=='meta' and a.get('property')=='og:site_name' and a.get('content')=='Weltin Research' for t,a in h.tags),('OG brand',f)
        assert any(x.endswith('photo-credits/') for x in h.links),('Photo rights link',f)
        assert sum(1 for t,a in h.tags if 'data-theme-control' in a)==1, ('Theme control',f)
        assert sum(1 for t,a in h.tags if 'data-theme-option' in a)==3, ('Theme options',f)
        assert any(t=='script' and urlparse(a.get('src','')).path.endswith('/theme.js') for t,a in h.tags),('Theme bootstrap',f)
        for t,a in h.tags:
            if t!='a' or 'href' not in a: continue
            href=a['href']; host=(urlparse(href).hostname or '').lower()
            is_gh=host=='github.com' or host.endswith('.github.com') or host=='raw.githubusercontent.com'
            if is_gh:
                rels=set((a.get('rel') or '').split())
                assert a.get('target')=='_blank' and {'noopener','noreferrer'}<=rels,('GitHub link missing _blank/noopener/noreferrer',f,href,a)
            elif not host or host in {SITE_HOST, urlparse(LEGACY_SITE_URL).hostname}:
                assert a.get('target')!='_blank',('Same-origin link should not open blank tab',f,href,a)
        assert h.count['h1']==1 and h.count['main']==1,(f,h.count)
        assert len(set(h.ids))==len(h.ids),(f,[k for k,n in collections.Counter(h.ids).items() if n>1])
        assert any(t=='meta' and a.get('property')=='og:image' and a['content'].endswith('.png') for t,a in h.tags),f
        assert len([a for t,a in h.tags if t=='link' and a.get('rel')=='alternate'])==3,f
        assert all(not a.get('src','').startswith(('http:','https:','//')) for t,a in h.tags if t in ['script','img']),f
        if 'reports' in f.parts:
            slug=f.parent.name; lang='en' if f.relative_to(OUT).parts[0]=='en' else 'zh'
            md_path=ROOT/'reports'/slug/('README.en.md' if lang=='en' else 'README.md')
            md=md_path.read_text(encoding='utf8')
            assert any(t=='meta' and a.get('name')=='research-source-sha256' and a.get('content')==hashlib.sha256(md_path.read_bytes().replace(b'\r\n',b'\n')).hexdigest() for t,a in h.tags),('Markdown edition mismatch',slug,lang)
            if any(r.get('literal_dollars') and r['slug']==slug for r in catalog):
                # Monetary analysis treats dollar signs as currency, never as math delimiters.
                assert not any('math' in a.get('class','').split() for _,a in h.tags),(slug,lang,'currency parsed as math')
                from html import unescape
                doc_text=unescape(' '.join(re.sub('<[^>]+>',' ',f.read_text(encoding='utf8')).split()))
                money=r'(?:US|NT|S)?\$\s*\d[\d,.]*'
                # Markdown chart alternative text is represented by the img alt attribute, not
                # by visible paragraph text. Verify those currency labels independently.
                image_md=r'!\[([^\]]*)\]\([^)]*\)'
                alts=' '.join(a.get('alt','') for t,a in h.tags if t=='img')
                for label in re.findall(image_md,md):
                    for value in re.findall(money,label):
                        assert ''.join(value.split()) in ''.join(alts.split()),(slug,lang,'currency in chart alt missing',value)
                for value in set(re.findall(money,re.sub(image_md,'',md))):
                    assert ''.join(value.split()) in ''.join(doc_text.split()),(slug,lang,'currency literal missing',value)
            assert len(re.findall(r'^## ',md,re.M))==h.count['h2']-4,(slug,lang,'chapter count')
            table_count=len(re.findall(r'^\s*\|\s*:?-{3,}',md,re.M))
            assert table_count==h.count['table'],(slug,lang,'table count',table_count,h.count['table'])
            refs=set(re.findall(r'<a name="(user-content-ref-\d+)"></a>',md))
            if not refs:
                bibliography=re.search(r'^## (?:资料来源|Sources|References)\s*$',md,re.M)
                plain=re.findall(r'^\[(\d+)\]\s',md[bibliography.end():] if bibliography else md,re.M)
                assert plain and len(plain)==len(set(plain)),(slug,lang,'plain bibliography')
                refs={'user-content-ref-'+v for v in plain}
                split=re.split(r'^## (?:资料来源|Sources|References)\s*$',md,maxsplit=1,flags=re.M)
                assert len(split)==2,(slug,lang,'bibliography split')
                cited=re.findall(r'\[(\d+)\]',split[0])
                article = Read()
                article.feed(re.search(r'<article class="prose"[^>]*>(.*?)</article>',f.read_text('utf8'),re.S)[1])
                actual=[x.removeprefix('#user-content-ref-') for x in article.links if x.startswith('#user-content-ref-')]
                assert collections.Counter(actual)==collections.Counter(cited),(slug,lang,'plain citation coverage')
            assert refs and refs=={x for x in h.ids if x.startswith('user-content-ref-')},(slug,lang,'refs')
            assert len(re.findall(r'!\[.+?\]\(assets/.+?\.(?:svg|png)\)',md))==sum('/cover.svg' not in x and not x.endswith('/mark.svg') and not x.endswith('/cover-photo.jpg') for x in h.images),(slug,lang,'charts')
    assert len(pages)==2*(5+len(catalog)+len(topic_content.TOPICS)),len(pages)
    assert {OUT/geo_content.dataset_path(lang)/"index.html" for lang in ("en","zh")} <= set(pages)
    assert {OUT/topic_content.route(lang,key)/"index.html" for lang in ("zh","en") for key in topic_content.TOPICS} <= set(pages)
    # Verify SEO origin and precise route, not just metadata counts.
    for f,h in pages.items():
        rel=f.relative_to(OUT).parent.as_posix()
        route='' if rel=='.' else rel+'/'
        expected_url=SITE+route
        expected_img=SITE+'assets/social/'+(f.parent.name if 'reports' in f.relative_to(OUT).parts else 'library')+'.png'
        zh_route=route.removeprefix('en/')
        alts={'zh-CN':SITE+zh_route,'en':SITE+'en/'+zh_route,'x-default':SITE+zh_route}
        assert [a['href'] for tag,a in h.tags if tag=='link' and a.get('rel')=='canonical']==[expected_url],('Canonical URL',f)
        assert {a['hreflang']:a['href'] for tag,a in h.tags if tag=='link' and a.get('rel')=='alternate'}==alts,('Alternate URLs',f)
        for prop,val in [('og:url',expected_url),('og:image',expected_img)]:
            assert [a['content'] for tag,a in h.tags if tag=='meta' and a.get('property')==prop]==[val],(prop,f)
        assert [a['content'] for tag,a in h.tags if tag=='meta' and a.get('name')=='twitter:image']==[expected_img],('Twitter preview',f)
        match=re.search(r'<script type="application/ld\+json">(.*?)</script>',f.read_text(encoding='utf8'),re.S)
        assert match,('Structured data',f)
        schema=json.loads(match.group(1))
        assert (schema['url'],schema['image'],schema['isPartOf']['url'])==(expected_url,expected_img,SITE),('Structured data URLs',f)
    # Both languages contain all three data panels and the same public source data.
    import csv
    def rows(path):
        return list(csv.DictReader((ROOT/path).open(encoding='utf-8-sig')))
    ifr=rows('reports/industrial-humanoid-robots/data/chart_ifr_installations.csv')
    w,c=[int(row['original_units']) for row in ifr[:2]]
    benchmark=rows('reports/semiconductor-substitution/data/technical_decode.csv')
    cost=rows('reports/humanoid-components-cost/data/make-buy-scenario.csv')
    values=[f'{w:,}',f'{c:,}',f'{w-c:,}',f'{100*c/w:.1f}%']+[f'≈{int(rr[key]):,}' for rr in benchmark for key in ('ascend950dt_output_toks_sec_device','sm100_output_toks_sec_device')]+[f'{float(rr[key]):,.2f}' for rr in cost if rr['scenario'] in ('low-demand','base','high-feasible') for key in ('make_cost_per_planned_good_cny','buy_cost_per_good_cny')]
    for f in (OUT/'index.html',OUT/'en/index.html'):
        h=pages[f];raw=f.read_text(encoding='utf8')
        panel_keys={'market','compute','cost'}
        company_rows=[r for r in catalog if r['industry']=='company']
        if company_rows:panel_keys.update({'company-mainland','company-singapore','company-regional'})
        assert {a['data-insight-panel'] for t,a in h.tags if 'data-insight-panel' in a}==panel_keys,f
        if company_rows:
            for slug,key in [('hworld','adr'),('luckin-singapore','stores'),('shopee','gmv')]:
                facts=[r for r in rows(f'reports/{slug}/data/data.csv') if r['key']==key]
                assert facts and all(v['value'] in raw for v in facts),(f,slug,'company data values')
                assert any(x.endswith(f'/reports/{slug}/data/data.csv') for x in h.links),(f,slug,'company data source link')

        assert all(val in raw for val in values),('Data value drift',f,[val for val in values if val not in raw])
        assert sum(1 for t,a in h.tags if t=='details' and 'data-nav' in a)==3,('Navigation groups',f)
        labels={'semi':('半导体','Semiconductors'),'embodied':('具身智能','Embodied AI'),'consumer':('消费电子','Consumer electronics'),'company':('公司研究','Company Research'), 'medtech':('医疗科技','Medical technology'), 'energy':('能源基础设施','Energy infrastructure'), 'infra':('公共基础设施','Public infrastructure')}
        langidx=int(f.parent.name=='en')
        assert {unquote(v) for v in re.findall(r'<span class="card-sector">([^<]+)</span>',raw)}=={labels[r['industry']][langidx] for r in catalog},('Category-only labels',f)
        assert len([a for t,a in h.tags if a.get('class')=='card-peek'])==len(catalog)
        assert len([a for t,a in h.tags if a.get('class')=='card-brief'])==len(catalog)
        assert not any(a.get('class')=='hero-provenance' for t,a in h.tags),('Unwanted hero caption',f)
        credits=f.parent/'photo-credits/index.html'; rights=pages[credits]
        assert any(x.endswith('/photo-credits/') for x in h.links) and any(a.get('class')=='rights-head' for t,a in rights.tags) and not any(a.get('class')=='background-credit' for t,a in rights.tags),('Image credits intro and link',f)
        credit_text=credits.read_text(encoding='utf8')
        assert 'AI' in credit_text and ('豆包' in credit_text or 'Doubao' in credit_text),('AI-assisted decorative imagery provenance in credits',credits)
        assert any('data-hero-backdrop' in a for t,a in h.tags),('Missing hero backdrop layer',f)
        assert all(any(x.endswith(rel) for x in h.links) for rel in ['chart_ifr_installations.csv','technical_decode.csv','make-buy-scenario.csv']),('Data source links',f)
    url_count=collections.Counter()
    for f,h in pages.items():
        route=f.relative_to(OUT).parent.as_posix()
        base=SITE+('' if route=='.' else route+'/')
        for raw in h.links+h.images+[urlparse(a['href']).path for t,a in h.tags if t=='link' and a.get('rel') in ('stylesheet','icon')]+[urlparse(a['src']).path for t,a in h.tags if t=='script' and 'src' in a]:
            full=urljoin(base,raw); p=urlparse(full)
            if full.startswith(SITE):
                assert p.path.startswith(SITE_PREFIX),(f,raw,'outside configured site prefix')
                rel=unquote(p.path[len(SITE_PREFIX):]);target=OUT/rel
                if p.path.endswith('/'):target/='index.html'
                assert target.is_file(),(f,raw,'local path')
                if p.fragment and target.suffix=='.html':
                    assert unquote(p.fragment) in pages[target].ids,(f,raw,'fragment')
                url_count['internal']+=1
            elif full.startswith(RAW) or full.startswith(GH+'blob/main/') or full.startswith(GH+'tree/main/'):
                rel=unquote(p.path.split('/main/',1)[1]);target=ROOT/rel
                if skip_companions and rel in ('datasets/README.md','models/README.md','templates/research-toolkit.md'):continue
                assert target.exists(),(f,raw,'missing repository file')
                url_count['repository']+=1
    for name in ['library']+[r['slug'] for r in catalog]:
        f=OUT/'assets/social'/(name+'.png');b=f.read_bytes();assert b[:8]==b'\x89PNG\r\n\x1a\n' and struct.unpack('>II',b[16:24])==(1200,630)
    approved={f for f in pages}|{OUT/r for r in ['robots.txt','sitemap.xml','.nojekyll','assets/site.css','assets/engagement.css','assets/engagement-config.js','assets/engagement.js','assets/theme.css','assets/theme.js','assets/home-drawer.css','assets/home-drawer.js','assets/hero-background.webp','assets/hero-background-dark.webp','assets/filter.js','assets/album.js','assets/nav.js','assets/data.js','assets/mark.svg','assets/social/library.png']}
    import sys
    sys.path.insert(0,str(ROOT/'scripts'))
    from build_research_site import FEATURED_ALBUM_SLUGS
    featured_set=set(FEATURED_ALBUM_SLUGS)
    assert len(featured_set)==len(FEATURED_ALBUM_SLUGS)==10,('Featured album slugs count',FEATURED_ALBUM_SLUGS)
    album_orders={}
    for f in (OUT/'index.html',OUT/'en/index.html'):
        h=pages[f]
        raw_home=f.read_text(encoding='utf8')
        slides=[a for t,a in h.tags if 'data-album-slide' in a]
        assert len(slides)==len(FEATURED_ALBUM_SLUGS),('Album originals',f,len(slides))
        order=[a.get('data-album-slug') for a in slides]
        assert order==list(FEATURED_ALBUM_SLUGS),('Album order mismatch',f,order)
        album_orders[f]=order
        spot_pos=raw_home.find('data-album-spotlight')
        intro_pos=raw_home.find('class="hero-intro"')
        lib_pos=raw_home.find('id="library"')
        assert 0<spot_pos<intro_pos<lib_pos,('Intro block must follow album spotlight and precede library',f,spot_pos,intro_pos,lib_pos)
    assert len(set(tuple(v) for v in album_orders.values()))==1,('Bilingual album order drift',album_orders)
    for r in catalog:
        slug=r['slug'];report=ROOT/'reports'/slug
        image=OUT/'assets'/slug/'cover-photo.jpg'
        cred=json.loads((report/'assets/cover-photo-license.json').read_text(encoding='utf-8-sig'))
        assert hashlib.sha256(image.read_bytes()).hexdigest()==cred['cropped_sha256'],('Photo hash',slug)
        assert (report/'PHOTO-CREDIT.md').is_file(),slug
        expected_imgs=2 if slug in featured_set else 1
        for f in (OUT/'index.html',OUT/'en/index.html'):
            h=pages[f]
            assert any(x.endswith('/'+slug+'/') for x in h.links),('Missing album or report link',f,slug)
            assert sum(1 for x in h.images if '/'+slug+'/cover-photo.jpg' in x)==expected_imgs,('Unexpected album/grid photo count',f,slug,expected_imgs)
            assert not any(a.get('class') in ('photo-credit','stats','footer-meta') for t,a in h.tags),('Unexpected homepage disclosure block',f)
        for f in (OUT/'photo-credits/index.html',OUT/'en/photo-credits/index.html'):
            h=pages[f]
            raw=f.read_text(encoding='utf8')
            assert slug in h.ids and cred['source_url'] in h.links and cred['license_url'] in h.links,('Complete photo credit page',slug,f)
            from html import escape
            assert escape(cred['creator']) in raw and escape(cred['title']) in raw,('Credit author/work',slug,f)
        for f,h in pages.items():
            if f.parent.name!=slug:continue
            assert 'photo-credit' in h.ids and 'cover-caption' in h.ids
            assert cred['source_url'] in h.links and cred['license_url'] in h.links and any(x.endswith('/cover-photo.jpg') for x in h.images),('Photo attribution',f)
        approved.update([image,OUT/'assets/social'/(slug+'.png')])
        if (report/'assets/cover.svg').is_file():
            legacy=OUT/'assets'/slug/'cover.svg'
            assert legacy.read_bytes().replace(b'\r\n',b'\n')==(report/'assets/cover.svg').read_bytes().replace(b'\r\n',b'\n'),('Legacy cover asset changed',slug)
            approved.add(legacy)
        for name in ['README.md','README.en.md']:
            md=(ROOT/'reports'/slug/name).read_text(encoding='utf8')
            for m in re.findall(r'!\[.+?\]\((assets/[^)]+?)\)',md):
                chart=OUT/'assets'/slug/Path(m).name
                assert chart.read_bytes().replace(b'\r\n',b'\n')==(report/m).read_bytes().replace(b'\r\n',b'\n'),('Chart edition mismatch',slug,m)
                if chart.name.startswith('chart-') and chart.suffix=='.svg':
                    # External SVG documents require the SVG namespace; inline HTML alone does not.
                    assert parse(chart).getroot().tag=='{http://www.w3.org/2000/svg}svg',('Chart SVG namespace',slug,m)
                approved.add(chart)
    # Only the homepages load the locally bundled progressive motion layer.
    for asset in ('research-motion.js','research-motion.css','research-motion.NOTICES.txt'):
        path=OUT/'assets'/asset
        assert path.is_file() and path.stat().st_size>512,('Missing motion bundle or third-party notices',asset)
        approved.add(path)
    for language in ('','en'):
        doc=OUT/language/'index.html'
        assert sum(t=='script' and a.get('type')=='module' and urlparse(a.get('src','')).path.endswith('assets/research-motion.js') for t,a in pages[doc].tags)==1
        assert sum(t=='link' and urlparse(a.get('href','')).path.endswith('assets/research-motion.css') for t,a in pages[doc].tags)==1
        assert not any(t=='script' and urlparse(a.get('src','')).path.endswith('/album.js') for t,a in pages[doc].tags)
        for report in catalog:
            article=OUT/language/'reports'/report['slug']/'index.html'
            assert any(t=='time' and a.get('datetime')==report['date'][:7] for t,a in pages[article].tags),('Month-only report cutoff',article)
    index=OUT/'assets/search-index.json'
    corpus=json.loads(index.read_text('utf-8'))
    assert set(corpus)=={r['slug'] for r in catalog}
    assert all(isinstance(v,str) and len(v)>500 for v in corpus.values())
    approved.add(index)
    for language in ('','en'):
        doc=OUT/language/'index.html'
        assert sum(t=='nav' and 'data-report-pagination' in a for t,a in pages[doc].tags)==1
        assert any(t=='noscript' for t,a in pages[doc].tags)
    approved.update(OUT/'assets'/name for name in ['portfolio.css','dataset-directory.js','citation.js'])
    import sys
    sys.path.insert(0,str(ROOT/'scripts/research_site'))
    from discovery import CSV_LICENSE_PATH
    approved.add(OUT/CSV_LICENSE_PATH)
    from portfolio_editorial import STD,download_bytes
    expected={ROOT/'datasets'/(name+'.csv') for name in STD}
    for r in catalog:
        rp=ROOT/'reports'/r['slug']
        expected.update((rp/'data').glob('*.csv'))
        if (rp/'source_log.csv').is_file(): expected.add(rp/'source_log.csv')
    for original in expected:
        published=OUT/'assets/data-files'/original.relative_to(ROOT)
        assert published.read_bytes()==download_bytes(ROOT,original),('CSV copy differs from approved source',published)
        approved.add(published)
    for la in ['','en/']:
        d=OUT/la/'data/index.html'; h=pages[d]
        assert sum('data-asset' in a for _,a in h.tags)==len(expected)+len(catalog)+len(json.loads((ROOT/'scripts/research_site/shared_workbooks.json').read_text(encoding='utf8'))),(d,'data rows')
        assert {x for x in ['ds-topic','ds-kind','ds-industry','ds-q'] if x in h.ids}=={'ds-topic','ds-kind','ds-industry','ds-q'}
        privacy=pages[OUT/la/'privacy/index.html']
        assert not any('data-report-metrics' in a for _,a in privacy.tags)
        assert not any('engagement.js' in a.get('src','') for _,a in privacy.tags)
        home=pages[OUT/la/'index.html']
        assert not any(a.get('class')=='about-statistics' for _,a in home.tags)
        assert any(link.endswith('privacy/') for link in home.links)
        assert {'featured','about','library'}.issubset(home.ids)
        assert sum(t=='p' and a.get('class')=='card-visible-brief' for t,a in home.tags)==len(catalog)
        assert {a['data-report-metrics'] for _,a in home.tags if 'data-report-metrics' in a} == {r['slug'] for r in catalog}
        assert sum('data-metric-like' in a and 'disabled' in a for _,a in home.tags)==len(catalog)
        assert all('data-metric-downloads' not in a for _,a in home.tags)
        for r in catalog:
            guide=pages[OUT/la/'reports'/r['slug']/'index.html']
            assert [a['data-report-metrics'] for _,a in guide.tags if 'data-report-metrics' in a] == [r['slug']]
            assert 'guide-head' in guide.ids
            assert sum(t=='a' and a.get('aria-label','').startswith(('Read evidence:','查看依据：')) for t,a in guide.tags)==3
    cname=OUT/'CNAME'
    if cname.exists():
        assert cname.read_text(encoding='utf-8').strip()==urlparse(DEFAULT_SITE_URL).hostname,('Unexpected GitHub Pages domain',cname)
        approved.add(cname)
    # Sole independently approved public IndexNow ownership key for this site.
    # Do not allow arbitrary TXT files in the publication tree.
    indexnow_marker=OUT/'ae0f7fd105ee433c054f3d16bfedbf03.txt'
    assert indexnow_marker.read_text(encoding='ascii')=='ae0f7fd105ee433c054f3d16bfedbf03\n',('IndexNow proof mismatch',indexnow_marker)
    approved.add(indexnow_marker)
    unexpected={f for f in OUT.rglob('*') if f.is_file()}-approved
    assert not unexpected,('Unapproved file in publishing directory',unexpected)
    sitemap=parse(OUT/'sitemap.xml').getroot()
    actual_urls=[n.text for n in sitemap.iter('{http://www.sitemaps.org/schemas/sitemap/0.9}loc')]
    expected_urls={SITE+('' if f.relative_to(OUT).parent.as_posix()=='.' else f.relative_to(OUT).parent.as_posix()+'/') for f in pages}
    assert len(actual_urls)==len(pages) and set(actual_urls)==expected_urls,('Sitemap origin/routes',actual_urls)
    assert ('Sitemap: '+SITE+'sitemap.xml') in (OUT/'robots.txt').read_text(encoding='utf-8').splitlines(),('robots sitemap URL',SITE)
    print(f'{len(pages)} pages validated: {url_count["internal"]} local links/assets/fragments; {url_count["repository"]} GitHub file links. {len(catalog)+1} 1200×630 PNG previews; licensed cover SHA-256 and attribution verified.')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--before-integration',action='store_true',help='Permit only the three separately built data toolkit indexes to be missing.')
    verify(p.parse_args().before_integration)
