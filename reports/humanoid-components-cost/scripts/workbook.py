"""Rebuild the procurement, component costs and make-or-buy workbook."""
from workbook_common import *
ROOT=Path(__file__).resolve().parents[1]
def make(r,c):
 v=lambda k:D(r[k]);a={}
 a['reworked_fraction_per_initial']=(1-v('first_pass_yield'))*v('rework_fraction_of_initial_rejects')
 a['final_yield']=v('first_pass_yield')+a['reworked_fraction_per_initial']*v('rework_success_share')
 a['expected_variable_cost_per_initial_cny']=v('material_per_attempt_cny')+v('processing_per_attempt_cny')+a['reworked_fraction_per_initial']*v('rework_per_candidate_cny')+(1-a['final_yield'])*v('disposal_per_final_reject_cny')
 a['annual_fixed_cost_cny']=v('equipment_investment_cny')/v('equipment_life_years')+v('tooling_investment_cny')/v('tooling_life_years')+v('annual_fixed_cash_cny')
 a['bottleneck_minutes_per_initial']=v('base_minutes_per_initial_attempt')+a['reworked_fraction_per_initial']*v('rework_minutes')
 a['initial_attempt_capacity']=floor(v('annual_scheduled_hours')*v('effective_time_share')*60/a['bottleneck_minutes_per_initial'])
 a['good_unit_capacity']=floor(a['initial_attempt_capacity']*a['final_yield'])
 a['planned_good_output']=min(v('annual_demand_good_units'),a['good_unit_capacity']);a['unfilled_demand']=v('annual_demand_good_units')-a['planned_good_output']
 a['initial_attempts_required']=ceil(a['planned_good_output']/a['final_yield'])
 feasible=a['unfilled_demand']==0;a['make_full_demand_feasible']=feasible
 a['make_cost_for_planned_output_cny']=a['annual_fixed_cost_cny']+a['initial_attempts_required']*a['expected_variable_cost_per_initial_cny']
 a['make_cost_per_planned_good_cny']=a['make_cost_for_planned_output_cny']/a['planned_good_output']
 a['buy_cost_per_good_cny']=v('buy_quote_delivered_cny')+v('buy_inspection_fee_cny');a['buy_total_cost_for_demand_cny']=v('annual_demand_good_units')*a['buy_cost_per_good_cny']
 a['buy_minus_make_cost_if_both_feasible_cny']=a['buy_total_cost_for_demand_cny']-a['make_cost_for_planned_output_cny'] if feasible else None
 mar=a['buy_cost_per_good_cny']-a['expected_variable_cost_per_initial_cny']/a['final_yield'];a['continuous_equal_cost_volume_good_units']=a['annual_fixed_cost_cny']/mar if mar>0 else None
 a['break_even_buy_quote_if_full_demand_cny']=a['make_cost_per_planned_good_cny']-v('buy_inspection_fee_cny') if feasible else None
 cash_make=v('annual_fixed_cash_cny')+a['initial_attempts_required']*a['expected_variable_cost_per_initial_cny'];cashsave=a['buy_total_cost_for_demand_cny']-cash_make
 a['simple_initial_capex_payback_years_if_both_feasible']=(v('equipment_investment_cny')+v('tooling_investment_cny'))/cashsave if feasible and cashsave>0 else None
 # The policy CSV expresses binary floating-point decimals; rounded intermediary quantities below
 # only remove machine roundoff at the integer floor/ceiling boundary.
 formulas={
 'reworked_fraction_per_initial':'=(1-{first_pass_yield})*{rework_fraction_of_initial_rejects}',
 'final_yield':'={first_pass_yield}+{reworked_fraction_per_initial}*{rework_success_share}',
 'expected_variable_cost_per_initial_cny':'={material_per_attempt_cny}+{processing_per_attempt_cny}+{reworked_fraction_per_initial}*{rework_per_candidate_cny}+(1-{final_yield})*{disposal_per_final_reject_cny}',
 'annual_fixed_cost_cny':'={equipment_investment_cny}/{equipment_life_years}+{tooling_investment_cny}/{tooling_life_years}+{annual_fixed_cash_cny}',
 'bottleneck_minutes_per_initial':'={base_minutes_per_initial_attempt}+{reworked_fraction_per_initial}*{rework_minutes}',
 'initial_attempt_capacity':'=ROUNDDOWN(ROUND({annual_scheduled_hours}*{effective_time_share}*60/{bottleneck_minutes_per_initial},9),0)',
 'good_unit_capacity':'=ROUNDDOWN(ROUND({initial_attempt_capacity}*{final_yield},9),0)',
 'planned_good_output':'=MIN({annual_demand_good_units},{good_unit_capacity})',
 'unfilled_demand':'={annual_demand_good_units}-{planned_good_output}',
 'initial_attempts_required':'=ROUNDUP(ROUND({planned_good_output}/{final_yield},9),0)',
 'make_full_demand_feasible':'={unfilled_demand}=0',
 'make_cost_for_planned_output_cny':'={annual_fixed_cost_cny}+{initial_attempts_required}*{expected_variable_cost_per_initial_cny}',
 'make_cost_per_planned_good_cny':'={make_cost_for_planned_output_cny}/{planned_good_output}',
 'buy_cost_per_good_cny':'={buy_quote_delivered_cny}+{buy_inspection_fee_cny}',
 'buy_total_cost_for_demand_cny':'={annual_demand_good_units}*{buy_cost_per_good_cny}',
 'buy_minus_make_cost_if_both_feasible_cny':'=IF({make_full_demand_feasible},{buy_total_cost_for_demand_cny}-{make_cost_for_planned_output_cny},"")',
 'continuous_equal_cost_volume_good_units':'=IF({buy_cost_per_good_cny}>{expected_variable_cost_per_initial_cny}/{final_yield},{annual_fixed_cost_cny}/({buy_cost_per_good_cny}-{expected_variable_cost_per_initial_cny}/{final_yield}),"")',
 'break_even_buy_quote_if_full_demand_cny':'=IF({make_full_demand_feasible},{make_cost_per_planned_good_cny}-{buy_inspection_fee_cny},"")',
 'simple_initial_capex_payback_years_if_both_feasible':'=IF(AND({make_full_demand_feasible},{buy_total_cost_for_demand_cny}>{annual_fixed_cash_cny}+{initial_attempts_required}*{expected_variable_cost_per_initial_cny}),({equipment_investment_cny}+{tooling_investment_cny})/({buy_total_cost_for_demand_cny}-{annual_fixed_cash_cny}-{initial_attempts_required}*{expected_variable_cost_per_initial_cny}),"")'
 }
 return a,{k:f.format_map(c) for k,f in formulas.items()}

