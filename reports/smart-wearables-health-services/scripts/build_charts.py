from chart_common import *
def growth(en):
 s=SVG(1000,358,'2026Q3 wearables category shipment growth' if en else '2026Q3三类可穿戴设备出货同比')
 data=rows('wearable_category_growth.csv');x0,x1=260,919;xp=lambda v:x0+(float(v)+10)/80*(x1-x0);zero=xp(0)
 for v in range(-10,71,10):
  x=xp(v);s.line(x,38,x,300,DARK if not v else GRID,1.6 if v==0 else 1);s.text(x,333,str(v).replace('-','−'),20,'middle')
 for i,r in enumerate(data):
  v=D(r['yoy_percent']);y=80+i*83;x=xp(v);s.rect(min(x,zero),y-22,abs(x-zero),44,ACC if v>=0 else NEG,value=v);s.text(8,y+7,r['category_en' if en else 'category_zh'],22);s.text(x+10 if v>=0 else x-9,y+7,fmt(v,1,True)+'%',21,'start' if v>=0 else 'end',True)
 s.save('wearable-category-growth','en' if en else 'zh')
def bridge(en):
 s=SVG(1170,450,'Zepp operating result bridge' if en else 'Zepp营业利润变动桥')
 data=rows('zepp_operating_bridge.csv');x0,x1=335,855;xp=lambda d:x0+(float(d)+12500)/12500*(x1-x0)
 s.text(1010,28,'Change' if en else '每项变动',20,'end',True);s.text(1156,28,'Cumulative' if en else '累计金额',20,'end',True)
 for v in [-12500,-10000,-7500,-5000,-2500,0]:
  x=xp(v);s.line(x,44,x,388,DARK if v==0 else GRID,1.5 if v==0 else 1);s.text(x,417,fmt(D(v)),19,'middle')
 for i,r in enumerate(data):
  y=72+i*59;v=D(r['amount_USD_thousand']);cum=D(r['cumulative_USD_thousand']);s.text(7,y+7,r['label_en' if en else 'label_zh'],19 if en else 21)
  if r['kind']=='total':s.rect(min(xp(cum),xp(0)),y-16,abs(xp(cum)-xp(0)),32,DARK,value=v,cumulative=cum);s.text(1010,y+7,'—',20,'end')
  else:s.arrow(xp(cum-v),y,xp(cum),ACC if v>=0 else NEG,32,value=v,cumulative=cum);s.text(1010,y+7,fmt(v,0,True),21,'end',True)
  s.text(1156,y+7,fmt(cum),21,'end',True)
  if i<len(data)-1:s.line(xp(cum),y+17,xp(cum),y+43,'#8193A2',1,'4 4')
 s.save('zepp-operating-bridge','en' if en else 'zh')
def retention(en):
 s=SVG(1120,432,'Author scenarios: paid subscriber retention by cohort month' if en else '作者情景：单批付费会员月度留存')
 data=rows('cohort_monthly.csv');x0,x1=110,950;y0,y1=356,50;xp=lambda m:x0+(m-2)/22*(x1-x0);yp=lambda v:y0-float(v)/22000*(y0-y1)
 for v in range(0,20001,5000):
  y=yp(v);s.line(x0,y,x1,y,DARK if not v else GRID,1.5 if v==0 else 1);s.text(x0-13,y+7,fmt(D(v)),20,'end')
 for m in [2,6,10,14,18,22,24]:s.text(xp(m),386,str(m),21,'middle')
 for j,(r,color) in enumerate([('0.9','#85929C'),('0.95',ACC),('0.97','#A67545')]):
  rr=[x for x in data if x['monthly_retention']==r and int(x['month'])>=2];assert len(rr)==23
  pts=[(xp(int(x['month'])),yp(D(x['expected_paid_members']))) for x in rr]
  s.s.append('<polyline points="'+ ' '.join(f'{x:.4f},{y:.4f}' for x,y in pts)+'" fill="none" stroke="'+color+'" stroke-width="3.7"/>')
  for (x,y),row in zip(pts,rr):s.s.append(f'<circle cx="{x:.4f}" cy="{y:.4f}" r="3.2" fill="{color}" data-value="{row["expected_paid_members"]}"/>')
  s.text(x1+11,pts[-1][1]+7,fmt(D(rr[-1]['expected_paid_members'])),21,'start',True)
  lx=260+j*250;s.line(lx,19,lx+40,19,color,4);s.text(lx+49,26,f'{D(r)*100:.0f}%'+(' retention' if en else '月留存'),21)
 s.text((x0+x1)/2,423,'Month' if en else '月份',20,'middle')
 s.save('wearable-cohort-retention','en' if en else 'zh')
if __name__=='__main__':
 for en in (False,True):growth(en);bridge(en);retention(en)
