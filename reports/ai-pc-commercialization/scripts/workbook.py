"""Editable source ledger and independent inference cost calculations."""
from workbook_common import *
ROOT=Path(__file__).resolve().parents[1]
def tco(r,c):
 v=lambda k:D(r[k]);a={}
 n=v('daily_tasks')*v('years')*v('workdays_per_year')
 p=(v('input_tokens')*v('input_fee_per_m')+v('billable_output_tokens')*v('output_fee_per_m'))/1000000
 e=v('incremental_watts')/1000*v('seconds_per_local_attempt')/3600*v('electricity_usd_per_kwh')
 q=v('local_acceptance');F=v('hardware_premium_usd')+v('setup_usd')+v('annual_support_usd')*v('years')
 a.update(total_qualified_tasks=n,cloud_usd_per_task=p,local_electricity_usd_per_attempt=e,incremental_fixed_usd=F,
 cloud_total_usd=n*p,fallback_cloud_usd=n*(1-q)*p,local_energy_usd=n*e)
 a['hybrid_total_usd']=F+a['fallback_cloud_usd']+a['local_energy_usd'];a['hybrid_saving_usd']=a['cloud_total_usd']-a['hybrid_total_usd']
 den=v('years')*v('workdays_per_year')*(q*p-e)
 a['threshold_tasks_per_day_exact']=F/den if den>0 else None
 a['threshold_tasks_per_day_ceiling']=ceil(a['threshold_tasks_per_day_exact']) if den>0 else None
 a['required_local_acceptance']=(F/n+e)/p
 a['max_hardware_premium_usd']=n*(q*p-e)-v('setup_usd')-v('annual_support_usd')*v('years')
 a['total_local_runtime_hours']=n*v('seconds_per_local_attempt')/3600
 f={
 'total_qualified_tasks':'={daily_tasks}*{years}*{workdays_per_year}',
 'cloud_usd_per_task':'=({input_tokens}*{input_fee_per_m}+{billable_output_tokens}*{output_fee_per_m})/1000000',
 'local_electricity_usd_per_attempt':'={incremental_watts}/1000*{seconds_per_local_attempt}/3600*{electricity_usd_per_kwh}',
 'incremental_fixed_usd':'={hardware_premium_usd}+{setup_usd}+{annual_support_usd}*{years}',
 'cloud_total_usd':'={total_qualified_tasks}*{cloud_usd_per_task}',
 'fallback_cloud_usd':'={total_qualified_tasks}*(1-{local_acceptance})*{cloud_usd_per_task}',
 'local_energy_usd':'={total_qualified_tasks}*{local_electricity_usd_per_attempt}',
 'hybrid_total_usd':'={incremental_fixed_usd}+{fallback_cloud_usd}+{local_energy_usd}',
 'hybrid_saving_usd':'={cloud_total_usd}-{hybrid_total_usd}',
 'threshold_tasks_per_day_exact':'=IF({local_acceptance}*{cloud_usd_per_task}>{local_electricity_usd_per_attempt},{incremental_fixed_usd}/({years}*{workdays_per_year}*({local_acceptance}*{cloud_usd_per_task}-{local_electricity_usd_per_attempt})),"")',
 'threshold_tasks_per_day_ceiling':'=IF({threshold_tasks_per_day_exact}="","",ROUNDUP({threshold_tasks_per_day_exact},0))',
 'required_local_acceptance':'=({incremental_fixed_usd}/{total_qualified_tasks}+{local_electricity_usd_per_attempt})/{cloud_usd_per_task}',
 'max_hardware_premium_usd':'={total_qualified_tasks}*({local_acceptance}*{cloud_usd_per_task}-{local_electricity_usd_per_attempt})-{setup_usd}-{annual_support_usd}*{years}',
 'total_local_runtime_hours':'={total_qualified_tasks}*{seconds_per_local_attempt}/3600'}
 return a,{k:z.format_map(c) for k,z in f.items()}
def oem(r,c):
 v=lambda k:D(r[k])
 a={}
 a['ai_net_price_usd']=v('base_net_price_usd')+v('net_price_premium_usd')
 a['ai_cogs_usd']=v('base_cogs_usd')+v('incremental_cost_usd')
 a['ai_gross_profit_usd']=a['ai_net_price_usd']-a['ai_cogs_usd']
 a['ai_gross_margin_pct']=a['ai_gross_profit_usd']/a['ai_net_price_usd']*100
 a['incremental_gp_usd']=a['ai_gross_profit_usd']-(v('base_net_price_usd')-v('base_cogs_usd'))
 a['break_even_units']=ceil(v('fixed_dev_usd')/a['incremental_gp_usd']) if a['incremental_gp_usd']>0 else None
 f={'ai_net_price_usd':'={base_net_price_usd}+{net_price_premium_usd}','ai_cogs_usd':'={base_cogs_usd}+{incremental_cost_usd}','ai_gross_profit_usd':'={ai_net_price_usd}-{ai_cogs_usd}','ai_gross_margin_pct':'={ai_gross_profit_usd}/{ai_net_price_usd}*100','incremental_gp_usd':'={ai_gross_profit_usd}-({base_net_price_usd}-{base_cogs_usd})','break_even_units':'=IF({incremental_gp_usd}>0,ROUNDUP({fixed_dev_usd}/{incremental_gp_usd},0),"")'}
 return a,{k:z.format_map(c) for k,z in f.items()}
