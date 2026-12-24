"""English text labels only: preserve all SVG data values, geometric shapes and color semantics."""
from pathlib import Path
from lxml import etree
ROOT=Path(__file__).resolve().parents[1];A=ROOT/'assets'
translations={
'ifr-industrial-installations':{'2025年工业机器人新增安装量：全球、中国和中国供应商':'Industrial robot installations in 2025: world, China and domestic suppliers',
'全球':'Global','中国境内':'China','其他市场':'Other markets','中国供应商':'Chinese suppliers','其他供应商':'Other suppliers','工业机器人总体新增安装量':'New industrial robot installations'},
'ubtech-cash-bridge':{'优必选2026年上半年合并经营现金净额调节桥':'UBTECH H1 2026 consolidated operating cash-flow reconciliation',
'本项金额':'Change','累计金额':'Cumulative','合并净亏损':'Consolidated net loss','存货调整':'Inventory adjustment','经营性应收调整':'Operating receivables','经营性应付调整':'Operating payables','其他调节项合计':'Other adjustments','经营活动现金净额':'Net operating cash flow','合计':'Total','增加':'Increase','减少':'Decrease'},
'workload-cost':{'作者情景：同一任务的单班和双班成本':'Illustrative single- and double-shift cost for the same task',
'单班：8万件':'1 shift: 80,000 totes','双班：16万件':'2 shifts: 160,000 totes','人工':'Manual station','移动机械臂':'Mobile manipulator','人形机器人':'Humanoid'},
'supplier-cash-scenarios':{'作者情景：设备销售商不同回款时点的月末累计现金':'Illustrative equipment supplier cumulative cash by collection timing',
'验收后1个月':'Paid after 1 month','验收后2个月':'Paid after 2 months','验收后3个月':'Paid after 3 months','月份（0为首笔制造预付）':'Month (0 = initial manufacturing prepayment)'}
}
for stem,d in translations.items():
 s=A/(stem+'.zh.svg');tree=etree.parse(str(s))
 for n in tree.xpath('//*[local-name()="title" or local-name()="text"]'):
  k=''.join(n.itertext());translated=d.get(k)
  if translated is None:
   assert not any('\u4e00'<=c<='\u9fff' for c in k),(s,k)
   continue
  n.text=translated
  if stem=='ubtech-cash-bridge' and n.get('x')=='14.0000':n.set('font-size','21')
  if stem=='workload-cost' and k=='移动机械臂':n.set('font-size','22')
  if stem=='ubtech-cash-bridge' and k in ('本项金额','累计金额'):
   n.set('font-size','20');n.set('text-anchor','end');n.set('x','1048' if k=='本项金额' else '1171')
 target=A/(stem+'.en.svg');target.write_bytes(etree.tostring(tree.getroot(),encoding='UTF-8'));print(target)
