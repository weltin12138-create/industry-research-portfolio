"""Rebuild transparent software economics, benchmark and evidence workbook."""
from workbook_common import *
ROOT=Path(__file__).resolve().parents[1]
def make_api(r,c):
 v=lambda k:D(r[k]);a={}
 a['monthly_calls']=v('monthly_jobs')*(v('base_calls_per_job')+v('share_jobs_with_one_extra_retry')*v('extra_calls_per_retry_job'))
 a['input_tokens_month']=a['monthly_calls']*v('input_tokens_per_call');a['output_tokens_month']=a['monthly_calls']*v('output_tokens_per_call_incl_thinking')
 a['input_cost_usd_month']=a['input_tokens_month']*v('input_usd_per_million')/1000000;a['output_cost_usd_month']=a['output_tokens_month']*v('output_usd_per_million')/1000000;a['total_usd_month']=a['input_cost_usd_month']+a['output_cost_usd_month'];a['usd_per_job']=a['total_usd_month']/v('monthly_jobs')
 f={'monthly_calls':'={monthly_jobs}*({base_calls_per_job}+{share_jobs_with_one_extra_retry}*{extra_calls_per_retry_job})','input_tokens_month':'={monthly_calls}*{input_tokens_per_call}','output_tokens_month':'={monthly_calls}*{output_tokens_per_call_incl_thinking}','input_cost_usd_month':'={input_tokens_month}*{input_usd_per_million}/1000000','output_cost_usd_month':'={output_tokens_month}*{output_usd_per_million}/1000000','total_usd_month':'={input_cost_usd_month}+{output_cost_usd_month}','usd_per_job':'={total_usd_month}/{monthly_jobs}'}
 return a,{k:z.format_map(c) for k,z in f.items()}
def make_data(r,c):
 v=lambda k:D(r[k]);a={}
 a['raw_real_attempts']=ceil(v('real_accepted_episodes')/v('real_quality_pass_share'));a['scheduled_real_collection_hours']=a['raw_real_attempts']*v('cycle_min_per_real_attempt_incl_reset')/60/v('scheduled_collection_share')
 a['raw_real_video_hours']=a['raw_real_attempts']*v('video_min_per_real_attempt_excl_reset')/60;a['accepted_real_video_hours']=v('real_accepted_episodes')*v('video_min_per_real_attempt_excl_reset')/60
 a['capture_cost_rmb']=a['scheduled_real_collection_hours']*v('collection_rmb_per_scheduled_hour');a['label_cost_rmb']=a['raw_real_attempts']*v('label_rmb_per_raw_real_attempt');a['raw_sim_generated_episodes']=ceil(v('sim_accepted_episodes')/v('sim_screen_pass_share'));a['sim_variable_cost_rmb']=a['raw_sim_generated_episodes']*v('sim_generation_screen_rmb_each')
 a['total_rmb']=a['capture_cost_rmb']+a['label_cost_rmb']+a['sim_variable_cost_rmb']+v('sim_scene_setup_rmb')+v('governance_storage_rmb')+v('holdout_real_validation_rmb')+v('extra_validation_rmb')
 baseline=records(ROOT/'data'/'data_collection_scenarios.csv')[0];basecost=D(baseline['real_accepted_episodes'])/D(baseline['real_quality_pass_share'])*D(baseline['cycle_min_per_real_attempt_incl_reset'])/60/D(baseline['scheduled_collection_share'])*D(baseline['collection_rmb_per_scheduled_hour'])+D(baseline['real_accepted_episodes'])/D(baseline['real_quality_pass_share'])*D(baseline['label_rmb_per_raw_real_attempt'])+D(baseline['governance_storage_rmb'])+D(baseline['holdout_real_validation_rmb'])
 a['saving_relative_all_real_rmb']=basecost-a['total_rmb']
 tcol=re.sub(r'\d+$','',c['total_rmb'])
 f={'raw_real_attempts':'=ROUNDUP(ROUND({real_accepted_episodes}/{real_quality_pass_share},9),0)','scheduled_real_collection_hours':'={raw_real_attempts}*{cycle_min_per_real_attempt_incl_reset}/60/{scheduled_collection_share}','raw_real_video_hours':'={raw_real_attempts}*{video_min_per_real_attempt_excl_reset}/60','accepted_real_video_hours':'={real_accepted_episodes}*{video_min_per_real_attempt_excl_reset}/60','capture_cost_rmb':'={scheduled_real_collection_hours}*{collection_rmb_per_scheduled_hour}','label_cost_rmb':'={raw_real_attempts}*{label_rmb_per_raw_real_attempt}','raw_sim_generated_episodes':'=ROUNDUP(ROUND({sim_accepted_episodes}/{sim_screen_pass_share},9),0)','sim_variable_cost_rmb':'={raw_sim_generated_episodes}*{sim_generation_screen_rmb_each}','total_rmb':'={capture_cost_rmb}+{label_cost_rmb}+{sim_variable_cost_rmb}+{sim_scene_setup_rmb}+{governance_storage_rmb}+{holdout_real_validation_rmb}+{extra_validation_rmb}','saving_relative_all_real_rmb':'=$'+tcol+'$2-{total_rmb}'}
 return a,{k:z.format_map(c) for k,z in f.items()}