def source_audit(b):
 stem='pc_shipments';rs=b.imports[stem][1];sheet=b.sheet('Gartner原表校验',['厂商/汇总项','2025Q3 千台','2026Q3 千台','原披露同比%','按原公布数复算同比%','复算减披露百分点','核验说明'],[25,21,21,21,23,23,60])
 for i,r in enumerate(rs,1):
  row=i+1;sheet.write(i,0,r['vendor'],b.wrap);old=D(r['q3_2025_thousand']);new=D(r['q3_2026_thousand']);rep=D(r['yoy_pct'])
  for j,k in enumerate(('q3_2025_thousand','q3_2026_thousand','yoy_pct'),1):b.formula(sheet,i,j,'='+b.ref(stem,i-1,k),D(r[k]))
  rec=((new/old-1)*100).quantize(D('.1'))
  b.formula(sheet,i,4,f'=ROUND((C{row}/B{row}-1)*100,1)',rec);b.formula(sheet,i,5,f'=E{row}-D{row}',rec-rep)
  sheet.write(i,6,'原来源Other项不闭合，仅保留审计；不用于图或重新推算' if r['vendor']=='Other' else '源披露数；四舍五入可能有小差额',b.wrap)
 # Sum of displayed categories (six vendors + Other), explicitly NOT used to derive market shipments.
 ir=len(rs)+1
 assert rs[-1]['vendor']=='Total'
 sheet.write(ir,0,'分项原数相加（核验）',b.wrap)
 for j,k,col in [(1,'q3_2025_thousand','B'),(2,'q3_2026_thousand','C')]:
  vv=sum(D(r[k]) for r in rs[:-1]);b.formula(sheet,ir,j,f'=SUM({col}2:{col}{len(rs)})',vv)
 sheet.write(ir+1,0,'公布总量 − 分项相加',b.wrap)
 for j,k,col in [(1,'q3_2025_thousand','B'),(2,'q3_2026_thousand','C')]:
  vv=D(rs[-1][k])-sum(D(r[k]) for r in rs[:-1]);b.formula(sheet,ir+1,j,f'={col}{len(rs)+1}-{col}{ir+1}',vv)
 sheet.write(ir+1,6,'源2025分项有1754千台差额；正文使用原公布总量及六厂原出货，不擅自修正Other。',b.wrap)
def do():
 evidence_map(ROOT)
 out=ROOT/'output'/'ai_pc_commercialization_evidence.xlsx';b=Book(ROOT,out,'AI PC商业化研究 / AI PC commercialization')
 guide=[('数据截至','2026 年 12 月'),('公开证据与情景','Gartner初步渠道出货、联想等集团披露与作者推理成本情景分别记录。'),('Gartner来源原值','2025Q3表内Other和总量原文不闭合，保留原披露，不据此补算其它厂商。六厂图仅展示各自原出货。'),('推理模型','黄色为作者可编辑假设，绿色为实际公式，API费用采用公开费率；本地接受率、工作频率、硬件溢价、能耗并非厂商实测。'),('复算条件','相同质量达标任务，失败回落全云推理；全云及混合方案比较3年累计增量成本，所示费率不代表未来价格。'),('联想结构','AI PC及premium PC定义不同、可能重叠，各自独立比较而不相加或计算合计份额。')]
 for i,(a,v) in enumerate(guide,1):b.guide.write(i,0,a,b.head);b.guide.write(i,1,v,b.wrap);b.guide.set_row(i,52)
 import_all(b)
 rs=records(ROOT/'data'/'inference_tco.csv')
 # Model rows retain every input field; all outputs are live formulas.
 _,form=tco(rs[0],{k:'' for k in rs[0]})
 keys=set(rs[0])-set(form)-{'scenario','api_model','source_id','status'}
 b.scenarios('推理成本与门槛复算','inference_tco.csv',keys,tco)
 o=records(ROOT/'data'/'oem_premium.csv');_,of=oem(o[0],{k:'' for k in o[0]});b.scenarios('OEM溢价与毛利复算','oem_premium.csv',set(o[0])-set(of)-{'status'},oem)
 source_audit(b);b.close();print('AI PC workbook',out,'CSV comparisons',b.q-1)
if __name__=='__main__':do()
