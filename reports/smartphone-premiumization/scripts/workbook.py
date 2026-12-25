"""Reproduce the smartphone research channel economics and revenue-change bridge."""
from workbook_common import *
ROOT=Path(__file__).resolve().parents[1]
def channel(b):
 rs=records(ROOT/'data/scenarios.csv');lookup={(r['scenario_id'],r['channel'],r['metric']):r for r in rs}
 val=lambda s,ch,k:D(lookup[s,ch,k]['value'])
 inp=b.sheet('渠道模型输入',['情景','渠道','参数','可编辑输入','单位'],[23,21,36,25,30])
 refs={};idx=1
 for r in rs:
  if r['assumption_type']!='作者假设':continue
  key=(r['scenario_id'],r['channel'],r['metric']);refs[key]=f"'渠道模型输入'!$D${idx+1}"
  inp.write_row(idx,0,[r['scenario_id'],r['channel'],r['metric']],b.wrap);b.put(inp,idx,3,D(r['value']),b.input);inp.write(idx,4,r['unit'],b.wrap);idx+=1
 ref=lambda ch,k:refs['input',ch,k]
 I=lambda ch,k:val('input',ch,k)
 sa=b.sheet('每台渠道贡献',['指标（人民币元/保留台）','直营渠道','经销渠道'],[43,27,27])
 rev=[I('common','含税成交价')/(1+I('common','税率')),I('dealer','不含税发票')-I('dealer','价格返利')]
 manufacture=I('common','制造成本')
 loss=[I(ch,'每次退货净损失')*I(ch,'退货率')/(1-I(ch,'退货率')) for ch in ('direct','dealer')]
 warranty=I('common','保修率')*I('common','单次保修成本')
 vals=[[rev[0],rev[1]],[manufacture,manufacture],[I('direct','配送'),I('dealer','配送')],[I('direct','支付获客'),I('dealer','联合营销')],[loss[0],loss[1]],[warranty,warranty]]
 formulas=[['='+ref('common','含税成交价')+'/(1+'+ref('common','税率')+')','='+ref('dealer','不含税发票')+'-'+ref('dealer','价格返利')],
 ['='+ref('common','制造成本')]*2,['='+ref('direct','配送'),'='+ref('dealer','配送')],['='+ref('direct','支付获客'),'='+ref('dealer','联合营销')],
 ['='+ref(ch,'每次退货净损失')+'*'+ref(ch,'退货率')+'/(1-'+ref(ch,'退货率')+')' for ch in ('direct','dealer')],
 ['='+ref('common','保修率')+'*'+ref('common','单次保修成本')]*2]
 unit=[rev[j]-sum(vals[k][j] for k in range(1,6)) for j in (0,1)]
 vals.append(unit);formulas.append(['=B2-SUM(B3:B7)','=C2-SUM(C3:C7)'])
 metrics=['品牌净结算收入','制造成本','配送','直营支付获客/经销联合营销','每保留台退货净损失','每保留台期望保修成本','单位贡献']
 for i,metric in enumerate(metrics,1):
  sa.write(i,0,metric,b.wrap)
  for j,ch in enumerate(('direct','dealer'),1):
   v=vals[i-1][j-1];b.formula(sa,i,j,formulas[i-1][j-1],v)
   if ('unit',ch,metric) in lookup:b.addcheck('每台渠道贡献',ch,metric,val('unit',ch,metric),v,f"'每台渠道贡献'!{xl_col_to_name(j)}{i+1}")
 sc=b.sheet('年度渠道敏感性',['情景','直销占比','制造成本增量(元/台)','直营不含税减价增量(元/台)','直营单位贡献','经销单位贡献','加权贡献','共同及渠道固定费(元)','年度保留销量','年度扣固定贡献(元)','保本保留销量(台)','年度扣固定贡献(万元)'],[25,19,26,29,22,22,22,27,21,27,24,26])
 fixed=sum(I('common',k) for k in ('共同固定费','直营渠道固定费','经销渠道固定费'));volume=I('common','年度保留销量')
 chart={r['scenario']:D(r['annual_project_contribution_rmb_wanyuan']) for r in records(ROOT/'data/chart_premium_scenarios.csv')}
 for i,(sid,chartid) in enumerate([('direct20','direct20'),('base','direct40'),('direct60','direct60'),('cost300','unit_cost_plus_300'),('promo226','direct_price_cut_226_tax_incl')],1):
  row=i+1;q=val(sid,'mixed','直销占比');inc=val(sid,'mixed','制造成本增量');cut=val(sid,'mixed','直销不含税减价增量')
  ud=unit[0]-inc-cut;uw=unit[1]-inc;weighted=ud*q+uw*(1-q);profit=weighted*volume-fixed;be=ceil(fixed/weighted);p10=(profit/10000).quantize(D('.01'))
  sc.write(i,0,sid,b.wrap)
  for j,(k,v) in enumerate([('直销占比',q),('制造成本增量',inc),('直销不含税减价增量',cut)],1):b.formula(sc,i,j,'='+refs[sid,'mixed',k],v)
  f=[f"='每台渠道贡献'!B8-C{row}-D{row}",f"='每台渠道贡献'!C8-C{row}",f'=E{row}*B{row}+F{row}*(1-B{row})','='+'+'.join(ref('common',k) for k in ('共同固定费','直营渠道固定费','经销渠道固定费')),'='+ref('common','年度保留销量'),f'=G{row}*I{row}-H{row}',f'=IF(G{row}>0,ROUNDUP(H{row}/G{row},0),"")',f'=ROUND(J{row}/10000,2)']
  for j,(form,v) in enumerate(zip(f,[ud,uw,weighted,fixed,volume,profit,be,p10]),4):b.formula(sc,i,j,form,v)
  for j,k,v in [(6,'加权贡献',weighted),(9,'扣固定年度贡献',profit),(10,'保本保留销量',be)]:
   b.addcheck('年度渠道敏感性',sid,k,val(sid,'mixed',k),v,f"'年度渠道敏感性'!{xl_col_to_name(j)}{row}")
  b.addcheck('图表敏感性',sid,'图示万元',chart[chartid],p10,f"'年度渠道敏感性'!L{row}")
