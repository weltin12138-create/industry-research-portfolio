"""Localize only the labels of the signed Chinese SVGs. Numeric labels and shapes are preserved."""
from pathlib import Path
import re,json
from lxml import etree
ROOT=Path(__file__).resolve().parents[1]
MAPS={'model-scaling': {'GE-Act 2.0 作者实验：联合训练数据时长与未见任务成功率': 'GE-Act 2.0 author experiment: joint-training data hours and success on unseen tasks', '联合训练数据时长（小时；四个离散规模档位）': 'Joint-training data (hours; four discrete scale points)'}, 'software-reuse': {'作者情景：第一年各站平均成本与部署站数': 'Author scenario: first-year average cost per site and number of deployment sites', '各站独立适配': 'Independent adaptation', '共享：每站80小时': 'Shared: 80 h/site', '共享：每站160小时': 'Shared: 160 h/site', '完成同任务验证的部署站数': 'Deployment sites with the same task validated'}}
for stem,values in MAPS.items():
    src=ROOT/'assets'/(stem+'.zh.svg');dst=ROOT/'assets'/(stem+'.en.svg')
    parser=etree.XMLParser(resolve_entities=False,no_network=True)
    orig=etree.parse(str(src),parser);out=etree.parse(str(src),parser)
    for node in out.xpath('//*[local-name()="text" or local-name()="title" or local-name()="desc" or local-name()="tspan"]'):
        val=''.join(node.itertext())
        if val in values:
            assert len(node)==0
            node.text=values[val]
            # Allow a slightly shorter label-column size, not different geometry or values.
            if stem=='unitree-procurement' and node.tag.endswith('text') and node.get('x')=='10.0000':node.set('font-size','20')
        elif re.search(r'[\u3400-\u9fff]',val):raise AssertionError((src,val))
    A=list(orig.getroot().iter());B=list(out.getroot().iter());assert len(A)==len(B)
    for a,b in zip(A,B):
        assert a.tag==b.tag
        attrs=dict(a.attrib);new=dict(b.attrib)
        if stem=='unitree-procurement' and a.tag.endswith('text') and a.get('x')=='10.0000':attrs.pop('font-size',None);new.pop('font-size',None)
        assert attrs==new,(stem,a.tag,attrs,new)
        if a.tag.endswith('text') and (a.text or '') not in values:assert a.text==b.text
        if a.tag.endswith('text') and re.fullmatch(r'[\d,.%−+\-]+',a.text or ''):assert a.text==b.text
    dst.write_bytes(etree.tostring(out,encoding='UTF-8',xml_declaration=False))
    print(stem,'localization only; drawing geometry and numeric labels preserved')
