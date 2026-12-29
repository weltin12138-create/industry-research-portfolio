"""Three independent bilingual synthesis pages based on reviewed report evidence.

All figures retain their individual businesses, markets, periods and currencies.
These are editorial research methods, not a cross-sector league table, investment
recommendation, or additional dataset. Report sources and original files are unchanged.
"""
from html import escape
import re

TOPICS = {
    'semiconductor-cash-economics': {
        'short': ('半导体：利润与现金回收','Semiconductors: profit and cash recovery'),
        'title': ('半导体业务的利润如何转化为现金流','How semiconductor profits turn into cash flow'),
        'intro': (
            '芯片设计、晶圆制造和封装材料面对不同的资金约束。以已经公开的财务披露为例，备货、客户结算和设备投资分别影响利润转化为经营现金流，以及经营现金流最终能留下多少资金。分析应从各公司的具体业务和财务口径出发，不将不同产业环节的毛利率或现金金额直接排名。',
            'Chip design, wafer fabrication and packaging materials face different funding constraints. Published financial statements illustrate how inventory, customer settlement and equipment investment affect the path from earnings to operating cash, and how much cash remains after investment. Each case retains its own business and reporting perimeter rather than ranking unlike margins or cash balances.'),
        'cases': [
            {'id':'inventory', 'heading':('备货：设计公司盈利后为何仍消耗现金','Inventory: why a profitable chip designer may still use cash'),
             'body':('寒武纪2025财年合并净利润约20.58亿元人民币，经营现金净流出约4.98亿元。现金流量表从净利润出发，存货变动调减约33.03亿元，属于主要资金占用项。对于采购和商业尽调，更有意义的下一步是核对已有库存对应的订单、实际交付、验收和结算周期；不能仅凭净利润判断订单已经完成回款。',
                     'Cambricon reported FY2025 consolidated net profit of about CNY 2.058 billion and net operating cash outflow of about CNY 498 million. The reconciliation from profit includes an inventory adjustment of approximately negative CNY 3.303 billion, a major use of working capital. Procurement or commercial diligence should connect inventory to orders, delivery, acceptance and settlement rather than read positive profit as proof of customer payment.'),
             'report':'china-ai-chips','section':3,'refs':(1,),
             'primary':(('https://pdf.dfcfw.com/pdf/H2_AN202603121820526132_1.pdf#page=186','2025年报，PDF第186–187页','FY2025 annual report, PDF pp. 186–187'),)},
            {'id':'receivables', 'heading':('应收：材料供应商需跟踪客户结算','Receivables: material suppliers need to track settlement'),
             'body':('德邦科技2025财年合并经营现金净流出约1.01亿元人民币，现金流调节中经营性应收变动约调减3.96亿元。在这一类业务的扩产评价中，除了新材料的认证和产品毛利，还应按产品和客户查看实际应收账期、票据到期与银行到账。该调节项是集团口径的现金流影响值，不等于某一产品的欠款，也不能据此判断坏账。',
                     'Darbond reported FY2025 consolidated net operating cash outflow of about CNY 101 million. In its cash-flow reconciliation, the operating-receivables adjustment was approximately negative CNY 396 million. Evaluating expansion in this business calls for product- and customer-level payment terms, bill maturities and cash receipts, alongside qualification and product margins. This is a group-level cash-flow adjustment, not the amount owed on a particular product or evidence of bad debts.'),
             'report':'advanced-packaging-materials','section':4,'refs':(2,),
             'primary':(('https://pdf.dfcfw.com/pdf/H2_AN202604101821125448_1.pdf#page=213','2025年报，PDF第213–214页','FY2025 annual report, PDF pp. 213–214'),)},
            {'id':'capex', 'heading':('资本开支：制造业务还需要为产能投入留出现金','Capital expenditure: fabrication needs cash for capacity investment'),
             'body':('台积电2026年第三季度合并经营现金流为9,197.7亿新台币，资本开支4,432.1亿新台币，自由现金流4,765.6亿新台币。相较第二季度，自由现金流增加1,892.0亿新台币，其中经营现金流增加1,364.1亿、资本开支减少527.9亿新台币。制造项目应同时评估业务产生的现金和实际设备投入，而不是仅看营收增速。单季度收付节奏仍需跨季观察。',
                     'TSMC’s Q3 2026 consolidated operating cash flow was NT$919.77 billion, capex was NT$443.21 billion, and free cash flow was NT$476.56 billion. Against Q2, free cash flow increased by NT$189.20 billion: NT$136.41 billion from higher operating cash and NT$52.79 billion from lower capex. Capacity projects therefore require assessment of both operating cash and actual equipment spending, not revenue growth alone. Quarterly payment timing warrants observation across periods.'),
             'report':'tsmc-foundry-economics','section':3,'refs':(1,),
             'primary':(('https://investor.tsmc.com/english/encrypt/files/encrypt_file/qr/phase4_reports/2026-10/f53a64fd40fc0b453f94e077e5aba8cad506f27b/3Q26%20ManagementReport.pdf#page=5','2026年三季度经营报告，PDF第5页','Q3 2026 management report, PDF p. 5'),)}
        ],
        'decision': ('将研究对象的经营周期拆成三步：核实收入的交付与验收条件；通过现金流调节表识别存货、应收和应付的影响；将经营现金流与实际资本支出对账。三步分别定位收入确认、营运资金和投资回收。若不具备分业务现金流披露，保留集团口径，不把集团数值拆分到产品。以上三个案例的币种和期间不同，不合计也不做公司优劣排名。',
                     'Separate three stages: verify delivery and acceptance conditions for revenue; use the cash-flow reconciliation to identify inventory, receivable and payable effects; and reconcile operating cash to actual capital expenditure. These distinguish revenue recognition, working capital and investment recovery. Where segment-level cash flows are unavailable, keep group data at group scope. The cases use different periods and currencies; they are not added together or ranked.'),
        'dataset': True
    },
    'energy-capacity-utilization': {
        'short': ('能源设施：容量与用量','Energy infrastructure: capacity and utilization'),
        'title': ('能源基础设施的额定容量如何转化为实际经济收益','How energy infrastructure capacity translates into economic returns'),
        'intro': ('新加坡的数据中心购买电力以提供计算服务，中国大陆的公共充电设施则向车辆交付电量。两者的客户、收入机制和计费方式不同，但都需要区分额定功率、实际运行电量及对应的采购或销售现金流。额定功率或设计能效不能独立回答投资是否回收。',
                  'Singapore data centres purchase electricity to deliver compute services, while mainland China public charging facilities deliver electricity to vehicles. Customers, revenue mechanisms and tariffs differ, but both benefit from distinguishing rated power, actual energy use, and the associated procurement or sales cash flow. Rated power or design efficiency alone cannot establish investment recovery.'),
        'cases': [
            {'id':'sg-it-load','heading':('新加坡数据中心：以实际IT用电量估算节电价值','Singapore data centres: value energy efficiency using actual IT consumption'),
             'body':('新加坡IMDA在2024年路线图中把满载时PUE不高于1.30作为全行业十年目标。研究中的独立情景假设一座10 MW IT额定容量机房全年平均电力负载率70%，年IT电量为10 × 70% × 8,760＝61,320 MWh。若全年PUE由1.45降至1.25，节电12,264 MWh；按假设采购价每千瓦时0.20新元，年度采购节省245.28万新元。该值是同样IT电量下的模型节省额，不是新加坡任一真实机房已实现的收益，也不含融资和其他费用。',
                     'Singapore’s IMDA 2024 roadmap sets a ten-year industry target of PUE at or below 1.30 at full IT load. A separate research scenario assumes a 10 MW rated IT facility with 70% average annual electrical load: 10 × 70% × 8,760 = 61,320 MWh of annual IT energy. Reducing annual PUE from 1.45 to 1.25 saves 12,264 MWh. At an assumed procurement price of SGD 0.20/kWh, annual procurement savings are SGD 2.4528 million. This is a modeled saving at unchanged IT consumption, not achieved savings from a named facility; it excludes financing and other charges.'),
             'report':'singapore-data-centre-power','section':3,'refs':(1,),
             'primary':(('https://www.imda.gov.sg/-/media/imda/files/how-we-can-help/green-dc-roadmap/green-dc-roadmap.pdf#page=8','IMDA绿色数据中心路线图，PDF第8页','IMDA Green Data Centre Roadmap, PDF p. 8'),)},
            {'id':'cn-charging','heading':('中国大陆公共快充：以实际日交付量计算经营门槛','Mainland China public charging: estimate operating break-even from delivered energy'),
             'body':('国家能源局公布的公共充电设施额定总功率由2025年11月底210 GW升至2026年11月底281 GW，增幅约33.8%；同期枪数由462.5万把增至534.1万把。实际单站经营还需另算：示例八枪站每年固定支出24万元人民币，按每度交付电量保留0.32元贡献计算，覆盖固定支出需全年75万度，即每枪日均约257度（240,000 ÷ 0.32 ÷ 8 ÷ 365，向上取整）。示例不含新增基本电费及资本回收，不是全国公共站点实际利用率。',
                     'The National Energy Administration reported public charging rated power rising from 210 GW at end-November 2025 to 281 GW at end-November 2026, up about 33.8%, while public connectors rose from 4.625 to 5.341 million. Station economics require a separate calculation. In the illustrative eight-connector site with CNY 240,000 of annual fixed costs and CNY 0.32 contribution per delivered kWh, 750,000 kWh per year covers those costs, or 257 kWh per connector per day (240,000 ÷ 0.32 ÷ 8 ÷ 365, rounded up). This scenario excludes additional demand or capacity charges and capital recovery; it is not observed nationwide utilization.'),
             'report':'china-public-fast-charging-economics','section':5,'refs':(1,2,7),
             'primary':(('https://www.nea.gov.cn/20251223/44812bebc45e4ba6b8f8e918ea86ff13/c.html','国家能源局2025年11月统计，正文第一段','NEA November 2025 statistics, first paragraph'),
                        ('https://www.nea.gov.cn/20261222/a302c83782e64c228c4007fb5c72b821/c.html','国家能源局2026年11月统计，正文第一段','NEA November 2026 statistics, first paragraph'))}
        ],
        'decision':('项目测算应先定义功率计量点和实际运行时间，再以当地合同单价计算现金效应，并分开覆盖固定支出与回收初始投入。充电站的可经营用量取决于到站车辆、订单量和共享功率；数据中心的可节约电量取决于真实IT负载及全年PUE。两种经济模型采用当地货币、不同输入和不同收入机制，不作跨市场收益比较。情景公式及其他成本假设保留在对应报告可复算工作簿。',
                     'First define the power meter boundary and actual operating time; then apply local contracted prices to cash effects and distinguish recovery of recurring costs from initial investment. Charging throughput depends on arrivals, orders and shared power. Data centre energy savings depend on actual IT load and annual PUE. Both models use local currencies, separate inputs and different revenue mechanisms; they are not a cross-market return comparison. Each report retains its scenario formulas and other cost assumptions in its workbook.'),
    },
    'singapore-consumer-store-economics': {
        'short':('新加坡消费企业：门店效率','Singapore consumer businesses: store economics'),
        'title':('新加坡线下消费企业如何衡量门店扩张与经营效率','Measuring store expansion and operating efficiency in Singapore consumer businesses'),
        'intro':('门店数量反映覆盖范围，但店网增长能否转化成新增交易、利润和经营资金，取决于实际开业时间、商品毛利、租金与排班。咖啡自提店和社区超市在新加坡的客单、消费频次与人员组织不同，适用同一经营决策框架，却不应直接把杯数与购物篮交易进行比较。',
                 'Store count measures coverage. Turning a wider network into incremental transactions, profit and operating cash depends on actual trading days, product contribution, rent and staffing. Coffee pickup stores and neighbourhood supermarkets in Singapore have different basket sizes, purchase frequencies and operating models. They share a decision framework, but cups and grocery transactions are not directly comparable.'),
        'cases': [
            {'id':'luckin','heading':('咖啡自提店：净开业之外需要追踪日均杯量','Coffee pickup stores: daily cups matter beyond net openings'),
             'body':('瑞幸在新加坡的自营门店从2025年末81家增至2026年第三季度末103家，九个月净增22家。独立单店情景采用每月固定现金支出29,024新元、每杯边际贡献2.85新元、30个营业日，计算日均保本杯数为340杯（29,024 ÷ 2.85 ÷ 30向上取整）。这些模型输入并非瑞幸店面真实财务，也没有计入开店初期投入；适合在租约、实际净收入、杯量和高峰排班已核实后重新计算。',
                     'Luckin’s Singapore self-operated store count grew from 81 at year-end 2025 to 103 at end-Q3 2026, adding 22 net stores in nine months. A separate illustrative store model uses SGD 29,024 in monthly fixed cash costs, SGD 2.85 contribution per cup and 30 trading days, producing a 340-cup daily break-even threshold (29,024 ÷ 2.85 ÷ 30 rounded up). These are not Luckin’s observed unit economics and exclude initial opening investment; recalculate once lease terms, actual net receipts, cups sold and peak-hour staffing are verified.'),
             'report':'luckin-singapore','section':6,'refs':(2,5,8),
             'primary':(('https://investor.lkcoffee.com/static-files/029480d6-bf15-461b-b430-1e2e96563359#page=5','2026年三季度业绩会实录，同一发行人镜像第5页','Q3 2026 earnings call, same issuer-hosted transcript p. 5'),
                        ('https://www.sec.gov/Archives/edgar/data/1767582/000110465926035712/lk-20251231x20f.htm','2025年报20-F，Item 4门店网络','FY2025 Form 20-F, Item 4 store network'))},
            {'id':'sheng-siong','heading':('社区超市：将新门店贡献与可比老店分开','Neighbourhood supermarkets: separate new-store growth from comparable stores'),
             'body':('昇菘新加坡门店数在2026年9月底为92家，上年同期84家。第三季度合并收入同比增长6.2%；公司分解显示新店及较新门店贡献9.1个百分点，可比老店贡献负0.5、已关闭门店负2.1、中国业务负0.2个百分点。分项合计6.3个百分点，与披露的6.2%存在舍入差异。这里的贡献采用集团收入分母，不是某一门店自身同比增幅，也不是只含新加坡的营收。应结合实际营业天数、面积与同店交易变化判断新加坡门店效率。',
                     'Sheng Siong had 92 Singapore stores at end-September 2026, compared with 84 a year earlier. Consolidated Q3 revenue grew 6.2% year on year. The disclosed contributions were +9.1 percentage points from new and comparable-new stores, −0.5 from comparable old stores, −2.1 from closures and −0.2 from China; the 6.3-point sum differs from 6.2% due to rounding. Contributions use consolidated revenue as their denominator, not each store’s own growth rate or Singapore-only revenue. Actual trading days, selling area and comparable-store transaction trends are more suitable for local productivity analysis.'),
             'report':'shengsiong','section':2,'refs':(1,),
             'primary':(('https://shengsiongcontent.s3.ap-southeast-1.amazonaws.com/wp-content/uploads/2026/10/29174535/6.1-3Q-FY-2026-Business-Update.pdf#page=7','2026年三季度业务更新，PDF第7页','Q3 FY2026 business update, PDF p. 7'),)}
        ],
        'decision':('开店评价可以分三层：按统一时点核对门店数和净开业；用各自合适的交易单位、成熟期及营业天数比较单店经营；将净回款和毛利覆盖租金、人力、物流后留下的现金与装修、设备等追加投入对账。两家公司的新加坡店网覆盖可以分别追踪，但集团财务、饮品杯量与超市购物篮不做直接合并或效率排名。',
                     'Evaluate openings in three layers: reconcile store counts and net openings on consistent dates; compare store operations with appropriate transaction units, maturity and trading days; and reconcile cash after rent, labour, logistics and product economics to fit-out and equipment investment. Track each Singapore network separately, without pooling or ranking company-wide financials, beverage cups and supermarket baskets.'),
    }
}