def bridge(b):
 rs=records(ROOT/'data/chart_xiaomi_bridge.csv')
 R=lambda i,k:b.ref('chart_xiaomi_bridge',i,k)
 s=b.sheet('小米收入量价桥复算',['原披露/复算项目','2025Q3','2026Q3','单位'],[35,25,25,30])
 q0=D(rs[1]['q3_2025']);q1=D(rs[1]['q3_2026']);p0=D(rs[2]['q3_2025']);p1=D(rs[2]['q3_2026']);r0=D(rs[0]['cumulative_rmb_million']);r1=D(rs[4]['cumulative_rmb_million'])
 for i,(metric,unit,values,fs) in enumerate([('披露收入','人民币百万元',[r0,r1],['='+R(0,'cumulative_rmb_million'),'='+R(4,'cumulative_rmb_million')]),('出货量','百万部',[q0,q1],['='+R(1,'q3_2025'),'='+R(1,'q3_2026')]),('平均售价','元/部',[p0,p1],['='+R(2,'q3_2025'),'='+R(2,'q3_2026')])],1):
  s.write(i,0,metric,b.wrap);s.write(i,3,unit,b.wrap)
  for j in (0,1):b.formula(s,i,j+1,fs[j],values[j])
 s.write_row(5,0,['项目','变动（人民币百万元）','累计（人民币百万元）'],b.head)
 steps=[r0,(q1-q0)*p0,q1*(p1-p0),r1-r0-(q1-q0)*p0-q1*(p1-p0),r1]
 cumul=[r0,r0+steps[1],r0+steps[1]+steps[2],r1,r1]
 ff=[('=B2','=B2'),('=(C3-B3)*B4','=C7+B8'),('=C3*(C4-B4)','=C8+B9'),('=C2-C9','=C9+B10'),('=C2','=C2')]
 for i,(r,v,cu,fs) in enumerate(zip(rs,steps,cumul,ff),6):
  s.write(i,0,r['item'],b.wrap);b.formula(s,i,1,fs[0],v);b.formula(s,i,2,fs[1],cu)
  b.addcheck('小米收入量价桥',r['item'],'变动百万元',D(r['value_rmb_million']),v,f"'小米收入量价桥复算'!B{i+1}")
  b.addcheck('小米收入量价桥',r['item'],'累计百万元',D(r['cumulative_rmb_million']),cu,f"'小米收入量价桥复算'!C{i+1}")
def do():
 evidence_map(ROOT)
 out=ROOT/'output'/'smartphone_premiumization_evidence.xlsx';b=Book(ROOT,out,'智能手机高端化研究 / Smartphone premiumization')
 guide=[('数据截至','2026 年 12 月'),('公开证据与情景','公司披露、统计、公开报价和作者情景分别列示。'),('小米量价桥','出货量百万部×ASP元/部=人民币百万元；余项为原报披露与近似分解差，不代表独立经营原因。'),('三星业务口径','MX与NW合计营业利润，不作为智能手机单独营业利润。'),('模型假设','渠道模型输入为黄色可编辑，绿色为公式；同一保留台销量下按各渠道品牌净额收入扣变动成本，年度累计扣共享及渠道固定费用。'),('退货与售后','退货事件损失按保留销量归一：每次净损失×退货率/(1−退货率)；期望保修费为发生率×单次保修成本。'),('可复算说明','作者情景并非公司实绩、零售价格也非实际成交。CSV复算对照为公式与已发布数值验证。')]
 for i,(k,v) in enumerate(guide,1):b.guide.write(i,0,k,b.head);b.guide.write(i,1,v,b.wrap);b.guide.set_row(i,52)
 import_all(b);channel(b);bridge(b);b.close();print(out,'CSV comparisons',b.q-1)
if __name__=='__main__':do()
