"""Rebuild all report SVGs from disclosed values or the explicitly hypothetical model."""
from html import escape
from pathlib import Path
import csv
ROOT=Path(__file__).resolve().parents[1]
A=ROOT/'assets'
colors=['#417E65','#C6A66B']; grid='#CBD8CE'
class Svg:
 def __init__(self,w,h,title):self.w=w;self.h=h;self.s=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img"><title>{escape(title)}</title><rect width="{w}" height="{h}" fill="white"/>']
 def text(self,x,y,t,anchor='start',sz=22,weight='400'):
  self.s.append(f'<text x="{x:.3f}" y="{y:.3f}" text-anchor="{anchor}" font-family="Noto Sans CJK SC, sans-serif" font-size="{sz}" font-weight="{weight}" fill="#000000">{escape(str(t))}</text>')
 def rect(self,x,y,w,h,fill,dt=None):self.s.append(f'<rect x="{x:.3f}" y="{y:.3f}" width="{w:.3f}" height="{h:.3f}" fill="{fill}"'+(f' data-value="{dt}"' if dt is not None else '')+'/>')
 def line(self,x,y,x2,y2,stroke=grid,sw=1):self.s.append(f'<line x1="{x:.3f}" y1="{y:.3f}" x2="{x2:.3f}" y2="{y2:.3f}" stroke="{stroke}" stroke-width="{sw}"/>')
 def save(self,name): (A/name).write_text(''.join(self.s)+'</svg>')
def get(f):
 with (ROOT/'data'/f).open(encoding='utf-8-sig') as fp:return list(csv.DictReader(fp))
def trade():
 r=get('chart-trade.csv');s=Svg(1000,252,'2025年集成电路进出口数量、金额及同比变化')
 for left,metric,gr,head,mx in [(0,'quantity_100_million_units','quantity_yoy_percent','数量（亿个）',6000),(505,'trade_value_100_million_cny','trade_value_yoy_percent','金额（人民币亿元）',32000)]:
  x=left+65;w=262
  s.text(left+8,34,head,sz=24,weight='700');s.text(left+406,34,'同比',sz=19)
  for t in (0,mx//2,mx):
   q=x+w*t/mx;s.line(q,65,q,181);s.text(q,216,f'{t:,}','middle',18)
  for i,row in enumerate(r):
   y=91+63*i;v=int(row[metric]);s.text(left+8,y+8,row['direction'],sz=22)
   s.rect(x,y-14,w*v/mx,27,colors[i],v);s.text(left+399,y+8,f'{v:,}','end',21,'600');s.text(left+422,y+8,'+'+row[gr]+'%',sz=20)
  s.line(x,61,x,183,'#263D32',1.6)
 s.line(501,14,501,219,grid);s.save('ic-trade-2025.zh.svg')
def decode():
 rows=get('technical_decode.csv')
 s=Svg(1000,385,'同一解码负载下两种设备的每设备输出吞吐')
 s.rect(155,15,32,20,colors[0]);s.text(198,33,'Ascend 950DT',sz=21);s.rect(418,15,32,20,colors[1]);s.text(461,33,'SM100',sz=21)
 x0=105;right=956;y0=295;h=228
 for t in (0,10000,20000,30000):
  y=y0-h*t/30000;s.line(x0,y,right,y,'#263D32' if t==0 else grid,1.4 if t==0 else 1);s.text(x0-14,y+6,f'{t:,}','end',18)
 for i,row in enumerate(rows):
  center=x0+(i+.5)*(right-x0)/3
  for j,col in enumerate(('ascend950dt_output_toks_sec_device','sm100_output_toks_sec_device')):
   value=float(row[col]);px=center+(-64 if j==0 else 3);bh=h*value/30000;s.rect(px,y0-bh,60,bh,colors[j],row[col]);s.text(px+30,y0-bh-9,f'{value:,.0f}','middle',21,'600')
  s.text(center,y0+35,str(row['requests_per_dp_rank']),'middle',23)
 s.text(530,372,'每个数据并行副本的请求数（三档测试负载）','middle',20)
 s.save('decode-throughput.zh.svg')
def model_cost():
 from workbook import assumptions, calc
 base,cand=assumptions(); data=(calc(base)['unit_cost'],calc(cand)['unit_cost'],calc(cand|{'migration':0})['unit_cost'])
 s=Svg(1000,246,'作者情景：每百万达标输出词元成本'); x0=295;w=525;mx=24
 for t in range(0,25,6):
  x=x0+w*t/mx;s.line(x,24,x,186);s.text(x,223,str(t),'middle',20)
 for i,(name,value,c) in enumerate(zip(['既有方案','国产候选 · 首年','国产候选 · 后续年度'],data,[colors[0],colors[1],colors[1]])):
  y=43+59*i;s.text(12,y+13,name,sz=23);s.rect(x0,y-11,w*value/mx,30,c,f'{value:.8f}');s.text(x0+w*value/mx+14,y+13,f'{value:.2f}',sz=23,weight='600')
 s.line(x0,18,x0,183,'#263D32',1.6);s.save('tech-model-cost.zh.svg')
if __name__=='__main__':
 import sys
 task={'trade':trade,'decode':decode,'cost':model_cost}
 for name in (sys.argv[1:] or task):task[name]()
