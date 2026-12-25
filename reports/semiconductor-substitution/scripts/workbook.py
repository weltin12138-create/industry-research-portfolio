"""Build an editable proof workbook; the CSVs and README source disclosures are inputs."""
from pathlib import Path
from math import ceil,isclose
import csv,re
import xlsxwriter
ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/'data'
SPECS=[('capex','capex_wanyuan'),('life','depreciation_years'),('other','other_opex_wanyuan'),('power','facility_kw'),('hours','active_hours'),('rate','electricity_rmb_kwh'),('migration','adaptation_wanyuan'),('tps','qualified_tps')]
def rows(p):
 with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def caserows():
 r=rows(DATA/'technical_scenarios.csv');return [(row,{out:float(row[orig]) for out,orig in SPECS}) for row in r]
def assumptions():
 d=dict((r['scenario_id'],x) for r,x in caserows());return d['Base'],d['Local_Y1']
def calc(x):
 energy=x['power']*x['hours']*x['rate']/10000
 total=x['capex']/x['life']+x['other']+energy+x['migration']
 output=x['tps']*x['hours']*3600/1e8
 return {'energy':energy,'annual_cost':total,'output':output,'unit_cost':total*100/output}
def numeric(s):
 if s is None or s=='':return None
 if re.fullmatch(r'-?(?:0|[1-9][0-9]*)(?:\.[0-9]+)?',s):
  return int(s) if '.' not in s else float(s)
 return s
