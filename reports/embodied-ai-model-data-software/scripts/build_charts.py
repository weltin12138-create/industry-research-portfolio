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
def scale():
 r=get('model_scaling.csv');s=SVG(1050,375,'GE-Act 2.0 作者实验：联合训练数据时长与未见任务成功率')
 for x,lab,col in [(275,'G1-OP',c1),(570,'G2-90D',c2)]:s.rect(x,13,33,21,col);s.text(x+42,32,lab,sz=23)
 x0=100;right=1030;y0=302;h=239
 for t in range(0,51,10):y=y0-h*t/50;s.line(x0,y,right,y,'#203C47' if not t else grid,1.5 if not t else 1);s.text(x0-13,y+7,str(t)+'%','end',20)
 for i,row in enumerate(r):
  ct=x0+(i+.5)*(right-x0)/len(r)
  for j,k in enumerate(('g1_op_success_pct','g2_90d_success_pct')):
   v=D(row[k]);bh=h*float(v)/50;x=ct+(-61 if j==0 else 4);s.rect(x,y0-bh,56,bh,(c1,c2)[j],f'data-value="{v}"');s.text(x+28,y0-bh-8,fmt(v,1)+'%','middle',20,'700')
  s.text(ct,y0+32,f"{int(row['joint_training_data_hours']):,}",'middle',22)
 s.text(560,368,'联合训练数据时长（小时；四个离散规模档位）','middle',20)
 s.save('model-scaling.zh.svg')
def software():
 rs=get('software_reuse_scenarios.csv');r={h:sorted([z for z in rs if int(z['shared_adaptation_hours_per_site'])==h],key=lambda z:int(z['sites'])) for h in (80,160)}
 s=SVG(1080,440,'作者情景：第一年各站平均成本与部署站数')
 for i,(label,col) in enumerate([('各站独立适配','#62747F'),('共享：每站80小时',c1),('共享：每站160小时',c2)]):
  x=80+340*i;s.line(x,19,x+38,19,col,4,'8 5' if i==0 else '');s.text(x+47,26,label,sz=21)
 x0=102;x1=940;yt=54;yb=356
 X=lambda n:x0+(x1-x0)*(n-1)/14
 Y=lambda z:yb-(yb-yt)*float(D(z)/400000)
 for k in (0,10,20,30,40):y=Y(k*10000);s.line(x0,y,x1,y,'#203C47' if not k else grid,1.5 if not k else 1);s.text(x0-13,y+7,str(k),'end',21)
 for n in (1,3,5,7,10,12,15):x=X(n);s.line(x,yb,x,yb+7,'#879A9E');s.text(x,yb+33,n,'middle',21)
 base=D(rs[0]['independent_per_site_rmb']);s.line(x0,Y(base),x1,Y(base),'#62747F',3,'8 5');s.text(x1+13,Y(base)+6,fmt(base/10000,1),sz=22,weight='700')
 for h,c in ((160,c2),(80,c1)):
  xy=[(X(int(row['sites'])),Y(D(row['shared_avg_rmb_per_site']))) for row in r[h]]
  s.s.append(f'<polyline points="{" ".join(f"{x:.4f},{y:.4f}" for x,y in xy)}" fill="none" stroke="{c}" stroke-width="4" stroke-linejoin="round"/>')
  for n in (5,7,10,15):
   x,y=xy[n-1];s.s.append(f'<circle cx="{x}" cy="{y}" r="4.2" fill="{c}"/>')
  val=D(r[h][-1]['shared_avg_rmb_per_site'])/10000;s.text(x1+13,xy[-1][1]+6,fmt(val,1),sz=22,weight='700')
 s.text(530,431,'完成同任务验证的部署站数','middle',21)
 s.save('software-reuse.zh.svg')
if __name__=='__main__':scale();software()
