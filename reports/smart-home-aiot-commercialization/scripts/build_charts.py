from chart_common import *
def xiaomi(en):
 s=SVG(1140,366,'Xiaomi company-reported ecosystem year-on-year growth' if en else '小米生态披露同比变化')
 rr=rows('xiaomi_ecosystem.csv');labels=['Connected IoT devices*','Users with 5+ connected devices*','Xiaomi Home MAU','Xiaomi AI Assistant MAU'] if en else ['IoT连接设备*','连接5件及以上设备用户*','米家月活用户','小爱同学月活用户']
 x0,x1=410,1035;xp=lambda v:x0+float(v)/20*(x1-x0)
 for v in range(0,21,5):
  x=xp(v);s.line(x,30,x,293,DARK if not v else GRID,1.5 if not v else 1);s.text(x,321,str(v),21,'middle')
 for i,r in enumerate(rr):
  y=56+i*63;v=D(r['yoy_reported_percent']);s.text(8,y+7,labels[i],20 if en else 22);s.rect(x0,y-16,xp(v)-x0,32,ACC if i<2 else LIGHT,value=v);s.text(xp(v)+9,y+7,fmt(v,1)+'%',21,'start',True)
 s.text(8,353,'* Definition updated in 2026 for the first two metrics.' if en else '* 前两项为企业2026年更新统计口径后的披露同比。',19)
 s.save('xiaomi-ecosystem','en' if en else 'zh')
def tuya(en):
 s=SVG(1170,470,'Tuya segment revenue and gross margins' if en else '涂鸦智能分业务收入及毛利率')
 rr=rows('tuya_business_mix.csv');legend(s,[(420,LIGHT,'2025Q3'),(620,ACC,'2026Q3')])
 labels=['PaaS','AI apps/other','Home/robot products'] if en else ['PaaS','AI应用及其他','智能家居及机器人']
 for j,(k1,k2,title,mx,ticks) in enumerate([('rev_2025q3_usd_million','rev_2026q3_usd_million','Revenue (USD million)' if en else '收入（百万美元）',80,[0,20,40,60,80]),('gm_2025q3_percent','gm_2026q3_percent','Gross margin (%)' if en else '毛利率（%）',100,[0,25,50,75,100])]):
  x0=75+j*585;x1=565+j*585;y0,y1=357,82;yp=lambda d:y0-float(d)/mx*(y0-y1)
  s.text((x0+x1)/2,57,title,22,'middle',True)
  for v in ticks:
   y=yp(v);s.line(x0,y,x1,y,DARK if not v else GRID,1.3 if not v else 1);s.text(x0-10,y+7,str(v),19,'end')
  for i,r in enumerate(rr):
   cx=x0+(i+.5)/3*(x1-x0);s.text(cx,390,labels[i],18,'middle')
   for p,k in enumerate([k1,k2]):
    v=D(r[k]);x=cx-52 if p==0 else cx+4;y=yp(v);s.rect(x,y,49,y0-y,LIGHT if p==0 else ACC,value=v);s.text(x+24.5,y-8,fmt(v,1),18,'middle',True)
 s.text(585,442,'Independent axis scales' if en else '两组纵轴刻度独立',20,'middle')
 s.save('tuya-business-mix','en' if en else 'zh')
def lifecycle(en):
 s=SVG(1190,520,'Author scenario: lifecycle total costs and saving' if en else '作者情景：生命周期成本与节约额')
 rr=rows('lifecycle_scenarios.csv');x0,x1=95,630;y0,y1=390,75;xp=lambda n:x0+float(n)/800000*(x1-x0);yp=lambda val:y0-float(val)/70000000*(y0-y1)
 s.text(355,28,'Total cost (RMB 10,000)' if en else '总成本（人民币万元）',22,'middle',True)
 for v in range(0,70000001,10000000):
  y=yp(v);s.line(x0,y,x1,y,DARK if not v else GRID,1.6 if not v else 1);s.text(x0-8,y+6,fmt(D(v)/10000),19,'end')
 for n in [100000,250000,500000,750000]:
  x=xp(n);s.text(x,422,str(n//1000),20,'middle')
 labels=['Separate versions','Shared version'] if en else ['独立版本','共用版本'];colors=['#8E7E66',ACC]
 for j,key in enumerate(['Separate','Shared']):
  dr=[r for r in rr if r['architecture']==key];pts=[(xp(D(r['retained_units'])),yp(D(r['lifetime_cost_rmb']))) for r in dr]
  s.s.append('<polyline points="'+ ' '.join(f'{x:.4f},{y:.4f}' for x,y in pts)+'" fill="none" stroke="'+colors[j]+'" stroke-width="4"'+ (' stroke-dasharray="7 5"' if j==0 else '')+'/>')
  for (x,y),r in zip(pts,dr):s.s.append(f'<circle cx="{x:.4f}" cy="{y:.4f}" r="5" fill="{colors[j]}" data-value="{r["lifetime_cost_rmb"]}"/>')
  lx=140+j*280;s.line(lx,51,lx+40,51,colors[j],4,'7 5' if j==0 else None);s.text(lx+47,57,labels[j],19)
 # crossover derived directly from the fixed and variable cost parameters
 a,b=rr[:2];cross=(D(a['total_fixed_rmb'])-D(b['total_fixed_rmb']))/(D(b['variable_rmb_each'])-D(a['variable_rmb_each']));x=xp(cross);y=yp(D(a['total_fixed_rmb'])+cross*D(a['variable_rmb_each']))
 s.line(x,y,x,y0,NEG,1.5,'4 5');s.s.append(f'<circle cx="{x:.4f}" cy="{y:.4f}" r="7" fill="white" stroke="{NEG}" stroke-width="2.7"/>')
 s.text(x+10,y-14,'507.895k' if en else '507.895千台',19,'start',True)
 # separate second panel shows cost difference rather than visually exaggerating the near-overlapping total-cost lines.
 xr0,xr1=744,1165;yr0,yr1=390,91;dy=lambda v:yr0-(float(v)+500000)/1500000*(yr0-yr1)
 s.text((xr0+xr1)/2,28,'Savings from shared version' if en else '共用版本节约额',21,'middle',True);s.text((xr0+xr1)/2,55,'RMB 10,000' if en else '人民币万元',19,'middle')
 for v in [-500000,0,500000,1000000]:
  y=dy(v);s.line(xr0,y,xr1,y,DARK if not v else GRID,1.4 if not v else 1);s.text(xr0-8,y+6,fmt(D(v)/10000),19,'end')
 sn=sorted({int(r['retained_units']) for r in rr})
 for i,n in enumerate(sn):
  vals={r['architecture']:D(r['lifetime_cost_rmb']) for r in rr if int(r['retained_units'])==n};v=vals['Separate']-vals['Shared'];x=xr0+(i+.5)/len(sn)*(xr1-xr0);y=dy(v);z=dy(0);s.rect(x-33,min(y,z),66,abs(y-z),ACC if v>=0 else NEG,value=v);s.text(x,y-8 if v>=0 else y-8,fmt(v/10000,1,True),20,'middle',True);s.text(x,422,str(n//1000),20,'middle')
 s.text(595,493,'Retained sold devices (thousand); independent vertical scales' if en else '保留售出台数（千台）；两组纵轴刻度独立',21,'middle')
 s.save('lifecycle-cost','en' if en else 'zh')
if __name__=='__main__':
 for en in (False,True):xiaomi(en);tuya(en);lifecycle(en)
