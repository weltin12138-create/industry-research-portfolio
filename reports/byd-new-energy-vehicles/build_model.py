"""Build an editable, formula-cached BYD research workbook. Run beside report.json."""
from pathlib import Path
import csv,json,xlsxwriter
from xlsxwriter.utility import xl_rowcol_to_cell
root=Path(__file__).resolve().parent
d=json.loads((root/'report.json').read_text(encoding='utf-8'));out=root/'output';out.mkdir(exist_ok=True)
wb=xlsxwriter.Workbook(out/(d['slug']+'-model.xlsx'));wb.set_properties({'author':'Weltin Shao','title':d['title_en']+' / Input and calculation workbook'})
head=wb.add_format(dict(bold=True,font_color='white',bg_color='#913E42',text_wrap=True,valign='vcenter'))
inp=wb.add_format({'bg_color':'#FEF4EA','num_format':'#,##0.000000;[Red](#,##0.000000);0'});fnum=wb.add_format({'num_format':'#,##0.000;[Red](#,##0.000);0'});pct=wb.add_format({'num_format':'0.00%;[Red](0.00%);0.00%'});wrap=wb.add_format({'text_wrap':True,'valign':'vcenter'});facts=[];allkeys={}
def sheet(n,cols,width):
 s=wb.add_worksheet(n);s.write_row(0,0,cols,head);s.freeze_panes(1,1);s.set_row(0,28)
 for i,w in enumerate(width):s.set_column(i,i,w)
 return s
info=sheet('Readme',['项目 / Field','说明 / Guide'],[32,110])
for i,a in enumerate([('作者 / Author','Weltin Shao'),('数据截至 / Data as of','2026年12月 / December 2026'),('使用方式 / How to use','浅黄色单元格为可编辑输入；其他数值为公式。Light cells are inputs; calculated cells update in Excel.'),('期间 / Period','Volume: Jan–Nov and November. H1: Jan–Jun. 9M: Jan–Sep. Working capital: stated balance-sheet dates.'),('币种 / Currency','财务数据保留发行人统一披露的人民币十亿元；无需折算。All monetary amounts are issuer-reported RMB billion; no FX conversions.'),('口径 / Scope','Automotive includes vehicles, related and other products. Contract geography excludes lease revenue. Group cash flows and stocks include electronics.'),('情景 / Sensitivity','仅调整毛利率，收入不变。Margin shift only, revenue held constant; not a forecast.')],1):info.write_row(i,0,a,wrap);info.set_row(i,28)
raw=sheet('Inputs',['ID','范围 / Scope','指标 / Metric','单位 / Unit','期间 / Period','值 / Value','来源 / Source'],[22,30,47,19,23,24,25])
def add(k,scope,m,unit,period,val,ref):
 i=len(facts)+1; row=[k,scope,m,unit,period,val,ref];raw.write_row(i,0,row);raw.write_number(i,5,val,inp);facts.append(row);allkeys[k]=(f"Inputs!$F${i+1}".replace('\\',''),val)
def pair(prefix,scope,m,unit,a,b,va,vb,ref):
 for s,t,x in [('a',a,va),('b',b,vb)]:add(prefix+s,scope,m,unit,t,x,ref)
for k,m,va,vb in [('prod','新能源产量 / NEV production',4117552,4127279),('vol','新能源销量 / NEV sales',4182038,4121914),('bev','纯电乘用车 / Passenger BEV sales',2066002,2258220),('phev','插混乘用车 / Passenger PHEV sales',2064637,1796536),('cv','商用车 / Commercial NEV sales',51399,67158)]:
 pair(k,'BYD company unit sales/production',m,'vehicles','2025 Jan–Nov','2026 Jan–Nov',va,vb,'[1] pp. 1–2')
pair('nov','BYD monthly','新能源销量 / NEV sales','vehicles','2025 Nov','2026 Nov',480186,500170,'[1] p. 1')
pair('exp','BYD monthly','出口 / NEV exports','vehicles','2025 Nov','2026 Nov',131935,172834,'[6] p. 2 / [1] p. 2')
for k,m,va,vb,ref in [('rev','汽车相关收入 / Automotive external revenue',302.506271,275.341358,'[3] p. 26; [4] pp. 20–21'),('cost','汽车相关成本 / Automotive cost',240.941430,213.863297,'[4] p. 21 / [3] p. 26'),('pbt','汽车相关分部利润总额 / Segment PBT',12.804937,11.160544,'[3] p. 193'),('home','汽车相关合同收入 / China incl. HK/Macao/Taiwan',219.304004,145.581263,'[3] pp. 150–151'),('away','汽车相关合同收入 / Overseas customer contracts',83.093888,129.487108,'[3] pp. 150–151'),('group','集团收入 / Group revenue',371.280948,344.815421,'[3] p. 26'),('groupOS','集团境外收入 / Group overseas revenue',135.357667,181.268174,'[3] p. 26')]:
 pair(k,'BYD group' if k.startswith('group') else 'BYD automotive category',m,'RMB billion','H1 2025','H1 2026',va,vb,ref)
