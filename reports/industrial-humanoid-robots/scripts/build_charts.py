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
def ifr():
 r=get('chart_ifr_installations.csv');a,b,c=[D(x['value_10000_units']) for x in r]
 assert a>b>c>0
 s=SVG(1000,310,'2025年工业机器人新增安装量：全球、中国和中国供应商')
 x=212;w=680;scale=w/65;col1='#98A8AD';col2='#DCE2E3'
 # Both bars share the same scale, and bar lengths encode raw published units.
 for v in range(0,61,10):u=x+scale*v;s.line(u,32,u,244);s.text(u,276,v,'middle',19)
 s.text(16,81,'全球',sz=23,weight='700');s.text(16,186,'中国境内',sz=23,weight='700')
 for y,total,first,second,firstlabel,secondlabel,colors in [(62,a,b,a-b,'中国境内','其他市场',(col1,col2)),(167,b,c,b-c,'中国供应商','其他供应商',(c2,col2))]:
  width=float(first)*scale;ww=float(second)*scale
  s.rect(x,y,width,37,colors[0],f'data-value="{first}"');s.rect(x+width,y,ww,37,colors[1],f'data-value="{second}"')
  s.text(x+width/2,y+26,fmt(first),'middle',22,'700');s.text(x+width+ww/2,y+26,fmt(second),'middle',22,'700')
  s.text(x+float(total)*scale+11,y+27,fmt(total),sz=22,weight='700')
  s.text(x+width/2,y+66,firstlabel,'middle',19);s.text(x+width+ww/2,y+66,secondlabel,'middle',19)
 s.line(x,32,x,244,'#2E3A3D',1.8)
 s.text(500,303,'工业机器人总体新增安装量','middle',19)
 s.save('ifr-industrial-installations.zh.svg')
def cash_bridge():
 rows=get('chart_ubtech_cash_bridge.csv');vs=[D(r['amount_rmb_thousand'])/1000 for r in rows];assert sum(vs[:-1])==vs[-1]
 s=SVG(1180,510,'优必选2026年上半年合并经营现金净额调节桥')
 x0=300;x1=895;lo=D(-1200);hi=D(200)
 X=lambda v:x0+(x1-x0)*float((D(v)-lo)/(hi-lo))
 Y=lambda i:65+64*i
 for t in range(-1200,201,200):
  x=X(t);s.line(x,42,x,410);s.text(x,454,f'{t:,}','middle',21)
 xz=X(0)
 s.line(926,33,926,423,grid);s.text(1000,31,'本项金额','middle',23,'700');s.text(1128,31,'累计金额','middle',23,'700')
 acc=D(0)
 for i,(r,val) in enumerate(zip(rows,vs)):
  y=Y(i);s.text(14,y+9,r['metric'],sz=24,weight='600' if i in (0,5) else '400')
  a=acc if i not in (0,5) else D(0);b=val if i in (0,5) else acc+val
  if i not in (0,5):s.line(X(a),Y(i-1)+13,X(a),y-12,'#869598',1.8,'4 4')
  col=c1 if i in (0,5) else neg if val<0 else pos
  pa,pb=X(a),X(b)
  if i in (0,5):
   s.rect(min(pa,pb),y-13,abs(pb-pa),26,col,f'data-value="{val}"')
  else:
   # The tip follows the exact cumulative value; for tiny positive changes the arrow is a point, not an enlarged block.
   dist=abs(pb-pa);dr=1 if pb>=pa else -1;arrow=min(13,dist*.75)
   s.polygon([(pa,y-10),(pb-dr*arrow,y-10),(pb-dr*arrow,y-15),(pb,y),(pb-dr*arrow,y+15),(pb-dr*arrow,y+10),(pa,y+10)],col)
   if dist<4:s.s.append(f'<circle cx="{pb:.4f}" cy="{y}" r="3.1" fill="{col}"/>')
  s.text(1048,y+8,('+' if val>0 else '')+fmt(val),'end',23,'600')
  s.text(1171,y+8,('+' if b>0 else '')+fmt(b),'end',23,'600')
  acc=b
 # Frontmost, unambiguous zero line. Separate quantity sign and direction in legend.
 s.line(xz,40,xz,413,'#263D3C',2.5)
 for x,label,col in [(280,'合计',c1),(482,'增加',pos),(672,'减少',neg)]:
  s.rect(x,478,30,16,col);s.text(x+38,492,label,sz=22)
 s.save('ubtech-cash-bridge.zh.svg')
