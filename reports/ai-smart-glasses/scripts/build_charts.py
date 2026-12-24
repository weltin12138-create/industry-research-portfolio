from chart_common import *
def el(en):
 s=SVG(1050,385,'EssilorLuxottica Wearables revenue' if en else '依视路陆逊梯卡可穿戴产品收入')
 data=[r for r in rows('evidence.csv') if r['source_id']=='S14' and r['metric']=='Wearables收入' and r['period'] in [f'{y}Q{i}' for y in [2025,2026] for i in range(1,5)]]
 assert len(data)==7
 x0,x1=100,1025;y0,y1=325,35
 y=lambda v:y0-float(v)/1200*(y0-y1)
 for v in range(0,1201,300):
  t=y(v);s.line(x0,t,x1,t,DARK if not v else GRID,1.6 if not v else 1);s.text(x0-14,t+7,f'{v:,}',21,'end')
 for i,r in enumerate(data):
  cx=x0+(i+.5)*(x1-x0)/len(data);v=D(r['value']);t=y(v);s.rect(cx-46,t,92,y0-t,LIGHT if r['period'].startswith('2025') else ACC,value=v);s.text(cx,t-9,fmt(v),21,'middle',True);s.text(cx,356,r['period'],20,'middle')
 s.save('el-wearables-revenue','en' if en else 'zh')
def active(en):
 s=SVG(1100,430,'Author scenario: active-user retention' if en else '作者情景：有效活跃用户留存')
 data=rows('model_monthly.csv');x0,x1=100,950;y0,y1=356,55;xp=lambda i:x0+(i-1)/11*(x1-x0);yp=lambda t:y0-float(t)/1000*(y0-y1)
 for v in range(0,1001,200):
  y=yp(v);s.line(x0,y,x1,y,DARK if v==0 else GRID,1.5 if not v else 1);s.text(x0-15,y+7,f'{v:,}',21,'end')
 for i in range(1,13):s.text(xp(i),390,str(i),20,'middle')
 labels=['Base','Higher activity'] if en else ['基准','较高活跃']
 for j,(key,color) in enumerate([('base','#73859A'),('active_unpaid',ACC)]):
  rr=[r for r in data if r['scenario_id']==key];assert len(rr)==12
  pts=[(xp(int(r['month'])),yp(D(r['expected_active_users']))) for r in rr]
  s.s.append('<polyline points="'+ ' '.join(f'{x:.4f},{y:.4f}' for x,y in pts)+'" fill="none" stroke="'+color+'" stroke-width="4"/>')
  for (x,y),r in zip(pts,rr):s.s.append(f'<circle cx="{x:.4f}" cy="{y:.4f}" r="5" fill="{color}" data-value="{r["expected_active_users"]}"/>')
  s.text(x1+9,pts[-1][1]+7,fmt(D(rr[-1]['expected_active_users']),2),20,'start',True)
  xx=330+j*340;s.line(xx,20,xx+44,20,color,4);s.text(xx+55,26,labels[j],20)
 s.text((x0+x1)/2,422,'Month' if en else '月份',20,'middle')
 s.save('cohort-active','en' if en else 'zh')
def profit(en):
 s=SVG(1130,450,'Author scenario: contribution per initial order' if en else '作者情景：每笔初始订单贡献')
 rr=rows('model_scenarios.csv');x0,x1=420,1000;y0,y1=65,390;xp=lambda d:x0+float(d)/120*(x1-x0)
 for v in (0,20,40,60,80,100,120):
  x=xp(v);s.line(x,46,x,y1,DARK if not v else GRID,1.6 if not v else 1);s.text(x,418,str(v),20,'middle')
 x=xp(100);s.line(x,39,x,y1,NEG,1.9,'6 6');s.text(x,27,'Fixed-cost threshold: 100' if en else '固定投入分摊持平线：100',19,'middle')
 label_en=['Base','Discount and higher returns','Higher activity, same paid share','Higher activity and paid share','Higher cloud cost']
 for i,r in enumerate(rr):
  y=y0+i*70;v=D(r['pre_fixed_per_initial_order_usd']);label=label_en[i] if en else r['scenario_zh'];s.text(8,y+7,label,21 if en else 22)
  s.rect(x0,y-19,xp(v)-x0,38,ACC if v>=100 else LIGHT,value=v);s.text(1118,y+7,fmt(v,2),21,'end',True)
 s.save('cohort-profit','en' if en else 'zh')
if __name__=='__main__':
 for en in (False,True):el(en);active(en);profit(en)
