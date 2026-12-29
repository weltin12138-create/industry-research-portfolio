"""Evidence-backed discovery metadata for the public portfolio. No analytics or external scripts."""
import csv
import geo_content
from datetime import date
from html import escape
from urllib.parse import quote

# This is public Google Search Console HTML-tag proof for this exact property, not an API credential.
VERIFIED_HOME = 'https://weltinresearch.cn/'
GSC_META = '<meta name="google-site-verification" content="cGERce8mzO8wPPqtjk65rD4iZ38mKpR9FGKCya9cx1Q">'
# Public HTML-tag proof for the same Bing Webmaster Tools property.
BING_META = '<meta name="msvalidate.01" content="B125BC3DCD3BDEB3291EA76E27ECFCB5">'
# Public Baidu Search Resource Platform HTML-tag proof for this exact user-owned domain.
BAIDU_META = '<meta name="baidu-site-verification" content="codeva-0gpnHAKeif">'

# This is the complete licensed set, not a default for later files or reports.
CSV_LICENSE_KEYS_V1 = frozenset({
    'semiconductor-companies',
    'ai-chip-commercialization',
    'ai-inference-benchmarks',
    'export-control-timeline',
    'robotics-evidence',
    'humanoid-components',
    'embodied-ai-software-evidence',
    'embodied-ai-model-benchmarks',
})
CSV_LICENSE_PATH = 'data/standardized-csv-license-v1.txt'
CC_BY_40 = 'https://creativecommons.org/licenses/by/4.0/'
DATA_DESCRIPTIONS = {
 'semiconductor-companies': ('按公司和财年整理半导体企业的集团收入、营业成本、归母净利润和经营现金流。每行保留报告币种、金额单位和财务报表出处，便于回查同一口径的指标。','Revenue, cost, net income and operating cash flow by company, reporting period and reported currency.'),
 'ai-chip-commercialization': ('整理寒武纪、壁仞和地平线的客户收入、产品销售、授权业务与现金流。每项注明披露期间和业务范围，并区分原始披露、复算结果及数值上下限。','Disclosures, calculated measures and numerical bounds for AI chip companies, distinguished by evidence type.'),
 'ai-inference-benchmarks': ('比较同一模型在两种硬件平台、三档并发量下的离线解码吞吐。数值来自原图的近似读数，以每台解码设备每秒输出的词元数表示，另列设备数和测试假设。','Approximate offline decoding throughput readings across hardware platforms and concurrency levels for the same model.'),
 'export-control-timeline': ('逐份记录半导体出口管制相关的官方规则、立法程序和公开表态。表内区分文件发布日与生效日，列出发布机关、适用范围和截至核对时的状态，并链接原文。','Document-level chronology of export controls, legislative proceedings and public statements, distinguishing publication and effective dates.'),
 'robotics-evidence': ('将机器人行业安装数据、客户工厂的部署记录和企业集团财务分列。每行标明主体、期间、单位和来源，区分试点、已签合同、实际作业量与未来部署意向。','Robotics market statistics, factory deployment records and company financial evidence, distinguishing pilots, contracts and actual operations.'),
 'humanoid-components': ('汇集人形机器人核心零部件的采购金额、生产及销售数量、成本和供应商披露。每条记录保留原单位和业务阶段，区分集团采购额与特定产品的销售成本。','Component procurement, costs, production, sales and supplier disclosures with group and product-level scopes preserved.'),
 'embodied-ai-software-evidence': ('整理具身智能模型试验、训练数据采购、研发投入、软件服务经营与接口费率。表内保留主体、统计期间和原始出处，区分采购合同、已披露财务结果和报价。','Evidence on embodied-model tests, data procurement, R&D spending and software services.'),
 'embodied-ai-model-benchmarks': ('对照同一具身智能模型在两种机器人平台、四档联合训练数据量下的试验结果。逐项列出训练小时、任务数、总试次与成功次数，可据此复算表中的成功率。','Trial outcomes across robot embodiments and training-data volumes, with trial counts, successes and source locations.')
}

def modified(record):
    # An explicit editorial record, never the report cutoff, scrape time or build date.
    stamp=record.get('updated_on')
    if stamp and date.fromisoformat(stamp).isoformat()!=stamp:
        raise ValueError(f'Invalid substantive update date: {stamp!r}')
    return stamp

def author(canon,lang):
    return {'@type':'Person','@id':canon+'#author','name':'Weltin Shao',
            'url':canon+('en/' if lang=='en' else '')+'#author'}

def citation(lang,title,month,url):
    if lang=='zh':
        return f'Weltin Shao：《{title}》，Weltin Research，数据截至 {month}。{url}'
    return f'Weltin Shao. {title.rstrip(".")}. Weltin Research. Data as of {month}. {url}'

def cite_block(lang,title,month,url):
    text=citation(lang,title,month,url)
    name,copy=('引用本报告','复制引用') if lang=='zh' else ('Cite this report','Copy citation')
    return (f'<section id="cite" class="report-citation" aria-labelledby="cite-heading"><h2 id="cite-heading">{name}</h2>'
            f'<p id="citation-text" dir="auto">{escape(text)}</p><button type="button" data-copy-citation hidden>{copy}</button>'
            '<span class="citation-status" role="status"></span></section>')

def dataset_catalog(lang,canon,base,repo,standards):
    langroot='en/' if lang=='en' else ''
    url=canon+langroot+'data/'; datasets=[]
    for key,(sector,slugs,zh,en) in standards.items():
        path=base/'datasets'/(key+'.csv')
        with path.open(encoding='utf-8-sig',newline='') as fp:
            rows=list(csv.DictReader(fp))
        if not rows or any(not row['source_url'].startswith(('http://','https://')) or not row['input_file'] for row in rows):
            raise ValueError(f'Missing row provenance in {path.name}')
        source_files=sorted({row['input_file'] for row in rows})
        if any(not p.startswith('reports/') or not (base/p).is_file() or not (base/p).resolve().is_relative_to(base.resolve()) for p in source_files):
            raise ValueError(f'Invalid source-table path in {path.name}')
        entry={'@type':'Dataset','@id':canon+'data/#dataset-'+key,'url':url+'#dataset-'+key,
               'name':en if lang=='en' else zh,'description':DATA_DESCRIPTIONS[key][int(lang=='en')],
               'creator':author(canon,lang),'isBasedOn':[repo+'/blob/main/'+quote(p) for p in source_files],
               'distribution':{'@type':'DataDownload','encodingFormat':'text/csv',
                               'contentUrl':canon+'assets/data-files/datasets/'+key+'.csv'}}
        if key == geo_content.DATASET_KEY:
            # Preserve the historic catalogue anchor and shared identity, but
            # make the dedicated descriptive landing page the Dataset URL.
            entry['url']=canon+geo_content.dataset_path(lang)
            entry['sameAs']=entry['url']
        if key in CSV_LICENSE_KEYS_V1:
            entry['license']=canon+CSV_LICENSE_PATH
        datasets.append(entry)
    return {'@type':'DataCatalog','name':'Research data catalogue' if lang=='en' else '研究数据目录','url':url,'dataset':datasets}
