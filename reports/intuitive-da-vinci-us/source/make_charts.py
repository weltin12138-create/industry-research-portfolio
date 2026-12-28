# Six new charts computed directly from the immutable CSVs. The report JSON and all tables remain unchanged.
from pathlib import Path
import csv,json,hashlib
from decimal import Decimal
B=Path(__file__).parent; D=B.parent/'data'
def read(n):return list(csv.DictReader((D/n).open(encoding='utf-8-sig',newline='')))
q=read('operations_us.csv'); rev=read('financials.csv'); scen=read('scenario_outputs.csv'); data=read('sensitivity_and_boundaries.csv')
years=['2024','2025','2026']
rows={y:[r for r in q if r['period'] in [y+'Q'+str(i) for i in (1,2,3)]] for y in years}
assert all(len(v)==3 for v in rows.values())
def ag(y,k):return sum(int(r[k]) for r in rows[y])
def sums(k):return [ag(y,k) for y in years]
labels={'zh':['2024年','2025年','2026年'],'en':years}
def ch(id,section,title,unit,source,cat,values,series,scale,ticks,places=0,kind='bar',height=170,provenance=None):
 return dict(id=id,section=section,title=dict(zip(['zh','en'],title)),unit=dict(zip(['zh','en'],unit)),source=dict(zip(['zh','en'],source)),categories=cat,values=values,series=series,maximum=scale,ticks=ticks,precision=places,kind=kind,height=height,provenance=provenance)
ops='operations_us.csv: each year Q1+Q2+Q3'
cases=sums('procedures_thousand')
gross=sums('placements'); exits=sums('outpool_tradein_lease_upgrade_retirement');adds=[a-b for a,b in zip(gross,exits)]
fixed=sums('fixed_operating_lease_placements'); usage=sums('usage_based_operating_lease_placements');share=[100*(a+b)/c for a,b,c in zip(fixed,usage,gross)]
assert cases==[1283,1467,1639] and gross==[516,683,828] and adds==[471,416,443] and exits==[45,267,385] and fixed==[88,173,217] and usage==[306,305,360]
# Use same disclosure period, not a partial-year / full-year comparison.
r0=next(x for x in rev if x['period']=='9M2025');r1=next(x for x in rev if x['period']=='9M2026')
dif=[float(Decimal(r1[k])-Decimal(r0[k])) for k in ('US_IandA_usdm','US_systems_usdm','US_service_usdm')]
assert dif==[507.0,240.0,147.3]
c0={'zh':['器械和附件','系统','服务'],'en':['Instruments and accessories','Systems','Service']}
# SAM components are not rounded prior to stacking.
nr=[float(r['SAM_annual_net_adds']) for r in scen];rr=[float(r['SAM_annual_renewal']) for r in scen]
assert all(abs(a+b-float(r['SAM_annual_gross']))<1e-8 for a,b,r in zip(nr,rr,scen))
scenarios={'zh':['低位（净增 0）','基准','高位'],'en':['Low (0 net additions)','Base','High']}
# Sensitivity points are already in the unchanged, validated report table.
doc=json.loads((B/'report.json').read_text(encoding='utf-8-sig'));tab=doc['sections'][6]['exhibits'][0]
sens=[int(r[1].replace(',','')) for r in tab['rows']['en']]
assert sens==[1871,1397,950]
S1='[3] 季度运营数据，第 6–7 页，按各年前三季度加总。';E1='[3] Quarterly operating data, pp. 6–7; sums of Q1–Q3 in each year.'
S2='[3] 季度运营数据，第 7 页，按各年前三季度加总。';E2='[3] Quarterly operating data, p. 7; sums of Q1–Q3 in each year.'
cs=[
ch('C01',1,['美国达芬奇手术量的同期变化','US da Vinci procedures over comparable periods'],['千例，各年前三季度累计','Thousands of procedures, first nine months of each year'],[S1,E1],labels,[[x] for x in cases],[{'zh':'手术量','en':'Procedures'}],1800,[0,600,1200,1800],provenance=ops+'; procedures_thousand'),
ch('C02',2,['美国新投放与装机净增的构成','US placements: net additions and removals'],['台，各年前三季度累计；新投放 = 净增装机 + 退出统计','Systems, first nine months of each year; placements = net additions + removals'],[S2,E2],labels,[list(x) for x in zip(adds,exits)],[{'zh':'净增装机','en':'Net additions'},{'zh':'退出统计','en':'Removals'}],900,[0,300,600,900],kind='stack',provenance=ops+'; placements; outpool_tradein_lease_upgrade_retirement; net=placements-removals'),
ch('C03',3,['经营租赁占美国新投放量的比重','Operating leases as a share of US placements'],['%，各年前三季度累计；固定金额与按使用量付费租赁之和','%, first nine months of each year; fixed-payment and usage-based leases combined'],[S2,E2],labels,[[x] for x in share],[{'zh':'经营租赁占比','en':'Operating lease share'}],100,[0,25,50,75,100],places=1,provenance={'method':'100*(fixed+usage)/placements, nine months per year','fixed':fixed,'usage':usage,'placements':gross}),
ch('C04',4,['美国各收入类别的同比增量','US revenue growth by category'],['百万美元，2026 年前三季度较 2025 年同期；美国全部产品','US$ million, first nine months of 2026 vs. 2025; all US products'],['[3] 季度财务数据，第 5 页；两期累计差额。','[3] Quarterly financial data, p. 5; difference between comparable nine-month totals.'],c0,[[x] for x in dif],[{'zh':'同比增量','en':'YoY increase'}],600,[0,200,400,600],places=1,provenance='financials.csv, 9M2026 minus 9M2025, each US revenue category'),
ch('C05','analysis',['两类机构可服务需求的新增与更新构成','Serviceable demand: additions and replacements'],['台/年，四年扩容情景；按模型结果保留一位小数','Systems/year, four-year capacity expansion scenarios; model outputs rounded to one decimal'],['[3][4][5] 装机及机构数量；新增与更新均为研究测算，详见工作簿。','[3][4][5] Installed fleet and facility counts; additions and replacements are modeled in the workbook.'],scenarios,[list(x) for x in zip(nr,rr)],[{'zh':'净增设备','en':'Net additions'},{'zh':'更新设备','en':'Replacements'}],2700,[0,900,1800,2700],places=1,kind='stack',height=245,provenance='scenario_outputs.csv SAM_annual_net_adds, SAM_annual_renewal; their sum = SAM_annual_gross'),
ch('C06','analysis',['单台使用量与全国设备投放需求','System utilization and national placement demand'],['台，2026 年第四季度至 2027 年第三季度；其余基准假设不变','Systems, Q4 2026–Q3 2027; all other base-case assumptions unchanged'],['[3] 截至 2026 年 9 月的手术量与装机；单台年手术量情景测算。','[3] Procedures and installed base through September 2026; utilization sensitivity scenario.'],{'zh':['330例/台·年','340例/台·年','350例/台·年'],'en':['330 cases/system/year','340 cases/system/year','350 cases/system/year']},[[x] for x in sens],[{'zh':'全国年度投放','en':'National annual placements'}],2000,[0,500,1000,1500,2000],height=245,provenance='report.json s7 sensitivity table; matching frozen workbook/CSV values')
]
(B/'charts.json').write_text(json.dumps(cs,ensure_ascii=False,indent=2),encoding='utf-8')
print('6 derived charts validated; immutable source datasets unchanged.')