def workload():
 b={ (int(r['shifts']),r['scheme_id']):r for r in get('tco_scenarios.csv') if r['scenario_id'].startswith('Base_')}
 assert len(b)==6 and all(r['feasible']=='True' for r in b.values())
 s=SVG(1000,395,'作者情景：同一任务的单班和双班成本')
 for x,lab,col in [(250,'单班：8万件',c1),(540,'双班：16万件',c2)]:s.rect(x,14,30,19,col);s.text(x+40,32,lab,sz=22)
 x0=102;right=963;y0=330;h=270;top=D(2)
 for tick in (D(0),D('.5'),D(1),D('1.5'),D(2)):
  y=y0-h*float(tick/top);s.line(x0,y,right,y,'#304145' if tick==0 else grid,1.5 if tick==0 else 1);s.text(90,y+7,fmt(tick),'end',20)
 for i,key in enumerate(('Manual','Mobile_arm','Humanoid')):
  ctr=x0+(i+.5)*(right-x0)/3
  for j,sh in enumerate((1,2)):
   r=b[(sh,key)];v=D(r['cost_rmb_per_good_unit']);bh=h*float(v/top);x=ctr+(-65 if j==0 else 5)
   s.rect(x,y0-bh,60,bh,(c1,c2)[j],f'data-value="{v}"');s.text(x+30,y0-bh-10,fmt(v,3),'middle',23,'700')
  s.text(ctr,y0+39,b[(1,key)]['scheme'],'middle',25)
 
 s.save('workload-cost.zh.svg')

def supplier_cash():
 rows=get('technical_supplier_cash_delays.csv')
 groups={i:sorted([r for r in rows if int(r['receipt_lag_months'])==i],key=lambda r:int(r['month'])) for i in (1,2,3)}
 assert all(len(g)==13 and [int(r['month']) for r in g]==list(range(13)) for g in groups.values())
 s=SVG(1080,445,'作者情景：设备销售商不同回款时点的月末累计现金')
 opts=[(c1,'验收后1个月'),(c2,'验收后2个月'),('#814E79','验收后3个月')]
 for i,(col,lab) in enumerate(opts):
  x=112+300*i;s.line(x,21,x+38,21,col,5);s.text(x+48,29,lab,sz=21)
 x0=110;x1=920;yt=64;yb=357
 X=lambda m:x0+(x1-x0)*m/12;Y=lambda z:yt+(yb-yt)*float(-D(z)/D(3000))
 for v in range(0,-3001,-500):
  y=Y(v);s.line(x0,y,x1,y,'#28363C' if v==0 else grid,1.8 if v==0 else .9);s.text(x0-13,y+7,f'{v:,}'.replace('-', '−'),'end',20)
 for m in range(13):
  x=X(m);s.line(x,yb,x,yb+7,'#7B8B8D',1);s.text(x,yb+33,str(m),'middle',19)
 # Identical overlapping intervals are plotted accurately, not offset. Endpoints make each scenario distinguishable.
 for lag,(col,label) in reversed(list(zip(groups,opts))):
  values=[D(r['month_end_cumulative_cash_wanyuan']) for r in groups[lag]]
  coords=[(X(i),Y(v)) for i,v in enumerate(values)]
  s.s.append(f'<polyline points="{" ".join(f"{x:.4f},{y:.4f}" for x,y in coords)}" fill="none" stroke="{col}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"/>')
  for i in (11,12):
   x,y=coords[i];s.s.append(f'<circle cx="{x:.4f}" cy="{y:.4f}" r="4.6" fill="{col}"/>')
  s.text(coords[11][0]-8,coords[11][1]+26,fmt(values[11],0),'end',20,'600')
  s.text(coords[12][0]+13,coords[12][1]+6,fmt(values[12],0),sz=22,weight='700')
 s.text(530,432,'月份（0为首笔制造预付）','middle',23)
 s.save('supplier-cash-scenarios.zh.svg')
if __name__=='__main__':
 ifr();cash_bridge();workload();supplier_cash()
