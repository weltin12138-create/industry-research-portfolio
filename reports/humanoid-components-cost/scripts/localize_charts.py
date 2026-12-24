"""Localize only the labels of the signed Chinese SVGs. Numeric labels and shapes are preserved."""
from pathlib import Path
import re,json
from lxml import etree
ROOT=Path(__file__).resolve().parents[1]
MAPS={'leader-gear-cost-mix': {'绿的谐波公司谐波减速器及金属部件成本构成': 'Leaderdrive: cost mix of harmonic reducers and metal components', '直接材料': 'Direct materials', '直接人工': 'Direct labor', '制造费用': 'Mfg. overhead', '委外加工费': 'Outsourced work', '2024年': '2024', '2025年': '2025'}, 'make-buy-volume': {'作者情景：同需求下自制与外购每合格件成本': 'Author scenario: make-or-buy cost per qualifying unit at equal demand', '自制': 'Make in-house', '外购': 'Buy externally', '2,000件/年': '2,000 units/year', '6,000件/年': '6,000 units/year', '15,000件/年': '15,000 units/year'}, 'unitree-humanoid-unit-cost': {'宇树人形机器人产品的混合平均售价和销售成本': 'Unitree humanoid robots: blended average selling price and cost of sales', '平均售价': 'Average selling price', '平均销售成本': 'Average cost of sales', '2024年': '2024', '2025年': '2025'}, 'unitree-procurement': {'宇树科技2025年集团原材料采购结构': 'Unitree: 2025 group raw-material procurement mix', '机械零部件': 'Mechanical parts', '电子元器件': 'Electronic parts', '电气类材料': 'Electrical materials', '包装类材料': 'Packaging materials', '辅材': 'Auxiliary materials', '基础材料': 'Basic materials'}}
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
