from chart_common import *
def gp(en):
 s=SVG(1120,396,'Regional increase in group gross profit' if en else '集团分地区毛利变动')
 rr=rows('robot_regional_gp_change.csv');x0,x1=285,1018;xp=lambda v:x0+(float(v)+200)/1300*(x1-x0);z=xp(0)
 for v in [-200,0,200,400,600,800,1000]:
  x=xp(v);s.line(x,38,x,329,DARK if v==0 else GRID,1.6 if v==0 else 1);s.text(x,360,fmt(D(v)),20,'middle')
 for i,r in enumerate(rr):
  y=75+i*70;v=D(r['gross_profit_change_RMB_million']);co={'Roborock':'石头科技','Ecovacs':'科沃斯'}.get(r['company'],r['company']);region={'domestic':'境内','overseas':'境外'}.get(r['region'],r['region']);label=(r['company']+' · '+r['region'].title()) if en else co+' · '+region;s.text(5,y+7,label,21)
  x=xp(v);s.rect(min(z,x),y-19,abs(x-z),38,NEG if v<0 else (ACC if i<2 else LIGHT),value=v);s.text(1109,y+7,fmt(v,2,True),20,'end',True)
 s.save('robot-regional-gp-change','en' if en else 'zh')
def inv(en):
 s=SVG(980,376,'Consolidated inventory balances' if en else '集团期末存货余额')
 rr=rows('robot_inventory_growth.csv');x0,x1=100,945;y0,y1=322,50;yp=lambda v:y0-float(v)/7000*(y0-y1)
 legend(s,[(255,LIGHT,'2025 year-end' if en else '2025年末'),(570,ACC,'2026-09-30')])
 for v in range(0,7001,1000):
  y=yp(v);s.line(x0,y,x1,y,DARK if v==0 else GRID,1.5 if v==0 else 1);s.text(x0-10,y+7,fmt(D(v)),20,'end')
 for i,r in enumerate(rr):
  cx=x0+(i+.5)/2*(x1-x0);cn={'Roborock':'石头科技','Ecovacs':'科沃斯'}.get(r['company'],r['company']);s.text(cx,356,r['company'] if en else cn,22,'middle')
  for j,key in enumerate(['inventory_2025_end_RMB','inventory_2026_09_30_RMB']):
   v=D(r[key])/1000000;x=cx-100+j*104;y=yp(v);s.rect(x,y,94,y0-y,LIGHT if j==0 else ACC,value=v);s.text(x+47,y-9,fmt(v,2),20,'middle',True)
 s.save('robot-inventory-growth','en' if en else 'zh')
def cash(en):
 s=SVG(1130,475,'Author scenario: month-end cumulative operating cash' if en else '作者情景：月末累计经营现金')
 rr=rows('robot_export_cash.csv');x0,x1=105,920;y0,y1=356,62;xp=lambda m:x0+float(m)/7*(x1-x0);yp=lambda v:y0-(float(v)+3500)/4500*(y0-y1)
 for v in [-3500,-3000,-2000,-1000,0,1000]:
  y=yp(v);s.line(x0,y,x1,y,DARK if not v else GRID,1.7 if not v else 1);s.text(x0-12,y+7,fmt(D(v)),20,'end')
 for i in range(8):s.text(xp(i),388,f'M{i}',21,'middle')
 lab=['Base','Delayed settlement','Combined stress'] if en else ['基准','回款延迟','组合压力'];colors=[ACC,'#73859A',NEG]
 for i,(key,color) in enumerate(zip(['base_cumulative_usd','delayed_cumulative_usd','combined_cumulative_usd'],colors)):
  dr=[D(r[key])/1000 for r in rr];p=[(xp(int(r['month'])),yp(v)) for r,v in zip(rr,dr)]
  s.s.append('<polyline points="'+ ' '.join(f'{x:.4f},{y:.4f}' for x,y in p)+'" fill="none" stroke="'+color+'" stroke-width="3.8"'+ (' stroke-dasharray="7 4"' if i==1 else '')+'/>')
  for (x,y),v in zip(p,dr):s.s.append(f'<circle cx="{x:.4f}" cy="{y:.4f}" r="4.5" fill="{color}" data-value="{v}"/>')
  # Exact terminal values; equal terminal values are labeled once.
  if i!=1:s.text(x1+10,p[-1][1]+7,fmt(dr[-1],2),20,'start',True)
  ix=min(range(len(dr)),key=lambda t:dr[t]);x,y=p[ix]
  s.s.append(f'<circle cx="{x:.4f}" cy="{y:.4f}" r="7" fill="white" stroke="{color}" stroke-width="2.5"/>')
  lx=120+i*340;s.line(lx,20,lx+43,20,color,4,'7 4' if i==1 else None);s.text(lx+51,26,lab[i],20)
  s.text(lx,425,(('Min M'+str(ix)+': ') if en else ('M'+str(ix)+'最低：'))+fmt(dr[ix],2),19,'start',True)
 s.text(550,460,'Month-end cumulative change (USD thousand)' if en else '月末累计变动（千美元）',20,'middle')
 s.save('robot-export-cash','en' if en else 'zh')
if __name__=='__main__':
 for en in (False,True):gp(en);inv(en);cash(en)
