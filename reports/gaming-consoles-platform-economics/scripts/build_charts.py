from chart_common import *
def sales(en):
 s=SVG(1050,292,'Nintendo platform sales mix' if en else '任天堂平台销售收入构成')
 x0,x1=185,1000;yp=lambda v:x0+float(v)/100*(x1-x0);rr=rows('nintendo_sales_mix.csv')
 legend(s,[(245,LIGHT,'Hardware' if en else '硬件'),(650,'#A77470','Software' if en else '软件')])
 for v in range(0,101,20):
  x=yp(v);s.line(x,45,x,236,DARK if v==0 else GRID);s.text(x,263,f'{v}%',20,'middle')
 for i,r in enumerate(rr):
  y=100+i*92;h=D(r['hardware_share_percent']);w=D(r['software_share_percent']);s.text(x0-12,y+8,('Apr–Sep '+r['period'][:4]) if en else r['period'][:4]+'年4–9月',20,'end')
  s.rect(x0,y-20,yp(h)-x0,40,LIGHT,value=h);s.rect(yp(h),y-20,x1-yp(h),40,'#A77470',value=w);s.text((x0+yp(h))/2,y+8,fmt(h,1)+'%',22,'middle',True);s.text((yp(h)+x1)/2,y+8,fmt(w,1)+'%',22,'middle',True)
 s.save('nintendo-sales-mix','en' if en else 'zh')
def sony(en):
 s=SVG(1070,348,'Sony G&NS revenue changes by product group' if en else '索尼游戏与网络服务分项收入变化')
 rr=rows('sony_segment_revenue_change.csv');x0,x1=265,950;xp=lambda v:x0+(float(v)+20)/110*(x1-x0);z=xp(0)
 for v in [-20,0,20,40,60,80]:
  x=xp(v);s.line(x,20,x,296,DARK if v==0 else GRID,1.5 if v==0 else 1);s.text(x,323,fmt(D(v)),20,'middle')
 labels={'hardware':('硬件','Hardware'),'game_software_total':('游戏软件','Game software'),'network_services':('网络服务','Network services'),'others':('其他','Other')}
 for i,r in enumerate(rr):
  y=58+i*64;v=D(r['delta_JPY_billion']);x=xp(v);s.text(5,y+7,labels[r['category']][int(en)],22);s.rect(min(z,x),y-18,abs(x-z),36,NEG if v<0 else ACC,value=v);s.text(1062,y+7,fmt(v,1,True),21,'end',True)
 s.save('sony-segment-revenue-change','en' if en else 'zh')
def cohort(en):
 s=SVG(1090,430,'Author scenario: cumulative cohort contribution' if en else '作者情景：单批设备累计经营贡献')
 rr=rows('console_cohort_contribution.csv');x0,x1=105,905;y0,y1=368,57;xp=lambda m:x0+float(m)/24*(x1-x0);yp=lambda v:y0-(float(v)+12)/13.5*(y0-y1)
 for v in [-12,-10,-8,-6,-4,-2,0]:
  y=yp(v);s.line(x0,y,x1,y,DARK if v==0 else GRID,1.6 if v==0 else 1);s.text(x0-12,y+7,fmt(D(v)),20,'end')
 for m in [0,4,8,12,16,20,24]:s.text(xp(m),396,f'M{m}',20,'middle')
 labels=['Base','Higher manufacturing cost','Combined stress'] if en else ['基准','制造成本提高','组合压力']
 for j,(key,col) in enumerate(zip(['base_cumulative_USD','manufacturing_cumulative_USD','combined_stress_cumulative_USD'],[ACC,'#697F91',NEG])):
  vals=[D(r[key])/1000000 for r in rr];pts=[(xp(r['month']),yp(v)) for r,v in zip(rr,vals)];s.s.append('<polyline points="'+' '.join(f'{a:.4f},{b:.4f}' for a,b in pts)+f'" fill="none" stroke="{col}" stroke-width="3.6"'+(' stroke-dasharray="7 4"' if j==1 else '')+'/>')
  s.text(x1+10,pts[-1][1]+6,fmt(vals[-1],2,True),20,'start',True)
  xx=125+j*315;s.line(xx,20,xx+39,20,col,4,'7 4' if j==1 else None);s.text(xx+47,26,labels[j],20)
 s.text(500,424,'Month' if en else '月份',19,'middle')
 s.save('console-cohort-contribution','en' if en else 'zh')
if __name__=='__main__':
 for en in [False,True]:sales(en);sony(en);cohort(en)