# Build evidence links from actual published H2 identifiers, with no hardcoded translated slugs.
def route(lang,key):
    return ('en/' if lang=='en' else '')+'topics/'+key+'/'

def content(lang,key,root,catalog,doc,docs,data_path):
    item=TOPICS[key];i=int(lang=='en')
    tr=lambda zh,en:(zh,en)[i]
    by_slug={r['slug']:r for r in catalog}
    blocks=[]
    for case in item['cases']:
        slug=case['report']; path=doc(lang,slug); raw=(docs/path/'index.html').read_text('utf8')
        article=re.search(r'<article class="prose"[^>]*>(.*?)</article>',raw,re.S)[1]
        headings=re.findall(r'<h2 id="([^"]+)">(.+?)</h2>',article)
        match=next((h for h in headings if re.match(fr'^{case["section"]:02d}\s',re.sub('<[^>]+>','',h[1]))),None)
        assert match is not None,(key,lang,slug,case['section'])
        source_links=[]
        for n in case['refs']:
            anchor='user-content-ref-'+str(n)
            assert f'id="{anchor}"' in article, (key,lang,slug,anchor)
            source_links.append(f'<a href="{escape(root+path+"#"+anchor)}">[{n}]</a>')
        primary=' · '.join(f'<a href="{escape(u)}">{escape(tr(z,a))}</a>' for u,z,a in case['primary'])
        caption=escape(tr('原研究与可复算模型','Original study and reproducible model'))
        title=escape(by_slug[slug]['_titles'][i])
        blocks.append(f'<section id="{case["id"]}"><h2>{escape(case["heading"][i])}</h2><p>{escape(case["body"][i])}</p><p class="source">{caption}{tr("：",": ")}<a href="{escape(root+path+"#"+match[0])}">{title} · {escape(tr("对应章节","relevant section"))}</a> · <a href="{escape(root+path+"#reader-resources")}">{tr("数据与工作簿","Data and workbook")}</a> {" ".join(source_links)}{tr("。",".")}</p><p class="source">{tr("原始披露","Original disclosure")}{tr("：",": ")}{primary}</p></section>')
    dataset_link=f'<p><a href="{escape(root+data_path(lang))}">{tr("半导体公司财务底表：字段和复算示例","Semiconductor financial dataset: fields and worked example")}</a></p>' if item.get('dataset') else ''
    return item['title'][i],item['intro'][i],f'''<main class="wrap rights-main" id="main" tabindex="-1"><nav class="bread" aria-label="{tr("导航路径","Breadcrumb")}"><a href="{root+doc(lang)}">{tr("首页","Home")}</a> / <a href="{root+doc(lang)}#library">{tr("研究报告","Research")}</a> / {tr("专题","Theme")}</nav><div class="rights-head"><h1>{escape(item["title"][i])}</h1><p>Weltin Shao · {tr("数据截至2026年12月","Data as of December 2026")}</p><p>{escape(item["intro"][i])}</p></div><div class="prose">{"".join(blocks)}<section id="decisions"><h2>{tr("研究方法与应用","Research method and application")}</h2><p>{escape(item["decision"][i])}</p>{dataset_link}</section></div></main>'''
