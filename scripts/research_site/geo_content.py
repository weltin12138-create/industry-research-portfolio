"""Audited, bilingual evidence guides and the semiconductor dataset pilot.

These are reading aids for the published evidence, not new report results.
The downloaded dataset and report source/PDF/workbook files are immutable.
"""
from decimal import Decimal
import csv

DATASET_KEY = 'semiconductor-companies'

# Replace one existing finding on each selected report, not add a duplicate
# section. Source numbers resolve to the already-published bibliography.
FINDINGS = {
    'byd-new-energy-vehicles': (1,
        '2026年1–11月，比亚迪公司累计新能源汽车销量为4,121,914辆，去年同期为4,182,038辆，同比减少1.44%（60,124 ÷ 4,182,038）；其中纯电动乘用车增加192,218辆，插混乘用车减少268,101辆。这里是公司产销快报的总销量，不是单一国家零售登记量。',
        'BYD reported cumulative NEV sales of 4,121,914 vehicles in January–November 2026 versus 4,182,038 a year earlier, a decline of 1.44% (60,124 ÷ 4,182,038). Battery-electric passenger cars increased by 192,218 and plug-in hybrids fell by 268,101. These are company-reported sales totals, not retail registrations in a single market.',
        (1,)),
    'tsmc-foundry-economics': (2,
        '2026年第三季度，台积电2纳米与3纳米制程分别贡献晶圆收入的8%和33%，合计41%；第二季度两者合计33%（3%＋30%），环比提高8个百分点。分母是公司晶圆收入，不是集团全部营收或晶圆出货量。',
        'In Q3 2026, 2nm and 3nm contributed 8% and 33% of TSMC wafer revenue, respectively, or 41% combined. The combined share rose eight percentage points, from 33% in Q2 (3% + 30%) to 41% in Q3. The denominator is company wafer revenue, not total consolidated revenue or wafer shipments.',
        (1,)),
    'intuitive-da-vinci-us': (1,
        '2025年美国达芬奇手术量约为201.2万例，2024年为175.7万例，增加25.5万例。普通外科同期由106.3万增至125.0万例，占新增手术量约73%（18.7 ÷ 25.5）。',
        'US da Vinci procedures rose from about 1.757 million in 2024 to 2.012 million in 2025, an increase of 255,000. General surgery rose from 1.063 to 1.250 million, accounting for about 73% of incremental procedures (187,000 ÷ 255,000).',
        (1,)),
    'luckin-singapore': (1,
        '瑞幸新加坡自营店由2025年末的81家增至2026年第三季度末的103家，九个月净增22家（103−81），增幅27.2%。公司三季度披露103家，2025年年报披露81家；两者均为新加坡自营店口径。',
        'Luckin’s self-operated stores in Singapore increased from 81 at year-end 2025 to 103 at the end of Q3 2026: 22 net additions (103 − 81), or 27.2% growth in nine months. Both endpoints refer to Singapore self-operated stores, as disclosed in the Q3 call and 2025 annual report.',
        (2,5)),
    'china-public-fast-charging-economics': (1,
        '中国大陆公共充电枪数从2025年11月底的462.5万把增至2026年11月底的534.1万把，同比增长15.5%；同期额定总功率从210吉瓦增至281吉瓦，按公布的总数复算约增33.8%（71 ÷ 210）。额定功率反映设备供给能力，不等同于实际充电电量。',
        'Mainland China public charging connectors rose from 4.625 million at end-November 2025 to 5.341 million at end-November 2026, up 15.5% year on year. Combined rated power rose from 210 to 281 GW, up approximately 33.8% using the published totals (71 ÷ 210). Rated power measures equipment capacity, not electricity delivered.',
        (1,2)),
}

# An issuer-hosted copy of the same Q3 earnings-call transcript, p. 5.
# The original bibliography link and number remain unchanged.
ORIGINAL_MIRRORS = {
    'luckin-singapore': (
        'https://investor.lkcoffee.com/static-files/029480d6-bf15-461b-b430-1e2e96563359#page=5',
        '原披露镜像（第5页）', 'Same disclosure (p. 5)')
}

