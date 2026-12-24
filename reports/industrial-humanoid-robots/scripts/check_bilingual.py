"""Check alignment of the two independent manuscript sources and vector exhibits."""
from pathlib import Path
import re,subprocess,csv
from lxml import html,etree
R=Path(__file__).resolve().parents[1]
def dom(p):
 s=subprocess.check_output(['pandoc','-f','gfm+raw_html-tex_math_dollars','-t','html5','--wrap=none',str(p)]).decode()
 return html.fragment_fromstring(s,create_parent='div')
a,b=[dom(R/name) for name in ('README.md','README.en.md')]
tx=lambda q:' '.join(q.itertext()).strip()
# Section numbering and counts; translation may change wording but not scope.
h=lambda d:[re.match(r'^(\d+)',tx(n)).group(1) for n in d.xpath('./h2') if re.match(r'^\d+',tx(n))]
assert h(a)==h(b)==[f'{i:02}' for i in range(1,9)]
def labels(d):
 return [int(re.match(r'^(?:图表|Exhibit)\s*(\d+)',tx(n)).group(1)) for n in d.xpath('p|h3|h4') if re.match(r'^(?:图表|Exhibit)\s*\d+',tx(n))]
assert labels(a)==labels(b)==list(range(1,22))
def shape(d):return [[len(r.xpath('./th|./td')) for r in t.xpath('.//tr')] for t in d.xpath('//table')]
assert shape(a)==shape(b)
refs=lambda d:[z.get('href') for z in d.xpath('//a[@href]') if z.get('href').startswith(('https://','http://','#'))]
assert refs(a)==refs(b),'Public citation and anchor order differs'
ims=lambda d:[x.get('src') for x in d.xpath('//img')]
assert [p.replace('.zh.','.en.') for p in ims(a)]==ims(b)
for p in ims(a)+ims(b):assert (R/p).is_file()
sources=list(csv.DictReader((R/'source_log.csv').open(encoding='utf-8-sig')))
assert len(sources)==27
for k in range(1,28):assert any(x.get('name')==f'user-content-ref-{k}' or x.get('id')==f'user-content-ref-{k}' for x in b.xpath('//a[@name or @id]'))
for p in (R/'assets').glob('*.en.svg'):
 o=p.with_name(p.name.replace('.en.','.zh.'))
 marks=lambda z:[etree.tostring(x,method='c14n') for x in etree.parse(str(z)).xpath('//*[local-name()="rect" or local-name()="polygon" or local-name()="line" or local-name()="circle" or local-name()="polyline"]')]
 assert marks(p)==marks(o)
print('8 numbered sections; 21 exhibits; 27 sources; identical link order and table dimensions; all four chart geometries/values unchanged')