def make_reuse(r,c):
 v=lambda k:D(r[k]);a={}
 a['independent_per_site_rmb']=(v('independent_adaptation_hours_per_site')+v('physical_validation_hours_per_site'))*v('loaded_engineering_rmb_hour')+v('first_year_ops_inference_rmb_per_site')
 a['shared_marginal_rmb_per_site']=(v('shared_adaptation_hours_per_site')+v('physical_validation_hours_per_site'))*v('loaded_engineering_rmb_hour')+v('first_year_ops_inference_rmb_per_site')
 a['independent_total_rmb']=v('sites')*a['independent_per_site_rmb'];a['shared_total_rmb']=v('shared_fixed_development_rmb')+v('sites')*a['shared_marginal_rmb_per_site']
 a['independent_avg_rmb_per_site']=a['independent_total_rmb']/v('sites');a['shared_avg_rmb_per_site']=a['shared_total_rmb']/v('sites');a['total_savings_shared_rmb']=a['independent_total_rmb']-a['shared_total_rmb']
 a['min_sites_nonnegative_savings']=ceil(v('shared_fixed_development_rmb')/(a['independent_per_site_rmb']-a['shared_marginal_rmb_per_site'])) if a['independent_per_site_rmb']>a['shared_marginal_rmb_per_site'] else None
 f={'independent_per_site_rmb':'=({independent_adaptation_hours_per_site}+{physical_validation_hours_per_site})*{loaded_engineering_rmb_hour}+{first_year_ops_inference_rmb_per_site}','shared_marginal_rmb_per_site':'=({shared_adaptation_hours_per_site}+{physical_validation_hours_per_site})*{loaded_engineering_rmb_hour}+{first_year_ops_inference_rmb_per_site}','independent_total_rmb':'={sites}*{independent_per_site_rmb}','shared_total_rmb':'={shared_fixed_development_rmb}+{sites}*{shared_marginal_rmb_per_site}','independent_avg_rmb_per_site':'={independent_total_rmb}/{sites}','shared_avg_rmb_per_site':'={shared_total_rmb}/{sites}','total_savings_shared_rmb':'={independent_total_rmb}-{shared_total_rmb}','min_sites_nonnegative_savings':'=IF({independent_per_site_rmb}>{shared_marginal_rmb_per_site},ROUNDUP(ROUND({shared_fixed_development_rmb}/({independent_per_site_rmb}-{shared_marginal_rmb_per_site}),9),0),"")'}
 return a,{k:z.format_map(c) for k,z in f.items()}
