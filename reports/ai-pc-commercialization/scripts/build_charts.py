from chart_common import *
def pc(en):
 data=[r for r in rows('pc_shipments.csv') if r['vendor'] in ('Lenovo','HP','Dell','Apple','ASUS','Acer')]
 assert len(data)==6
 s=SVG(1080,530,'Six PC vendors: Q3 2025 and Q3 2026 sell-in shipments' if en else '六家主要PC厂商三季度渠道出货')
 legend(s,[(220,LIGHT,'Q3 2025' if en else '2025Q3'),(520,ACC,'Q3 2026' if en else '2026Q3')])
 x0=165;x1=890;scale=lambda v:x0+float(v)*(x1-x0)/20000
 for k in range(0,20001,5000):
  x=scale(k);s.line(x,45,x,480,DARK if not k else GRID,1.5 if not k else 1);s.text(x,508,f'{k:,}',20,'middle')
 for i,row in enumerate(data):
  y=67+i*71;s.text(10,y+16,row['vendor'],24)
  for j,k in enumerate(('q3_2025_thousand','q3_2026_thousand')):
   v=D(row[k]);yy=y+j*26;s.rect(x0,yy-13,scale(v)-x0,22,LIGHT if j==0 else ACC,value=v);s.text(scale(v)+9,yy+5,fmt(v),20,'start',True)
 s.save('pc-shipments','en' if en else 'zh')
def lenovo(en):
 data=rows('lenovo_mix.csv');s=SVG(1120,405,'Lenovo AI PCs and premium PCs: separate volumes and mix' if en else '联想AI PC及高端PC：出货量与各自占比')
 legend(s,[(315,LIGHT,'FY25/26 Q2' if en else '2025/26财年Q2'),(625,ACC,'FY26/27 Q2' if en else '2026/27财年Q2')])
 for a,(x0,x1,lim,metric,title) in enumerate([(97,531,10,'units_m','Volume (million units)' if en else '出货量（百万台）'),(644,1091,70,'mix_pct','Share of Lenovo PCs (%)' if en else '联想PC出货量占比（%）')]):
  s.text((x0+x1)/2,55,title,21,'middle',True);yt=78;yb=325;Y=lambda v:yb-(yb-yt)*float(v)/lim
  ticks=(0,2,4,6,8,10) if a==0 else (0,10,20,30,40,50,60,70)
  for k in ticks:
   y=Y(k);s.line(x0,y,x1,y,DARK if k==0 else GRID,1.5 if k==0 else 1);s.text(x0-9,y+6,f'{k}'+('%' if a else ''),18,'end')
  for i,row in enumerate(data):
   cx=x0+(x1-x0)*(i+.5)/2
   for j,period in enumerate(('q2_fy25_26','q2_fy26_27')):
    v=D(row[period+'_'+metric]);x=cx+(-55 if j==0 else 6);y=Y(v);s.rect(x,y,50,yb-y,LIGHT if j==0 else ACC,value=v);s.text(x+25,y-8,fmt(v,1)+('%' if a else ''),20,'middle',True)
   cat=row['category'] if en or row['category']=='AI PC' else '高端PC';s.text(cx,yb+31,cat,22,'middle')
 s.save('lenovo-mix','en' if en else 'zh')
def tco(en):
 data=[r for r in rows('inference_tco.csv') if r['scenario']=='Daily frequency']
 assert len(data)==6
 s=SVG(1160,435,'Author scenario: three-year cost of all-cloud and hybrid inference' if en else '作者情景：全云和混合推理三年成本')
 legend(s,[(345,LIGHT,'All-cloud' if en else '全云'),(670,ACC,'Hybrid' if en else '混合')]);s.text(10,25,'Separate y-axis scales' if en else '两组纵轴刻度独立',20)
 for a,(name,x0,x1,lim,ticks) in enumerate([('GPT-6 Luna',94,552,350,(0,100,200,300)),('GPT-6.1 Terra',687,1135,1600,(0,400,800,1200,1600))]):
  entries=sorted([r for r in data if r['api_model']==name],key=lambda r:int(r['daily_tasks']))
  assert [int(r['daily_tasks']) for r in entries]==[10,100,300]
  yt=79;yb=350;Y=lambda v:yb-(yb-yt)*float(v)/lim
  s.text((x0+x1)/2,55,name,22,'middle',True)
  for k in ticks:
   y=Y(k);s.line(x0,y,x1,y,DARK if k==0 else GRID,1.5 if k==0 else 1);s.text(x0-9,y+6,f'{k:,}',19,'end')
  for i,row in enumerate(entries):
   cx=x0+(x1-x0)*(i+.5)/3
   for j,key in enumerate(('cloud_total_usd','hybrid_total_usd')):
    v=D(row[key]);x=cx+(-56 if j==0 else 4);y=Y(v);s.rect(x,y,50,yb-y,LIGHT if j==0 else ACC,value=v)
    s.text(x+25,y-8,fmt(v,2).rstrip('0').rstrip('.'),18,'middle',True)
   s.text(cx,yb+30,row['daily_tasks'],21,'middle')
 s.text(580,420,'Qualified tasks per workday' if en else '每工作日达标任务数',22,'middle')
 s.save('inference-tco','en' if en else 'zh')
if __name__=='__main__':
 for en in (False,True):pc(en);lenovo(en);tco(en)
