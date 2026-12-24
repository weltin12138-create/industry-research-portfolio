from chart_common import *
def xiaomi(en):
 data=rows('chart_xiaomi_bridge.csv')
 title='Xiaomi smartphone revenue bridge, Q3 2025 to Q3 2026' if en else '小米手机收入累计变动，2025年三季度至2026年三季度'
 labels=['Q3 2025 revenue','Shipment volume change','ASP and mix change','Disclosure rounding residual','Q3 2026 revenue'] if en else ['2025Q3收入','出货量变动','平均售价及产品组合变动','披露舍入余项','2026Q3收入']
 s=SVG(1120,430,title);x0=310;x1=835;scale=lambda v:x0+float(v)*(x1-x0)/50000
 s.text(980,26,'Change' if en else '每项变动',20,'end',True);s.text(1106,26,'Cumulative' if en else '累计金额',20,'end',True)
 for k in range(0,50001,10000):
  x=scale(k);s.line(x,42,x,378,DARK if k==0 else GRID,1.5 if k==0 else 1);s.text(x,406,f'{k:,}',19,'middle')
 for i,(label,row) in enumerate(zip(labels,data)):
  y=75+70*i;v=D(row['value_rmb_million']);cum=D(row['cumulative_rmb_million']);s.text(9,y+7,label,20 if en else 21)
  if row['type']=='total':
   s.rect(x0,y-16,scale(cum)-x0,32,DARK,value=v,cumulative=cum);s.text(980,y+7,'—',20,'end')
  else:
   a=scale(cum-v);b=scale(cum);s.arrow(a,y,b,ACC if v>=0 else NEG,value=v,cumulative=cum);s.text(980,y+7,fmt(v,2,True),21,'end',True)
  s.text(1106,y+7,fmt(cum,2),21,'end',True)
  if i<len(data)-1:s.line(scale(cum),y+17,scale(cum),y+53,'#8193A2',1,'4 5')
 s.save('xiaomi-phone-revenue-bridge','en' if en else 'zh')
def samsung(en):
 data=rows('chart_samsung_profit.csv');s=SVG(980,380,'Samsung MX and Networks operating profit' if en else '三星MX与网络业务营业利润')
 y=lambda x:48+(D('4')-D(str(x)))*D(52);x0=105;x1=927
 for v in (-1,0,1,2,3,4):
  yy=float(y(v));s.line(x0,yy,x1,yy,DARK if v==0 else GRID,1.7 if v==0 else 1);s.text(x0-12,yy+7,str(v).replace('-','−'),20,'end')
 for i,row in enumerate(data):
  v=D(row['mx_nw_operating_profit_trillion_krw']);cx=x0+(x1-x0)*(i+.5)/3;zero=float(y(0));yy=float(y(v));s.rect(cx-50,min(yy,zero),100,abs(yy-zero),ACC if v>=0 else NEG,value=v)
  s.text(cx,yy-10 if v>=0 else yy+26,fmt(v,1,True),23,'middle',True);s.text(cx,355,row['period'],23,'middle')
 s.save('samsung-mx-operating-profit','en' if en else 'zh')
def premium(en):
 data=rows('chart_premium_scenarios.csv')
 title='Author scenarios: annual project contribution after fixed costs' if en else '作者情景：年度项目扣固定成本后贡献'
 labels=['Direct sales 20%','Direct sales 40% (base)','Direct sales 60%','Unit mfg. cost +RMB 300','Direct price cut: RMB 226 incl. tax'] if en else ['直销占比20%','直销占比40%（基准）','直销占比60%','每台制造成本增加300元','直销追加含税减价226元']
 s=SVG(1120,390,title);x0=350;x1=986;scale=lambda v:x0+(float(v)+600)*(x1-x0)/2400;zero=scale(0)
 for k in (-500,0,500,1000,1500):
  x=scale(k);s.line(x,36,x,340,DARK if k==0 else GRID,1.7 if k==0 else 1);s.text(x,365,str(k).replace('-','−') if abs(k)<1000 else f'{k:,}',20,'middle')
 for i,(row,label) in enumerate(zip(data,labels)):
  y=59+i*61;v=D(row['annual_project_contribution_rmb_wanyuan']);x=scale(v);s.text(9,y+7,label,20 if en else 23);s.rect(min(x,zero),y-16,abs(x-zero),32,ACC if v>=0 else NEG,value=v)
  s.text(1105,y+7,fmt(v,2,True),23,'end',True)
 s.save('premium-channel-contribution','en' if en else 'zh')
if __name__=='__main__':
 for en in (False,True):xiaomi(en);samsung(en);premium(en)