def benchmark(b):
 rs=b.imports['model_scaling'][1];s=b.sheet('作者实验读数复算',['联合训练时长（h）','G1-OP成功数','G2-90D成功数','每组任务数','每任务试次','G1-OP成功率（%）','G2-90D成功率（%）'],[22,21,21,21,22,22,22])
 for i,r in enumerate(rs,1):
  for j,k in enumerate(('joint_training_data_hours','g1_op_success_count','g2_90d_success_count','tasks_per_robot_per_scale','trials_per_task')):b.formula(s,i,j,'='+b.ref('model_scaling',i-1,k),D(r[k]))
  for j,(k,col,k2) in enumerate([('g1_op_success_pct','B','g1_op_success_count'),('g2_90d_success_pct','C','g2_90d_success_count')],5):
   val=D(r[k2])/(D(r['tasks_per_robot_per_scale'])*D(r['trials_per_task']))*100;assert val==D(r[k]);b.formula(s,i,j,f'={col}{i+1}/(D{i+1}*E{i+1})*100',val)
def thresholds(b):
 r=records(ROOT/'data/software_reuse_scenarios.csv');cols=list(r[0]);s=b.sheet('多站复用门槛',['共享适配小时/站','独立方案单站成本','共享方案边际成本','最低站数'],[29,24,24,24])
 for i,v in enumerate(records(ROOT/'data/software_reuse_thresholds.csv'),1):
  k,row=next((j,x) for j,x in enumerate(r) if x['shared_adaptation_hours_per_site']==v['shared_adaptation_hours_per_site'])
  vals,_=make_reuse(row,{z:'' for z in cols});pos=k+2
  b.put(s,i,0,D(v['shared_adaptation_hours_per_site']),b.input)
  for j,key in enumerate(('independent_per_site_rmb','shared_marginal_rmb_per_site','min_sites_nonnegative_savings'),1):
   expected=D(v['minimum_sites_nonnegative_savings'] if key.startswith('min') else v['independent_site_cost_rmb'] if key.startswith('independent') else v[key]);val=vals[key];assert expected==val;b.formula(s,i,j,"='多站复用复算'!"+xl_col_to_name(cols.index(key))+str(pos),val)
def build():
 evidence_map(ROOT);p=ROOT/'output'/'具身智能模型与数据软件_研究底表与情景复算.xlsx';b=Book(ROOT,p,'具身智能模型与数据软件研究')
 info=[('数据截至','2026 年 12 月'),('事实和情景','论文公开实验及企业披露不是工厂连续产出。API费率来自公开当期/公告费率，调用量及重试为作者假设。'),('数据及验证','真机采集的排班小时、原始视频小时与合格视频小时分开；仿真记录不同，不预设学习效果等价；留出的真实测试集必须验收。'),('复用成本','各站都需要真实验证；共享开发投入和每站残余适配分开。独立与共享成本均按第一年相同任务条件。'),('来源','source_log是报告编号文献；证据编号映射将各主题收集原ID按原URL对应至报告文献。未引用的保留为备查。黄色为可编辑假设，绿色为公式。')]
 for i,(x,y) in enumerate(info,1):b.guide.write(i,0,x,b.head);b.guide.write(i,1,y,b.wrap);b.guide.set_row(i,50)
 import_all(b)
 for name,file,fn in [('API费用复算','api_usage_scenarios.csv',make_api),('数据采集复算','data_collection_scenarios.csv',make_data),('多站复用复算','software_reuse_scenarios.csv',make_reuse)]:
  a=records(ROOT/'data'/file);_,f=fn(a[0],{k:'' for k in a[0]});keys=set(a[0])-set(f)-{'classification','tariff_period','scenario'};b.scenarios(name,file,keys,fn)
 benchmark(b);thresholds(b);b.close();print('workbook',p,'CSV checks',b.q-1)
if __name__=='__main__':build()
