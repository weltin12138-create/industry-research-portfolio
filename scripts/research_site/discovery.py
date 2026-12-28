"""Evidence-backed discovery metadata for the public portfolio. No analytics or external scripts."""
import csv
from datetime import date
from html import escape
from urllib.parse import quote

# This is public Google Search Console HTML-tag proof for this exact property, not an API credential.
VERIFIED_HOME = 'https://weltinresearch.cn/'
GSC_META = '<meta name="google-site-verification" content="cGERce8mzO8wPPqtjk65rD4iZ38mKpR9FGKCya9cx1Q">'
# Public HTML-tag proof for the same Bing Webmaster Tools property.
BING_META = '<meta name="msvalidate.01" content="B125BC3DCD3BDEB3291EA76E27ECFCB5">'
DATA_DESCRIPTIONS = {
 'semiconductor-companies': ('按公司、报告期和披露币种整理收入、成本、净利润和经营现金流。','Revenue, cost, net income and operating cash flow by company, reporting period and reported currency.'),
 'ai-chip-commercialization': ('区分 AI 芯片公司的公开披露、复算结果与数值上下限。','Disclosures, calculated measures and numerical bounds for AI chip companies, distinguished by evidence type.'),
 'ai-inference-benchmarks': ('同一模型下，不同并发量和硬件平台的离线解码吞吐量近似读数。','Approximate offline decoding throughput readings across hardware platforms and concurrency levels for the same model.'),
 'export-control-timeline': ('按文书梳理出口管制规则、立法进程与公开表态，区分公布和生效时间。','Document-level chronology of export controls, legislative proceedings and public statements, distinguishing publication and effective dates.'),
 'robotics-evidence': ('机器人市场统计、工厂部署记录及企业财务资料，区分试点、合同和实际运行。','Robotics market statistics, factory deployment records and company financial evidence, distinguishing pilots, contracts and actual operations.'),
 'humanoid-components': ('零部件采购、成本、产销与供应商披露；保留集团和产品层面的统计口径。','Component procurement, costs, production, sales and supplier disclosures with group and product-level scopes preserved.'),
 'embodied-ai-software-evidence': ('具身模型试验、数据采购、研发投入及软件服务经营记录。','Evidence on embodied-model tests, data procurement, R&D spending and software services.'),
 'embodied-ai-model-benchmarks': ('按具身机器人平台和训练数据量对照试验结果，同时记录试次、成功次数和来源位置。','Trial outcomes across robot embodiments and training-data volumes, with trial counts, successes and source locations.')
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
        datasets.append(entry)
    return {'@type':'DataCatalog','name':'Research data catalogue' if lang=='en' else '研究数据目录','url':url,'dataset':datasets}