for k,m,v in [('homec','China incl. HK/Macao/Taiwan contract cost',120.835630),('awayc','Overseas automotive contract cost',92.711580)]:add(k,'BYD automotive category',m,'RMB billion','H1 2026',v,'[3] p. 151')
for k,m,va,vb,ref in [('nrev','集团收入 / Group revenue',566.265546,566.303672,'[5] p. 14'),('net','归母净利 / Attributable profit',23.333173,22.344978,'[5] p. 15'),('inflow','经营流入 / Operating cash inflow',641.747315,615.801424,'[5] p. 18'),('outflow','经营流出 / Operating cash outflow',600.901817,561.331852,'[5] p. 18'),('ocf','经营净流入 / Net operating cash flow',40.845498,54.469572,'[5] p. 18'),('cap','购建长期资产支出 / Cash for long-lived assets',114.933284,87.379038,'[5] p. 19')]:
 pair(k,'BYD group',m,'RMB billion','9M 2025','9M 2026',va,vb,ref)
for k,m,va,vb in [('ar','应收账款 / Trade receivables',37.004685,56.472621),('inv','存货 / Inventories',138.42058,221.577509)]:
 pair(k,'BYD group',m,'RMB billion','2025-12-31','2026-09-30',va,vb,'[5] p. 4')
for k,scope,m,unit,per,x,ref in [('fyrev','BYD group','总收入 / Total revenue','RMB bn','FY2025',803.964958,'[2] p. 29'),('fyauto','BYD automotive','汽车相关收入 / Automotive revenue','RMB bn','FY2025',648.645636,'[2] p. 30'),('fycost','BYD automotive','汽车相关成本 / Automotive cost','RMB bn','FY2025',515.76294,'[2] p. 30'),('qnet','Group','归母净利 / Attributable profit','RMB bn','Q3 2026',10.019570,'[5] p. 2'),('qnety','Group','归母净利同比 / Attributable profit YoY','ratio','Q3 2026',.2808,'[5] p. 2'),('br1','Brazil Camaçari','累计产量 / Cumulative output','vehicles','By July 2026',100000,'[7]'),('br2','Brazil Camaçari','累计产量 / Cumulative output','vehicles','By Dec 2 2026',160000,'[7]'),('cap1','Brazil Camaçari','初期设计产能 / Initial design capacity','vehicles/year','Initial phase',150000,'[7]'),('cap3','Brazil Camaçari','第三阶段产能目标 / Phase 3 target','vehicles/year','Plan',600000,'[7]'),('shift','Illustration','毛利率情景幅度 / Margin step','ratio','Sensitivity',.01,'Author assumption')]:add(k,scope,m,unit,per,x,ref)
raw.autofilter(0,0,len(facts),6)
import ast,re
def formula(expr):
 def replace(m,typ):
  k=m.group();return allkeys[k][0] if typ else str(allkeys[k][1])
 pat=r'[A-Za-z][A-Za-z0-9]*'
 ef=re.sub(pat,lambda m:replace(m,1),expr);vf=re.sub(pat,lambda m:replace(m,0),expr)
 return '='+ef,eval(vf,{"__builtins__":{}},{})
def calcs(name,rows):
 s=sheet(name,['指标 / Calculation','单位 / Unit','计算值 / Result','解释 / Interpretation'],[56,21,22,90])
 for i,(m,unit,expr,ex) in enumerate(rows,1):
  fm,v=formula(expr);s.write(i,0,m);s.write(i,1,unit);s.write_formula(i,2,fm,pct if unit=='%' else fnum,v);s.write(i,3,ex,wrap);s.set_row(i,25)
calcs('Volumes',[(m,u,e,n) for m,u,e,n in [
 ('总销量变化 / Total sales change','units','volb-vola','2026 Jan–Nov vs 2025 Jan–Nov'),('销量同比 / Total sales YoY','%','volb/vola-1','Comparable 11 months'),('产量同比 / Production YoY','%','prodb/proda-1','Comparable 11 months'),('纯电销量变动 / BEV change','units','bevb-beva','Passenger BEVs'),('插混销量变动 / PHEV change','units','phevb-pheva','Passenger PHEVs'),('商用车变动 / Commercial change','units','cvb-cva','Commercial NEVs'),('销量调节校验 / Bridge check','units','bevb-beva+phevb-pheva+cvb-cva-(volb-vola)','Expected zero'),('纯电占乘用车 / BEV mix 2025','%','beva/(beva+pheva)','Passenger-car sales, not all NEVs'),('纯电占乘用车 / BEV mix 2026','%','bevb/(bevb+phevb)','Passenger-car sales, not all NEVs'),('累计产销差 / Output less sales','units','prodb-volb','Not ending inventory'),('11月销量同比 / Nov sales YoY','%','novb/nova-1','Monthly'),('11月出口同比 / Nov exports YoY','%','expb/expa-1','Monthly exports, not retail deliveries'),('巴西新增产量 / Brazil milestone increment','units','br2-br1','Between two cumulative milestones, not 12-month output')]])