def actual(b):
 def C(period,metric,src):
  r=b.imports['company_evidence'][1];i,z=next((i,z) for i,z in enumerate(r) if z['期间']==period and z['指标']==metric and z['source_id']==src);return b.ref('company_evidence',i,'原始值或计算值'),D(z['原始值或计算值'])
 s=b.sheet('披露图表复算',['指标','原值/计算值','单位','披露口径'],[47,25,23,68]);k=1
 def add(l,fo,v,u,n):
  nonlocal k
  s.write(k,0,l,b.wrap);b.formula(s,k,1,'='+fo,v);s.write(k,2,u);s.write(k,3,n,b.wrap);s.set_row(k,35);k+=1
 cats=['机械零部件','电子元器件','电气类材料','包装类材料','辅材','基础材料'];vs=[C('FY2025',x+'采购金额','E01') for x in cats];total=C('FY2025','原材料采购总额','E01')
 assert sum(v for a,v in vs)==total[1]
 add('宇树原材料采购六项合计','+'.join(a for a,v in vs),total[1],'万元','集团原材料采购，不等于人形单机BOM。')
 for l,(a,v) in zip(cats,vs):add(l+'占采购金额',a+'/'+total[0]+'*100',v/total[1]*100,'%','E01集团采购合计为分母')
 for p in ('FY2024','FY2025'):
  cost=C(p,'人形机器人主营成本','E01');n=C(p,'人形机器人销量','E01')
  add('宇树'+p+'人形平均销售成本',cost[0]+'/'+n[0],cost[1]/n[1],'万元/台','已售产品成本/销量；不等于独立机型BOM')
  mix=[C(p,'谐波减速器及金属部件-'+x+'占比','E02') for x in ('直接材料','直接人工','制造费用','委外加工费')]
  add('绿的谐波'+p+'该产品类别成本构成合计','+'.join(a for a,v in mix),sum(v for a,v in mix),'%','同类别各生产成本项；不是机器人单机成本占比')
 # Additional initial cash requirements from frozen base assumptions.
 rows=records(ROOT/'data'/'make-buy-scenario.csv');i=next(i for i,r in enumerate(rows) if r['scenario']=='base');r=rows[i];pos=i+2;fields=list(r)
 ref=lambda name:"'自制外购复算'!"+xl_col_to_name(fields.index(name))+str(pos)
 initial=D(r['equipment_investment_cny'])+D(r['tooling_investment_cny']);avg=D(r['annual_demand_good_units'])/12;Y=D('.95');tries=ceil(avg/Y);var=D(r['expected_variable_cost_per_initial_cny']);mon=D(r['annual_fixed_cash_cny'])/12
 add('基准首月需初始投入次数','ROUNDUP(ROUND('+ref('annual_demand_good_units')+'/12/'+ref('final_yield')+',9),0)',tries,'次','每月500合格件、期望良率，整数初次投入。')
 triesref='B'+str(k)
 add('基准启动备付（首月+设备工装）',ref('equipment_investment_cny')+'+'+ref('tooling_investment_cny')+'+'+triesref+'*'+ref('expected_variable_cost_per_initial_cny')+'+'+ref('annual_fixed_cash_cny')+'/12',initial+tries*var+mon,'人民币元','初始资本开支+首月初次投入及固定现金，非全年融资需求。')
def build():
 evidence_map(ROOT);p=ROOT/'output'/'核心零部件与成本_研究底表与情景复算.xlsx';b=Book(ROOT,p,'人形机器人核心零部件与成本研究')
 for i,(a,z) in enumerate([('数据截至','2026 年 12 月'),('证据编号','正文编号见资料来源；各原证据CSV的原ID按文件保留，证据编号映射对应公开URL。'),('原值与情景','集团采购、会计销售成本、某品类制造成本不能当作单一人形机器BOM。黄色为作者假设；绿色为公式。'),('自制与外购','同规格、同质量验收与全部需求可交付时才比较全量成本；缺口情景的全量差与持平报价留空。固定分摊和实际现金运营分开。'),('持平与回收','连续近似成本持平量与整数阈值不同；持平量若超过合格产能，不支持自制全量可行。静态回收不含资金成本、税和再投资。')],1):b.guide.write(i,0,a,b.head);b.guide.write(i,1,z,b.wrap);b.guide.set_row(i,48)
 import_all(b);rows=records(ROOT/'data/make-buy-scenario.csv');keys=list(rows[0])[1:20];b.scenarios('自制外购复算','make-buy-scenario.csv',keys,make);actual(b);b.close();print('workbook',p,'CSV checks',b.q-1)
if __name__=='__main__':build()
