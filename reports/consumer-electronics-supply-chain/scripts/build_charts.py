from chart_common import *
names={'Luxshare':('立讯精密','Luxshare'),'Goertek':('歌尔股份','Goertek'),'Lens Technology':('蓝思科技','Lens Technology')}
def conc(en):
 s=SVG(1170,415,'FY2025 customer and supplier concentration' if en else '2025年度客户与供应商集中度')
 rr=rows('concentration.csv');colors=['#93A6A0',ACC,'#D5BF9E','#9D7B50'];labels=['Top 1 customer','Top 5 customers','Top 1 supplier','Top 5 suppliers'] if en else ['第一大客户','前五大客户','第一大供应商','前五大供应商']
 for j,(col,lab) in enumerate(zip(colors,labels)):legend(s,[(30+j*284,col,lab)])
 x0,x1=110,1145;y0,y1=355,62;yp=lambda v:y0-float(v)/100*(y0-y1)
 for v in range(0,101,20):
  y=yp(v);s.line(x0,y,x1,y,DARK if v==0 else GRID,1.5 if v==0 else 1);s.text(x0-9,y+7,str(v)+'%',20,'end')
 for i,r in enumerate(rr):
  cx=x0+(i+.5)/3*(x1-x0);s.text(cx,389,names[r['company']][int(en)],22,'middle')
  for j,k in enumerate(['top1_customer_pct','top5_customer_pct','top1_supplier_pct','top5_supplier_pct']):
   v=D(r[k]);x=cx-134+j*68;y=yp(v);s.rect(x,y,60,y0-y,colors[j],value=v);s.text(x+30,y-8,fmt(v,1),18,'middle',True)
 s.save('concentration','en' if en else 'zh')
def ocf(en):
 s=SVG(1150,440,'Operating cash flows and payments for long-lived assets' if en else '经营活动现金净额与购建长期资产现金支出')
 rr=rows('cash_capex.csv');legend(s,[(270,LIGHT,'9M 2025' if en else '2025年前三季'),(610,ACC,'9M 2026' if en else '2026年前三季')])
 for j,(k,t) in enumerate([('ocf','Operating cash flow' if en else '经营活动现金净额'),('longlived_asset_cash','Payments for long-lived assets' if en else '购建长期资产支付现金')]):
  x0=95+j*560;x1=x0+460;y0,y1=355,73;yp=lambda v:y0-(float(v)+8)/24*(y0-y1);z=yp(0);s.text((x0+x1)/2,53,t,22,'middle',True)
  for v in [-8,-4,0,4,8,12,16]:
   y=yp(v);s.line(x0,y,x1,y,DARK if v==0 else GRID,1.6 if v==0 else 1);s.text(x0-8,y+6,fmt(D(v)),19,'end')
  for i,r in enumerate(rr):
   cx=x0+(i+.5)/3*(x1-x0);lab=names[r['company']][int(en)];lab='Lens Tech.' if lab=='Lens Technology' else lab;s.text(cx,388,lab,20,'middle')
   for l,year in enumerate(['2025','2026']):
    v=D(r[f'{k}_{year}_9m_rmb'])/1000000000;x=cx-53+l*56;y=yp(v);s.rect(x,min(z,y),50,abs(z-y),NEG if v<0 else (ACC if l else LIGHT),value=v);s.text(x+25,y-7 if v>=0 else y+20,fmt(v,2),18,'middle',True)
 s.text(575,424,'Same scale: RMB billion' if en else '两面板同刻度：人民币十亿元',20,'middle')
 s.save('cash-capex','en' if en else 'zh')
def cash(en):
 s=SVG(1130,475,'Author scenario: month-end cumulative cash' if en else '作者情景：月末累计现金')
 r=rows('scenario_monthly.csv');x0,x1=105,930;y0,y1=365,58;xp=lambda m:x0+float(m)/42*(x1-x0);yp=lambda v:y0-(float(v)+32)/35*(y0-y1)
 for v in [-30,-25,-20,-15,-10,-5,0]:
  y=yp(v);s.line(x0,y,x1,y,DARK if v==0 else GRID,1.6 if v==0 else 1);s.text(x0-8,y+7,fmt(D(v)),20,'end')
 for m in [0,6,12,18,24,30,36,42]:s.text(xp(m),393,f'M{m}',20,'middle')
 labs=['Base','Collect after 5 months','10% annual price decline'] if en else ['基准','领用后5个月回款','每年降价10%']
 for i,(key,col) in enumerate(zip(['baseline','delayed_5m','price_10pct'],[ACC,'#697F91',NEG])):
  rr=[q for q in r if q['scenario']==key];vals=[D(q['cumulative_cash_rmb'])/1000000 for q in rr];pts=[(xp(q['month']),yp(v)) for q,v in zip(rr,vals)];s.s.append('<polyline points="'+' '.join(f'{a:.4f},{b:.4f}' for a,b in pts)+f'" fill="none" stroke="{col}" stroke-width="3.6"'+(' stroke-dasharray="7 4"' if i==1 else '')+'/>')
  ix=min(range(len(vals)),key=vals.__getitem__);x,y=pts[ix];s.s.append(f'<circle cx="{x:.4f}" cy="{y:.4f}" r="6" fill="white" stroke="{col}" stroke-width="2"/>')
  first=next((j for j,v in enumerate(vals) if v>=0),None);xx=110+i*335;s.line(xx,20,xx+38,20,col,4,'7 4' if i==1 else None);s.text(xx+45,26,labs[i],19)
  s.text(xx,427,(f'M{ix} min: ' if en else f'M{ix}最低：')+fmt(vals[ix],2),18,'start',True)
  s.text(xx,450,('First nonnegative: ' if en else '首次非负：')+(f'M{first}' if first is not None else ('Not reached' if en else '未达到')),18)
  if i!=1:s.text(x1+10,pts[-1][1]+8,fmt(vals[-1],2,True),19,'start',True)
 s.save('cash-scenarios','en' if en else 'zh')
if __name__=='__main__':
 for en in [False,True]:conc(en);ocf(en);cash(en)
