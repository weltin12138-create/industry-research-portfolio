from chart_common import *
def market(en):
 s=SVG(1000,420,'Global foldable shipments: estimated history and forecast' if en else '全球折叠屏手机出货：历史估计和预测')
 rr=rows('foldable_market.csv');x0,x1=100,960;y0,y1=350,60;xp=lambda i:x0+(i+.5)/len(rr)*(x1-x0);yp=lambda v:y0-float(v)/50*(y0-y1)
 for v in range(0,51,10):
  y=yp(v);s.line(x0,y,x1,y,DARK if not v else GRID,1.5 if not v else 1);s.text(x0-15,y+7,str(v),22,'end')
 s.rect(300,10,25,17,ACC);s.text(334,25,'Historical estimate' if en else '历史估计',20)
 s.rect(610,10,25,17,LIGHT);s.text(644,25,'Forecast' if en else '预测',20)
 for i,r in enumerate(rr):
  v=D(r['shipments_million']);x=xp(i);yy=yp(v)
  if i==0:s.rect(x-58,yy,116,y0-yy,ACC,value=v)
  else:
   s.s.append(f'<rect x="{x-58:.4f}" y="{yy:.4f}" width="116" height="{y0-yy:.4f}" fill="{LIGHT}" stroke="{ACC}" stroke-width="1.7" stroke-dasharray="5 4" data-value="{v}" data-type="forecast"/>')
  desc=('>'+fmt(v) if i==1 else fmt(v,1 if i==0 else 0));s.text(x,yy-9,desc,24,'middle',True);s.text(x,383,r['period'],22,'middle')
 s.save('foldable-market','en' if en else 'zh')
def repair(en):
 s=SVG(1120,450,'US Samsung inner display service prices' if en else '三星美国内屏维修服务公开价格')
 rr=rows('screen_repair.csv');x0,x1=340,1020;xp=lambda v:x0+float(v)/700*(x1-x0)
 legend(s,[(390,ACC,'Screen repair' if en else '内屏维修'),(725,LIGHT,'Module replacement' if en else '内屏模组更换')])
 for v in range(0,701,100):
  x=xp(v);s.line(x,45,x,402,DARK if not v else GRID,1.5 if not v else 1);s.text(x,432,str(v),20,'middle')
 for i,r in enumerate(rr):
  y=77+i*72;s.text(5,y+5,r['model'],22)
  for j,key in enumerate(['inner_screen_repair_usd','inner_module_replacement_usd']):
   v=D(r[key]);yc=y+(-23 if j==0 else 7);s.rect(x0,yc,xp(v)-x0,23,ACC if j==0 else LIGHT,value=v);s.text(xp(v)+9,yc+19,fmt(v),20,'start',True)
 s.save('screen-repair','en' if en else 'zh')
def yieldplot(en):
 s=SVG(1170,508,'Author scenarios: independent yield, process cost and contribution axes' if en else '作者情景：良率、工艺成本与批次贡献')
 rr=rows('yield_scenarios.csv');labels=['Ramp-up','Base','Mature'] if en else ['爬坡','基准','成熟'];colors=[LIGHT,ACC,DARK]
 panels=[('Cumulative yield (%)' if en else '累计良率（%）','cumulative_yield',D(0),D(100),[0,25,50,75,100],D(100),2),
 ('Process cost (RMB/unit)' if en else '单位工艺成本（元/台）','process_cost_per_good',D(0),D(6000),[0,1500,3000,4500,6000],D(1),2),
 ('Batch contribution' if en else '扣固定后的批次经营贡献','contribution_rmb_10000',D(-4000),D(6000),[-4000,-2000,0,2000,4000,6000],D(1),2)]
 for pi,(title,key,mn,mx,ticks,scale,dec) in enumerate(panels):
  x0=pi*390+86;x1=pi*390+375;y0,y1=390,78;yp=lambda v:y0-float((D(v)-mn)/(mx-mn))*(y0-y1)
  s.text((x0+x1)/2,24,title,19,'middle',True)
  if pi==2:s.text((x0+x1)/2,48,'RMB 10,000' if en else '人民币万元',18,'middle')
  for t in ticks:
   y=yp(t);s.line(x0,y,x1,y,DARK if t==0 else GRID,1.5 if t==0 else 1);s.text(x0-8,y+6,fmt(D(t)),17,'end')
  for i,r in enumerate(rr):
   v=D(r[key])*scale;x=x0+(i+.5)/3*(x1-x0);y=yp(v);z=yp(0)
   s.rect(x-30,min(y,z),60,abs(y-z),NEG if v<0 else colors[i],value=v)
   s.text(x,y-8 if v>=0 else y+19,fmt(v,dec),18,'middle',True)
   s.text(x,423,labels[i],18,'middle')
 s.text(585,479,'Independent scales for the three indicators' if en else '三个指标刻度独立',19,'middle')
 s.save('yield-profit','en' if en else 'zh')
if __name__=='__main__':
 for en in (False,True):market(en);repair(en);yieldplot(en)
