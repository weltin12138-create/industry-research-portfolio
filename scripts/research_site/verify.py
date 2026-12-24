#!/usr/bin/env python3
"""Offline validation for every Page, asset, chapter, chart, citation and repository download."""
import argparse, collections, json, re, struct
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse, urljoin, unquote
from xml.etree.ElementTree import parse
ROOT=Path(__file__).resolve().parents[2]; OUT=ROOT/'docs'
SITE='https://weltin12138-create.github.io/industry-research-portfolio/'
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
        h=Read();h.feed(f.read_text(encoding='utf8'));pages[f]=h
        assert h.count['h1']==1 and h.count['main']==1,(f,h.count)
        assert len(set(h.ids))==len(h.ids),(f,[k for k,n in collections.Counter(h.ids).items() if n>1])
        assert any(t=='meta' and a.get('property')=='og:image' and a['content'].endswith('.png') for t,a in h.tags),f
        assert len([a for t,a in h.tags if t=='link' and a.get('rel')=='alternate'])==3,f
        assert all(not a.get('src','').startswith(('http:','https:','//')) for t,a in h.tags if t in ['script','img']),f
        if 'reports' in f.parts:
            slug=f.parent.name; lang='en' if f.relative_to(OUT).parts[0]=='en' else 'zh'
            md=(ROOT/'reports'/slug/('README.en.md' if lang=='en' else 'README.md')).read_text(encoding='utf8')
            assert len(re.findall(r'^## ',md,re.M))==h.count['h2']-2,(slug,lang,'chapter count')
            table_count=len(re.findall(r'^\s*\|\s*:?-{3,}',md,re.M))
            assert table_count==h.count['table'],(slug,lang,'table count',table_count,h.count['table'])
            refs=set(re.findall(r'<a name="(user-content-ref-\d+)"></a>',md))
            assert refs and refs=={x for x in h.ids if x.startswith('user-content-ref-')},(slug,lang,'refs')
            assert len(re.findall(r'!\[.+?\]\(assets/.+?\.svg\)',md))==sum('/cover.svg' not in x and not x.endswith('/mark.svg') for x in h.images),(slug,lang,'charts')
    assert len(pages)==2*(1+len(catalog)),len(pages)
    url_count=collections.Counter()
    for f,h in pages.items():
        base=SITE+f.relative_to(OUT).parent.as_posix().strip('.')+'/'
        for raw in h.links+h.images+[a['href'] for t,a in h.tags if t=='link' and a.get('rel') in ('stylesheet','icon')]+[a['src'] for t,a in h.tags if t=='script' and 'src' in a]:
            full=urljoin(base,raw); p=urlparse(full)
            if full.startswith(SITE):
                rel=unquote(p.path).removeprefix('/industry-research-portfolio/').lstrip('/');target=OUT/rel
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
    approved={f for f in pages}|{OUT/r for r in ['robots.txt','sitemap.xml','.nojekyll','assets/site.css','assets/filter.js','assets/mark.svg','assets/social/library.png']}
    for r in catalog:
        slug=r['slug']; approved.update([OUT/'assets'/slug/'cover.svg',OUT/'assets/social'/(slug+'.png')])
        for name in ['README.md','README.en.md']:
            md=(ROOT/'reports'/slug/name).read_text(encoding='utf8')
            approved.update(OUT/'assets'/slug/Path(m).name for m in re.findall(r'!\[.+?\]\((assets/[^)]+?)\)',md))
    unexpected={f for f in OUT.rglob('*') if f.is_file()}-approved
    assert not unexpected,('Unapproved file in publishing directory',unexpected)
    assert len(list(parse(OUT/'sitemap.xml').getroot()))==len(pages)
    print(f'{len(pages)} pages validated: {url_count["internal"]} local links/assets/fragments; {url_count["repository"]} GitHub file links. Five 1200×630 PNG previews.')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--before-integration',action='store_true',help='Permit only the three separately built data toolkit indexes to be missing.')
    verify(p.parse_args().before_integration)