def dataset_path(lang):
    return ('en/' if lang == 'en' else '') + 'data/' + DATASET_KEY + '/'

def dataset_content(lang, base, root, catalog, doc, es, license_path, cc_by, metadata_description):
    tr = lambda zh, en: (zh, en)[int(lang == 'en')]
    title = tr('半导体公司财务','Semiconductor company financials')
    description = metadata_description
    with (base/'datasets'/f'{DATASET_KEY}.csv').open(encoding='utf-8-sig',newline='') as fp:
        rows = list(csv.DictReader(fp))
    symbols = [('300236.SZ', '上海新阳', 'Shanghai Sinyang',202,10), ('688019.SH', '安集科技', 'Anji Microelectronics',201,10)]
    by_ticker = {r['ticker']:r for r in rows}
    assert len(by_ticker)==len(rows)
    compare = []; citations = []
    for ticker, zh, en, source_page, revenue_page in symbols:
        r = by_ticker[ticker]
        assert r['fiscal_year_end']=='2025-12-31' and r['currency']=='CNY' and r['unit']=='billion'
        revenue, cost = (Decimal(r[k]) for k in ('revenue','cost_of_sales_or_revenue'))
        gross = (revenue-cost)/revenue*100
        name = tr(zh,en)
        n=len(compare)+1
        compare.append(
            f'<tr><th scope="row">{es(name)} ({es(ticker)})</th>'
            f'<td>{revenue:.6f}</td><td>{cost:.6f}</td><td>{gross:.2f}%</td>'
            f'<td><a href="#source-example-{n}">[{n}]</a></td></tr>')
        citations.append(
            f'<li id="source-example-{n}">{es(name)}: '
            f'<a href="{es(r["source_url"])}#page={source_page}">{tr("2025年年度报告","2025 Annual Report")} '
            f'{tr(f"第{source_page}页：收入与成本",f"p. {source_page}: revenue and cost")}</a> · '
            f'<a href="{es(r["source_url"])}#page={revenue_page}">{tr(f"第{revenue_page}页：主要会计数据",f"p. {revenue_page}: key financial data")}</a>.</li>')
    scopes = [
        ('company / ticker','公司名称 / 证券代码','Company / security identifier'),
        ('fiscal_year_end','各公司财年期末日，不能将不同期末日当作同一报告期。','Fiscal year-end of each company; different dates should not be treated as the same period.'),
        ('currency / unit','原披露币种和金额单位；billion 表示十亿，未统一折算币种。','Reported currency and monetary unit; billion means one billion, with no common FX conversion.'),
        ('revenue / cost_of_sales_or_revenue','集团营业收入 / 营业成本。','Group revenue / cost of revenue.'),
        ('net_income_attributable / operating_cash_flow','归属于母公司股东的净利润 / 经营活动现金流量净额。','Net income attributable to owners of the parent / net cash from operating activities.'),
        ('source_id / document / source_url / source_locator','来源编号、披露文件、链接及原文定位。','Source identifier, disclosure document, URL and location.'),
        ('report / input_file / input_record','对应报告、原始底表和原始记录编号。','Associated report, underlying source table and original record number.'),
    ]
    fields=''.join(f'<dt><code>{es(f)}</code></dt><dd>{es(tr(zh,en))}</dd>' for f,zh,en in scopes)
    by_slug={r['slug']:r for r in catalog}
    studies=''.join(f'<li><a href="{es(root+doc(lang,slug))}">{es(by_slug[slug]["short"][int(lang=="en")])}</a></li>' for slug in ('advanced-packaging-materials','china-ai-chips'))
    cat=doc(lang)+'data/'
    csvurl=root+'assets/data-files/datasets/'+DATASET_KEY+'.csv'
    return title,description,f'''<main class="wrap rights-main" id="main" tabindex="-1"><nav class="bread" aria-label="{tr('导航路径','Breadcrumb')}"><a href="{root+doc(lang)}">{tr('首页','Home')}</a> / <a href="{root+cat}">{tr('数据目录','Data catalogue')}</a></nav><div class="rights-head"><h1>{title}</h1><p>{description}</p><div class="actions"><a class="button primary" href="{es(csvurl)}" download="{DATASET_KEY}.csv">{tr('下载 CSV','Download CSV')}</a><a class="button" href="{es(root+cat+'#dataset-'+DATASET_KEY)}">{tr('返回原数据条目','View original catalogue entry')}</a></div></div>
<div class="prose">
<h2 id="scope">{tr('数据范围','Data coverage')}</h2><p>{tr(f'当前底表包含{len(rows)}家公司记录，采用各自财年期末日期和原始披露币种；涉及半导体材料、芯片设计等不同经营范围。空白单元格表示底表未提供该值，不代表零。集团财务不能直接用于推断某个产品线的经营数据。',f'The current file contains {len(rows)} company records spanning businesses such as semiconductor materials and chip design. Each uses its own fiscal year-end and reporting currency. Blank cells denote missing values, not zero. Group financials do not establish the financial performance of an individual product line.')}</p>
<h2 id="example">{tr('复算示例：同财年、同币种的集团毛利率','Worked example: group gross margins in the same fiscal year and currency')}</h2>
<p>{tr('以半导体材料研究所引用的上海新阳和安集科技为例，两家公司财年均截至2025年12月31日，底表金额单位为十亿元人民币。将营业收入减去营业成本，再除以营业收入，可以直接用下载的 CSV 复算集团毛利率。下表金额显示六位小数，计算采用底表完整精度。','Shanghai Sinyang and Anji Microelectronics both appear in the semiconductor materials research. Both fiscal years end on 31 December 2025, and the CSV amounts are in CNY billions. Gross margin is (revenue − cost of revenue) ÷ revenue. Amounts below display six decimals; margins use the full precision of the downloadable CSV.')}</p>
<div class="table-wrap" role="region" tabindex="0" aria-label="{tr('集团毛利率对照表，可横向滚动','Group gross margin comparison; scroll horizontally if needed')}"><table><caption>{tr('2025财年；金额单位：十亿元人民币','FY2025; monetary unit: CNY billion')}</caption><thead><tr><th scope="col">{tr('公司','Company')}</th><th scope="col">{tr('营业收入','Revenue')}</th><th scope="col">{tr('营业成本','Cost of revenue')}</th><th scope="col">{tr('毛利率','Gross margin')}</th><th scope="col">{tr('来源','Source')}</th></tr></thead><tbody>{''.join(compare)}</tbody></table></div>
<p>{tr('以上毛利率反映各公司整体的产品及服务收入与成本组合。若要比较先进封装材料的产品毛利率，应进一步使用同一产品范围的分部披露；本底表的集团数据不能替代该口径。','These margins reflect each group’s overall product and service mix. Comparing the gross margins of advanced packaging materials requires segment disclosure on the same product scope; group data cannot substitute for it.')}</p>
<ol aria-label="{tr('示例资料来源','Example sources')}">{''.join(citations)}</ol>
<h2 id="fields">{tr('字段说明','Field definitions')}</h2><dl>{fields}</dl>
<h2 id="related-research">{tr('相关研究','Related research')}</h2><ul>{studies}</ul>
<h2 id="license">{tr('引用与授权','Citation and licensing')}</h2><p>{tr('Weltin Shao：《半导体公司财务底表》，Weltin Research。引用时同时保留对应行的原始披露出处、财年和币种。','Weltin Shao. Semiconductor company financials. Weltin Research. When citing a data row, retain its original disclosure, fiscal year and currency.')}</p>
<p>{tr('Weltin Shao 对该标准化 CSV 的原创编排和注释采用','Weltin Shao’s original arrangement and annotations in this standardized CSV are licensed under')} <a href="{cc_by}">CC BY 4.0</a>{tr('；第三方数据仍适用原条款。','. Third-party data retain their original terms.')} <a href="{es(root+license_path)}">{tr('完整授权说明','Full license notice')}</a></p>
</div></main>'''
