#!/usr/bin/env python3
"""Offline checks for crawlable, cited, source-backed public pages."""
import argparse, csv, hashlib, json, re, subprocess
from pathlib import Path
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree as ET
from html import unescape
from site_url import site_url
import geo_content
from discovery import VERIFIED_HOME, GSC_META, BING_META, BAIDU_META, CSV_LICENSE_PATH, CSV_LICENSE_KEYS_V1, CC_BY_40
ROOT=Path(__file__).resolve().parents[2]; DOCS=ROOT/'docs'; CANON=site_url()
DATA=json.loads((ROOT/'scripts/research_site/catalog.json').read_text('utf8'))
def schema(raw):
    return json.loads(re.search(r'<script type="application/ld\+json">(.+?)</script>',raw,re.S)[1])
def text(raw):return unescape(re.sub('<[^>]*>','',raw))
def paths(la,s):return ('en/' if la=='en' else '')+'reports/'+s+'/'
def verify(base=None):
    sm=ET.parse(DOCS/'sitemap.xml').getroot(); ns={'s':'http://www.sitemaps.org/schemas/sitemap/0.9'}
    ledger={u.findtext('s:loc',namespaces=ns):u.findtext('s:lastmod',namespaces=ns) for u in sm}
    rawrobots=(DOCS/'robots.txt').read_text()
    assert 'User-agent: *\nAllow: /' in rawrobots and 'Disallow:' not in rawrobots
    for proof in (GSC_META, BING_META, BAIDU_META):
        proof_pages={p.relative_to(DOCS).as_posix():p.read_text('utf8').count(proof) for p in DOCS.rglob('*.html')}
        assert {p:n for p,n in proof_pages.items() if n}==({'index.html':1} if CANON==VERIFIED_HOME else {})
        if CANON==VERIFIED_HOME:
            assert proof in (DOCS/'index.html').read_text('utf8').split('</head>',1)[0]
    license_text=(DOCS/CSV_LICENSE_PATH).read_text('utf8')
    assert license_text==(ROOT/'datasets'/Path(CSV_LICENSE_PATH).name).read_text('utf8')
    assert set(re.findall(r'^datasets/([a-z0-9-]+)\.csv$',license_text,re.M))==CSV_LICENSE_KEYS_V1
    assert 'Weltin Shao' in license_text and CC_BY_40 in license_text
    for lang in ('zh','en'):
        rootpath='en/' if lang=='en' else ''; home=(DOCS/rootpath/'index.html').read_text('utf8')
        assert 'id="author"' in home
        for row in DATA:
            slug=row['slug'];route=paths(lang,slug);url=CANON+route;fp=DOCS/route/'index.html';raw=fp.read_text('utf8')
            assert re.search(r'<a\b[^>]*href="[^"#?]*reports/'+re.escape(slug)+r'/"',home),slug
            d=schema(raw); assert d['@type']=='Article' and d['@id']==url+'#article' and 'id="article"' in raw
            assert d['mainEntityOfPage']==url and d['author']['@id']==CANON+'#author' and d['author']['url']==CANON+rootpath+'#author'
            heading=text(re.search(r'<h1>(.*?)</h1>',raw,re.S)[1]); cite=text(re.search(r'<p id="citation-text"[^>]*>(.*?)</p>',raw,re.S)[1])
            assert d['headline']==heading and heading in cite and cite.endswith(url) and 'Weltin Shao' in cite
            assert ('Data as of ' if lang=='en' else '数据截至 ') in cite
            assert re.search(r'<meta name="citation_fulltext_html_url" content="'+re.escape(url)+r'">',raw)
            assert 'datePublished' not in d and d.get('dateModified')==ledger[url]==row.get('updated_on')
            if base:
                prior=subprocess.check_output(['git','show',base+':'+fp.relative_to(ROOT).as_posix()],cwd=ROOT).decode()
                pat=r'<article class="prose"[^>]*>(.*?)</article>'
                assert re.search(pat,prior,re.S)[1]==re.search(pat,raw,re.S)[1],('article changed',route)
        dataraw=(DOCS/rootpath/'data/index.html').read_text('utf8'); entries=schema(dataraw)['mainEntity']['dataset']
        assert len(entries)==8
        assert f'href="{CC_BY_40}"' in dataraw and '../'+CSV_LICENSE_PATH+'"' in dataraw
        assert {obj['@id'].split('#dataset-')[-1] for obj in entries}==CSV_LICENSE_KEYS_V1
        for obj in entries:
            anchor=obj['@id'].split('#')[1]
            if anchor=='dataset-'+geo_content.DATASET_KEY:
                assert obj['url']==obj['sameAs']==CANON+geo_content.dataset_path(lang)
            else:
                assert obj['url']==CANON+rootpath+'data/#'+anchor
            row=re.search(r'<tr\s+id="'+re.escape(anchor)+r'"[^>]*>(.*?)</tr>',dataraw,re.S)
            desc=obj['description']
            assert isinstance(desc,str) and desc==desc.strip() and 50<=len(desc)<=5000, (lang,anchor,'invalid Dataset description length')
            assert row and desc in [text(v) for v in re.findall(r'<small>(.*?)</small>',row[1],re.S)], (lang,anchor,'missing visible Dataset description')
            rel=obj['distribution']['contentUrl'].removeprefix(CANON); path=DOCS/rel; rawfile=path.read_bytes()
            original=ROOT/'datasets'/path.name
            assert rawfile==subprocess.check_output(['git','show',':'+original.relative_to(ROOT).as_posix()],cwd=ROOT)
            rows=list(csv.DictReader(rawfile.decode('utf-8-sig').splitlines()))
            assert {unquote(urlsplit(link).path.split('/blob/main/')[1]) for link in obj['isBasedOn']}=={r['input_file'] for r in rows}
            assert obj.get('license')==CANON+CSV_LICENSE_PATH and not {'datePublished','dateModified'} & obj.keys()
        dataset_path=geo_content.dataset_path(lang)
        detail=(DOCS/dataset_path/'index.html').read_text('utf8')
        assert CANON+dataset_path in ledger
        assert schema(detail)['mainEntity']==next(x for x in entries if x['@id']==CANON+'data/#dataset-'+geo_content.DATASET_KEY)
        assert f'id="dataset-{geo_content.DATASET_KEY}"' in dataraw and dataset_path in dataraw
        assert f'href="{CANON+dataset_path}"' in detail
    assert all(not date for url,date in ledger.items() if '/reports/' not in url)
    print(f'{len(DATA)*2} report citations & author anchors, {len(ledger)} sitemap URLs ({sum(bool(x) for x in ledger.values())} explicit lastmod), 8 unique byte-verified CSVs in two languages; root-only verification proof. '+('Article inner HTML byte-identical to '+base if base else ''))
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--compare-base');verify(ap.parse_args().compare_base)