calcs('Margins',[
 ('2025汽车毛利率 / Full-year gross margin','%','1-fycost/fyauto','Automotive category'),('2025汽车收入占比 / Automotive revenue mix','%','fyauto/fyrev','Full-year'),('2025H1毛利 / Prior gross profit','RMB bn','reva-costa','H1 automotive'),('2026H1毛利 / Current gross profit','RMB bn','revb-costb','H1 automotive'),('收入同比 / Revenue growth','%','revb/reva-1','H1 automotive'),('成本同比 / Cost growth','%','costb/costa-1','H1 automotive'),('2025H1毛利率 / Prior gross margin','%','1-costa/reva','Unrounded'),('2026H1毛利率 / Current gross margin','%','1-costb/revb','Unrounded'),('收入变动对毛利 / Revenue effect','RMB bn','(revb-reva)*(1-costa/reva)','Prior margin times change in revenue'),('毛利率变动对毛利 / Margin effect','RMB bn','revb*(costa/reva-costb/revb)','Current revenue times margin change'),('实际毛利额差 / Net GP change','RMB bn','revb-costb-reva+costa','Sum of preceding bridge effects'),('分部税前利润同比 / Segment PBT YoY','%','pbtb/pbta-1','Disclosed automotive segment PBT'),('持平所需毛利率 / Margin to match prior GP','%','(reva-costa)/revb','Prior GP / current revenue'),('低情景毛利率 / Low case GM','%','1-costb/revb-shift','Illustration; constant revenue'),('低情景毛利额 / Low case GP','RMB bn','revb-costb-revb*shift','Illustration'),('高情景毛利率 / High case GM','%','1-costb/revb+shift','Illustration'),('高情景毛利额 / High case GP','RMB bn','revb-costb+revb*shift','Illustration'),('1个百分点毛利额影响 / Step effect','RMB bn','revb*shift','Scenario amount for assumed margin step')])
calcs('Geography',[
 ('境内合同收入变化 / Chinese region change','RMB bn','homeb-homea','China as disclosed includes HK, Macao and Taiwan'),('境外合同收入变化 / Overseas change','RMB bn','awayb-awaya','Auto contract revenue, excl leases'),('总合同收入变化 / Total change','RMB bn','awayb+homeb-awaya-homea','Author bridge, exclude lease income'),('境外对冲比例 / Offset ratio','%','(awayb-awaya)/(homea-homeb)','Overseas gain / absolute Chinese-region decline'),('境外占比2025 / Overseas mix 2025','%','awaya/(awaya+homea)','Automotive contracts only'),('境外占比2026 / Overseas mix 2026','%','awayb/(awayb+homeb)','Automotive contracts only'),('集团境外占比 / Group overseas revenue mix','%','groupOSb/groupb','H1 2026 total group revenue, includes electronics'),('中国地区汽车合同毛利率 / Chinese-region GM','%','1-homec/homeb','H1 2026 automotive contract revenue and associated costs'),('境外汽车合同毛利率 / Overseas GM','%','1-awayc/awayb','H1 2026 automotive contract revenue and associated costs')])
calcs('Cash',[
 ('集团9月累计收入增长 / 9M revenue YoY','%','nrevb/nreva-1','9M group'),('集团9月累计归母增长 / 9M attributable profit YoY','%','netb/neta-1','9M group'),('应收增长 / Trade receivables growth','%','arb/ara-1','September vs December stock'),('库存增长 / Inventories growth','%','invb/inva-1','September vs December stock'),('现金流入变化 / Operating inflows change','RMB bn','inflowb-inflowa','9M 2026 vs prior period'),('现金流出变化 / Operating outflows change','RMB bn','outflowb-outflowa','9M 2026 vs prior period'),('经营净现金流变化 / OCF change','RMB bn','ocfb-ocfa','9M; inflows change less outflows change'),('2025经营现金扣购建款 / 2025 OCF less spending','RMB bn','ocfa-capa','9M; excludes other investing and financing flows'),('2026经营现金扣购建款 / 2026 OCF less spending','RMB bn','ocfb-capb','9M; excludes other investing and financing flows')])
ss=sheet('Sources',['ID','发布者 / Publisher','来源 / Filing','披露日期 / Date','位置 / Locator','公开链接 / URL'],[7,25,53,15,50,83])
for i,x in enumerate(d['sources'],1):ss.write_row(i,0,[x['id'],x['organization'],x['title'],x['published_date'],x['page_or_section']]);ss.write_url(i,5,x['url'])
wb.close();dat=root/'data';dat.mkdir(exist_ok=True)
with (dat/'data.csv').open('w',encoding='utf-8-sig',newline='') as fo:
 w=csv.writer(fo);w.writerow(['id','scope','metric','unit','period','value','source']);w.writerows(facts)
