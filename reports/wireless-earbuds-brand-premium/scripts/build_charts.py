from chart_common import *
def market(en):
 s=SVG(1130,505,'Global smart personal audio: differing category growth in Q3 2026' if en else '2026Q3全球智能个人音频不同类别同比')
 rr=rows('market_yoy.csv');x0,x1=395,1052;xp=lambda v:x0+(float(v)+10)/40*(x1-x0);z=xp(0)
 for v in range(-10,31,10):
  x=xp(v);s.line(x,42,x,448,DARK if v==0 else GRID,1.5 if v==0 else 1);s.text(x,479,fmt(D(v)),20,'middle')
 s.text(9,29,'Market and broad categories' if en else '市场及大品类',22,'start',True)
 s.text(9,205,'TWS form factors and price tiers' if en else 'TWS子形态及价位段',22,'start',True);s.line(8,184,1100,184,GRID,.9)
 for i,r in enumerate(rr):
  y=65+i*44+(35 if i>=3 else 0);v=D(r['yoy_percent']);x=xp(v);s.text(10,y+7,r['metric' if en else 'metric_zh'],21)
  s.rect(min(z,x),y-14,abs(x-z),28,NEG if v<0 else (ACC if i<3 else LIGHT),value=v);s.text(x+8 if v>0 else x-8,y+7,fmt(v,1,True)+'%',21,'start' if v>0 else 'end',True)
 s.save('market-yoy','en' if en else 'zh')
def gp(en):
 s=SVG(1060,408,'Edifier group and category gross profits' if en else '漫步者合并及产品类别毛利')
 allr=rows('edifier_financial.csv');labels=['Headphones','Speakers','Group'];cn=['耳机','音响','合并集团'];x0,x1=99,1020;y0,y1=345,62;yp=lambda v:y0-float(v)/600*(y0-y1)
 legend(s,[(285,LIGHT,'2025 H1'),(565,ACC,'2026 H1')])
 for v in range(0,601,150):
  y=yp(v);s.line(x0,y,x1,y,DARK if not v else GRID,1.5 if not v else 1);s.text(x0-12,y+7,fmt(D(v)),21,'end')
 for i,k in enumerate(labels):
  cx=x0+(i+.5)/3*(x1-x0);s.text(cx,383,k if en else cn[i],24,'middle')
  for j,p in enumerate(['2025H1','2026H1']):
   r=next(r for r in allr if r['period']==p and r['category']==k);v=D(r['gross_profit_rmb'])/1000000;x=cx-87+88*j;y=yp(v)
   s.rect(x,y,78,y0-y,LIGHT if j==0 else ACC,value=v);s.text(x+39,y-8,fmt(v,2),19,'middle',True)
 s.save('edifier-gp','en' if en else 'zh')
def profit(en):
 rr=rows('model_scenarios.csv');vs=[D(r['incremental_profit_after_fixed'])/10000 for r in rr];mn=-100;mx=120
 while min(vs)<mn:mn-=50
 while max(vs)>mx:mx+=50
 s=SVG(1150,480,'Author scenarios: incremental profit after fixed expenditure' if en else '作者情景：扣除固定增量投入后的经营贡献')
 x0,x1=420,1040;xp=lambda d:x0+(float(d)-mn)/(mx-mn)*(x1-x0);z=xp(0)
 for v in range(((mn+24)//25)*25,mx+1,25):
  x=xp(v);s.line(x,37,x,424,DARK if v==0 else GRID,1.5 if v==0 else 1);s.text(x,452,fmt(D(v)),19,'middle')
 for i,(r,v) in enumerate(zip(rr,vs)):
  y=66+i*62;x=xp(v);s.text(8,y+7,r['scenario' if en else 'scenario_zh'],21)
  s.rect(min(z,x),y-18,abs(x-z),36,ACC if v>=0 else NEG,value=v);s.text(1140,y+7,fmt(v,2,True),22,'end',True)
 s.save('premium-scenarios','en' if en else 'zh')
if __name__=='__main__':
 for en in (False,True):market(en);gp(en);profit(en)
