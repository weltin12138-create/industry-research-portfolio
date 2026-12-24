"""Translate only SVG labels. Reuse Chinese geometry, actual values and every non-text color."""
from pathlib import Path
from lxml import etree
p=Path(__file__).resolve().parents[1]/'assets'
translations={
 'ic-trade-2025':{'数量（亿个）':'Quantity (100m units)','金额（人民币亿元）':'Value (RMB 100m)','同比':'YoY','进口':'Import','出口':'Export'},
 'decode-throughput':{'每个数据并行副本的请求数（三档测试负载）':'Requests per data-parallel replica (three load levels)'},
 'tech-model-cost':{'既有方案':'Existing system','国产候选 · 首年':'Local · first year','国产候选 · 后续年度':'Local · later years'},
}
for stem,loc in translations.items():
 tree=etree.parse(str(p/(stem+'.zh.svg')))
 root=tree.getroot()
 nodes=root.xpath('//*[local-name()="text" or local-name()="title" or local-name()="desc"]')
 for n in nodes:
  s=''.join(n.itertext()).strip()
  if etree.QName(n).localname=='text':
   if s in loc:
    n.text=loc[s]
    if s in ('进口','出口'):
     n.set('font-size','17.5');n.set('x',str(float(n.get('x'))+49));n.set('text-anchor','end')
   else:
    assert not any('\u4e00'<=c<='\u9fff' for c in s), (stem,s)
  elif etree.QName(n).localname=='title':
   n.text={'ic-trade-2025':'China IC imports and exports in 2025','decode-throughput':'Decode throughput per device for a comparable benchmark','tech-model-cost':'Illustrative cost per million qualified output tokens'}[stem]
  elif any('\u4e00'<=c<='\u9fff' for c in s):n.text='English chart; numerical inputs and geometry follow the original editable evidence.'
 out=p/(stem+'.en.svg');out.write_bytes(etree.tostring(root,encoding='utf-8'))
 print(out)