def main():
 out=ROOT/'output'/'研究底表与情景复算.xlsx'
 w=xlsxwriter.Workbook(out,{'strings_to_formulas':False,'strings_to_urls':False});w.set_properties({'title':'半导体国产替代研究：底表与复算','author':'Weltin Shao','comments':'仅成本工作表中的浅黄色输入为作者设定的示例。'})
 hdr=w.add_format({'bold':True,'font_color':'#000000','bg_color':'#DCE9E7','text_wrap':True,'valign':'vcenter','bottom':1,'bottom_color':'#7A9999'})
 head=w.add_format({'bold':True,'font_size':17,'font_color':'#000000'})
 body=w.add_format({'valign':'top','font_color':'#000000'});wrap=w.add_format({'valign':'top','text_wrap':True,'font_color':'#000000'})
 inp=w.add_format({'bg_color':'#FCF1CE','num_format':'#,##0.00;-#,##0.00;0.00','font_color':'#000000'})
 form=w.add_format({'bg_color':'#E8F2EE','num_format':'#,##0.00;-#,##0.00;0.00','font_color':'#000000'})
 whole=w.add_format({'bg_color':'#E8F2EE','num_format':'#,##0','font_color':'#000000'})
 link=w.add_format({'font_color':'#000000','underline':1,'valign':'top','text_wrap':True});fmtplain=w.add_format({'font_color':'#000000','num_format':'0.00####'})
 read=w.add_worksheet('阅读指引');read.set_column(0,0,28);read.set_column(1,1,104)
 info=[('研究截止日期','2026-12-24'),('阅读次序','先读中文 PDF，再按编号查资料来源和原始证据。原表中的 T、P、I 等是主题工作表的本地索引；见“资料来源”表和各原始链接。'),('证据类型','公开披露、作者依据公开数据计算、作者假设分别列示；每设备解码吞吐是读取项目原始曲线的近似值，不是客户线上实绩。'),('工作表“情景复算”','黄色字段可编辑；绿色字段为公式。单个系统以年为期间，电费按设施侧功率及有效小时计算，一次性适配支出仅计首年；年成本采用采购价按3年均摊，并非贴现现值或年度付款预测。'),('工作表“复算对照”','将工作簿初始参数的公式结果与随附 CSV 对照；输入改变后差额也会随之改变。'),('工作表“数据字典”','各证据表保留 CSV 原始字段名、期间及公开链接；百分比字段以表头给出的口径为准。'),('版本','中英报告共用可编辑底稿；请以报告标注的数据截止日期为准。')]
 read.write(0,0,'半导体国产替代研究 · 计算工作簿',head)
 for i,(a,b) in enumerate(info,2):read.write(i,0,a,hdr);read.write(i,1,b,wrap);read.set_row(i,34)
 sh=w.add_worksheet('情景复算');headings=['情景','设备采购价（万元）','折旧年限（年）','其他年运维（万元）','运行功率（千瓦，设施侧）','年有效运行（小时）','电价（元/千瓦时）','一次性适配（万元）','达标输出（词元/秒）','年电费（万元）','年度总成本（万元）','全年达标输出（亿词元）','每百万达标词元（元）','追平基准单位成本的吞吐（词元/秒）','所需最低整数吞吐（词元/秒）']
 sh.write_row(0,0,headings,hdr);sh.set_row(0,65);sh.freeze_panes(1,1);sh.set_column(0,0,26);sh.set_column(1,14,15)
 cc=caserows();base=calc(cc[0][1]);checks=w.add_worksheet('复算对照')
 checks.write_row(0,0,['情景','指标','来源 CSV 值','公式值','公式值减来源值'],hdr);checks.freeze_panes(1,0);checks.set_column(0,1,27);checks.set_column(2,4,17)
 nr=1
 for j,(r,x) in enumerate(cc,1):
  pos=j+1;sh.write(j,0,r['scheme']);vals=[x[k] for k,s in SPECS];sh.write_row(j,1,vals,inp)
  c=calc(x);E,C,T,U=[c[k] for k in ('energy','annual_cost','output','unit_cost')];par=C*1e4*1e6/(base['unit_cost']*x['hours']*3600)
  f=[(f'=E{pos}*F{pos}*G{pos}/10000',E),(f'=B{pos}/C{pos}+D{pos}+H{pos}+J{pos}',C),(f'=F{pos}*3600*I{pos}/100000000',T),(f'=K{pos}*100/L{pos}',U)]
  if r['parity_tps_at_same_hours']:f +=[(f'=K{pos}*10000*1000000/($M$2*F{pos}*3600)',par),(f'=ROUNDUP(N{pos},0)',ceil(par-1e-9))]
  for i,(fn,cached) in enumerate(f):sh.write_formula(j,9+i,fn,whole if i==5 else form,cached)
  for col,key,value in zip('JKLMN',['annual_energy_wanyuan','annual_total_wanyuan','annual_tokens_yi','cost_rmb_per_million','parity_tps_at_same_hours'],[E,C,T,U,par]):
   if not r[key]:continue
   observed=float(r[key]);assert isclose(observed,value,abs_tol=0.000001),(key,value,observed)
   checks.write(nr,0,r['scheme']);checks.write(nr,1,key);checks.write_number(nr,2,observed,fmtplain);checks.write_formula(nr,3,"='情景复算'!"+col+str(pos),fmtplain,value);checks.write_formula(nr,4,f'=D{nr+1}-C{nr+1}',fmtplain,value-observed);nr+=1
 # Each quarterly source value is linked to the corresponding row in the imported evidence; use a percent for growth and percentage points for level changes.
 ir=rows(DATA/'industry_evidence.csv');iw=w.add_worksheet('制造指标复算');iw.write_row(0,0,['中芯国际集团指标','单位','2025年第三季','2026年第二季','2026年第三季','本季同比增幅（%）','本季环比变化（百分点）'],hdr);iw.set_row(0,43);iw.set_column(0,1,29);iw.set_column(2,6,22);iw.freeze_panes(1,2)
 for j,metric in enumerate(('晶圆出货量','营业收入','毛利','毛利率','产能利用率'),1):
  pos=j+1;vals=[];iw.write(j,0,metric)
  for off,t in enumerate(('2025Q3','2026Q2','2026Q3'),2):
   idx,row=next((k,z) for k,z in enumerate(ir,2) if z['source_id']=='I01' and z['报告期']==t and z['指标或产品']==metric)
   iw.write(j,1,row['单位']);val=float(row['原值或计算值']);iw.write_formula(j,off,"='产业证据'!I"+str(idx),fmtplain,val);vals.append(val)
  if j<=3:iw.write_formula(j,5,f'=(E{pos}/C{pos}-1)*100',form,(vals[2]/vals[0]-1)*100)
  else:iw.write_formula(j,6,f'=E{pos}-D{pos}',form,vals[2]-vals[1])
 dyn=w.add_worksheet('相对吞吐情景');dyn.write_row(0,0,['改善路径（作者情景）','基期国产指数','基期对照指数','国产改善幅度（%）','对照改善幅度（%）','下期国产指数','下期对照指数','下期国产/对照（%）'],hdr);dyn.set_row(0,40);dyn.set_column(0,0,27);dyn.set_column(1,7,19);dyn.freeze_panes(1,1)
 gaps=rows(DATA/'technical_dynamic_gap.csv')
 for j,r in enumerate(gaps,1):
  pos=j+1;dyn.write(j,0,r['scenario']);vs=[float(r[k]) for k in ('base_dom_index','base_ref_index','growth_dom_pct','growth_ref_pct')];dyn.write_row(j,1,vs,inp);a,b,g,h=vs;x=a*(1+g/100);y=b*(1+h/100);ratio=100*x/y
  for c,(fs,val,key) in enumerate([(f'=B{pos}*(1+D{pos}/100)',x,'next_dom_index'),(f'=C{pos}*(1+E{pos}/100)',y,'next_ref_index'),(f'=100*F{pos}/G{pos}',ratio,'next_dom_over_ref_pct')],5):
   dyn.write_formula(j,c,fs,form,val);assert abs(val-float(r[key]))<0.000001
 sh.autofilter(0,0,len(cc),14);dictionary=w.add_worksheet('数据字典');dictionary.write_row(0,0,['工作表','原始 CSV','行数','字段'],hdr);dictionary.set_column(0,1,34);dictionary.set_column(2,2,9);dictionary.set_column(3,3,105)
 tablemap={'source_log':'资料来源','chart-trade':'进出口数据','macro_numbers':'宏观与企业原值','technical_decode':'解码曲线读数','technical_scenarios':'情景原表','technical_dynamic_gap':'相对吞吐参数','industry_evidence':'产业证据','technical_evidence':'技术证据','policy_evidence':'政策证据','policy_events':'政策事件','technical_sources':'技术出处','industry_sources':'产业出处','policy_sources':'政策出处'}
 files=sorted(set(list(DATA.glob('*.csv'))+list(ROOT.glob('*.csv'))),key=lambda p:(p.stem!='source_log',p.name))
 for i,path in enumerate(files,1):
  table=rows(path)
  if not table:continue
  name=tablemap.get(path.stem,path.stem)[:30]
  if w.get_worksheet_by_name(name):name=(name+' '+str(i))[:31]
  sheet=w.add_worksheet(name);cols=list(table[0]);sheet.write_row(0,0,cols,hdr);sheet.set_row(0,39);sheet.freeze_panes(1,1)
  for j,k in enumerate(cols):
   sheet.set_column(j,j,95 if k.lower() in ('url','source_url','official_url','primary_url') else 44 if max((len(str(v.get(k,''))) for v in table),default=0)>36 else min(36,max(14,len(k)+1)))
  for j,row in enumerate(table,1):
   for c,k in enumerate(cols):
    v=numeric(row[k])
    if v is None:continue
    if isinstance(v,str) and v.startswith(('https://','http://')) and len(v)<2050:sheet.write_url(j,c,v,link,string=v)
    elif isinstance(v,(int,float)):sheet.write_number(j,c,v)
    else:sheet.write_string(j,c,str(v),wrap)
   sheet.set_row(j,42 if any(len(str(v))>74 for v in row.values()) else 26)
  sheet.autofilter(0,0,len(table),len(cols)-1);dictionary.write_row(i,0,[name,str(path.relative_to(ROOT)),len(table),', '.join(cols)],wrap);dictionary.set_row(i,40)
 w.close()
 from openpyxl import load_workbook
 o=load_workbook(out,data_only=True,read_only=True);assert isclose(o['情景复算']['M4'].value,17.20987654,rel_tol=1e-7)
 assert all(o['复算对照'].cell(j,5).value is not None and abs(o['复算对照'].cell(j,5).value)<1e-6 for j in range(2,nr+1))
 print(out,'worksheets',len(o.sheetnames),'formula checks',nr-1)
if __name__=='__main__':main()
