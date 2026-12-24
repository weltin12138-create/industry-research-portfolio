"""Generate the three original vector figures from disclosed/assumption-labelled CSVs."""
from pathlib import Path
from decimal import Decimal as D,ROUND_HALF_UP
from html import escape
import csv,json
ROOT=Path(__file__).resolve().parents[1];A=ROOT/'assets'
THEME=json.loads((ROOT/'theme.json').read_text());c1,c2=THEME['series_primary'],THEME['series_secondary'];neg,pos=THEME['negative'],THEME['positive'];grid='#C8D1D0'
class SVG:
 def __init__(self,w,h,title):
  self.s=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img"><title>{escape(title)}</title><rect width="{w}" height="{h}" fill="white"/>']
 def text(self,x,y,t,anchor='start',sz=23,weight='400'):
  self.s.append(f'<text x="{x:.4f}" y="{y:.4f}" text-anchor="{anchor}" font-family="Noto Sans CJK SC,sans-serif" font-size="{sz}" font-weight="{weight}" fill="#000000">{escape(str(t))}</text>')
 def rect(self,x,y,w,h,fill,attr=''):
  self.s.append(f'<rect x="{x:.4f}" y="{y:.4f}" width="{w:.4f}" height="{h:.4f}" fill="{fill}" {attr}/>')
 def line(self,x,y,u,v,stroke=grid,sw=1,dash=''):
  self.s.append(f'<line x1="{x:.4f}" y1="{y:.4f}" x2="{u:.4f}" y2="{v:.4f}" stroke="{stroke}" stroke-width="{sw}"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>')
 def polygon(self,p,c):self.s.append(f'<polygon points="{" ".join(f"{x:.4f},{y:.4f}" for x,y in p)}" fill="{c}"/>')
 def save(self,name):(A/name).write_text(''.join(self.s)+'</svg>',encoding='utf-8')
def get(n):
 with (ROOT/'data'/n).open(encoding='utf-8-sig') as f:return list(csv.DictReader(f))
def fmt(v,n=1):return f'{D(v).quantize(D(10)**-n,rounding=ROUND_HALF_UP):,.{n}f}'.replace('-', '−')
def co(period,metric,src=None):
 rows=get('company_evidence.csv');r=next(r for r in rows if r['期间']==period and r['指标']==metric and (src is None or r['source_id']==src))
 return D(r['原始值或计算值'])
def procurement():
 cats=['机械零部件','电子元器件','电气类材料','包装类材料','辅材','基础材料'];vals=[co('FY2025',c+'采购金额','E01') for c in cats]
 assert sum(vals)==co('FY2025','原材料采购总额','E01')
 s=SVG(1060,445,'宇树科技2025年集团原材料采购结构')
 x0=224;w=660;mx=45000
 for t in (0,10000,20000,30000,40000):x=x0+w*t/mx;s.line(x,25,x,380);s.text(x,414,f'{t:,}','middle',20)
 for i,(c,v) in enumerate(zip(cats,vals)):
  y=45+62*i;s.text(10,y+12,c,sz=24);s.rect(x0,y-12,float(v)*w/mx,32,c1 if i==0 else '#AFA0B6',f'data-value="{v}"');s.text(x0+float(v)*w/mx+12,y+11,fmt(v,2),sz=23,weight='700')
 s.line(x0,24,x0,380,'#43384A',1.7)
 s.save('unitree-procurement.zh.svg')
def unitcost():
 periods=['FY2024','FY2025'];s=SVG(1000,350,'宇树人形机器人产品的混合平均售价和销售成本')
 for x,lab,col in [(235,'平均售价',c1),(510,'平均销售成本',c2)]:s.rect(x,10,33,20,col);s.text(x+43,29,lab,sz=23)
 x0=110;right=960;y0=292;h=233
 for t in range(0,31,10):y=y0-h*t/30;s.line(x0,y,right,y,'#44374B' if not t else grid,1.5 if not t else 1);s.text(95,y+7,str(t),'end',20)
 for i,p in enumerate(periods):
  a=co(p,'人形机器人混合平均售价','E01');b=co(p,'人形机器人主营成本','E01')/co(p,'人形机器人销量','E01');center=x0+(i+.5)*(right-x0)/2
  for j,v in enumerate((a,b)):
   x=center+(-67 if j==0 else 5);bh=h*float(v)/30;s.rect(x,y0-bh,62,bh,(c1,c2)[j],f'data-value="{v}"');s.text(x+31,y0-bh-9,fmt(v,2),'middle',24,'700')
  s.text(center,332,p[-4:]+'年','middle',24)
 s.save('unitree-humanoid-unit-cost.zh.svg')
def mix():
 cats=['直接材料','直接人工','制造费用','委外加工费'];colors=['#A898B4','#D0BA8C','#B9C3CB','#DDC9D8'];s=SVG(1060,300,'绿的谐波公司谐波减速器及金属部件成本构成')
 x0=135;w=876
 for j,(c,col) in enumerate(zip(cats,colors)):
  x=91+237*j;s.rect(x,13,28,18,col);s.text(x+37,31,c,sz=21)
 for t in (0,25,50,75,100):x=x0+w*t/100;s.line(x,57,x,226);s.text(x,260,f'{t}%','middle',20)
 for i,p in enumerate(('FY2024','FY2025')):
  y=80+86*i;tot=D(0);s.text(x0-18,y+32,p[-4:]+'年','end',24,'600')
  vals=[co(p,'谐波减速器及金属部件-'+c+'占比','E02') for c in cats];assert sum(vals)==100
  for v,c in zip(vals,colors):
   x=x0+w*float(tot)/100;ww=w*float(v)/100;s.rect(x,y,ww,52,c,f'data-value="{v}"');s.text(x+ww/2,y+33,fmt(v,2)+'%','middle',21,'700');tot+=v
 s.line(x0,58,x0,227,'#44374B',1.5);s.save('leader-gear-cost-mix.zh.svg')
def makebuy():
 rows={r['scenario']:r for r in get('make-buy-scenario.csv')};s=SVG(1050,370,'作者情景：同需求下自制与外购每合格件成本')
 for x,lab,col in [(260,'自制',c1),(550,'外购',c2)]:s.rect(x,13,33,22,col);s.text(x+43,33,lab,sz=22)
 x0=110;right=1015;y0=307;h=246
 for t in range(0,2001,500):y=y0-h*t/2000;s.line(x0,y,right,y,'#44374B' if not t else grid,1.5 if not t else 1);s.text(x0-13,y+7,f'{t:,}','end',20)
 for i,k in enumerate(('low-demand','base','high-feasible')):
  r=rows[k];assert r['make_full_demand_feasible'].upper()=='TRUE';values=[D(r[x]) for x in ('make_cost_per_planned_good_cny','buy_cost_per_good_cny')];ct=x0+(i+.5)*(right-x0)/3
  for j,v in enumerate(values):
   x=ct+(-70 if j==0 else 6);bh=h*float(v)/2000;s.rect(x,y0-bh,65,bh,(c1,c2)[j],f'data-value="{v}"');s.text(x+32.5,y0-bh-9,fmt(v,2),'middle',21,'700')
  s.text(ct,343,f"{int(r['annual_demand_good_units']):,}件/年",'middle',22)
 s.save('make-buy-volume.zh.svg')
if __name__=='__main__':procurement();unitcost();mix();makebuy()
