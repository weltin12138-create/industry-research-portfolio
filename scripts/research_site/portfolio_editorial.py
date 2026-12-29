"""Portfolio presentation. The guides are edited against the approved source reports,
not inferred from search metadata. Section references must resolve in each language.
Data inventory is bounded to the approved catalog and known public file types."""
import re
import geo_content
from discovery import DATA_DESCRIPTIONS, CSV_LICENSE_PATH, CC_BY_40
import json
from pathlib import Path
from html import escape,unescape
from urllib.parse import quote
from shutil import copyfile
from hashlib import sha256
import io,subprocess
from functools import lru_cache

@lru_cache(maxsize=1)
def indexed_csv(root):
    """Checkout CRLF conversion must not alter downloads relative to repository blobs.
    A source-only ZIP has no git index and already contains the source bytes."""
    try:
        ls=subprocess.run(['git','ls-files','--stage','-z'],cwd=root,capture_output=True,check=True).stdout
        refs={}
        for rec in ls.split(b'\0'):
            if not rec:continue
            info,name=rec.split(b'\t',1); path=name.decode('utf-8')
            if path.endswith('.csv') and path.startswith(('datasets/','reports/')):refs[path]=info.split()[1].decode()
        ids=list(dict.fromkeys(refs.values()))
        out=io.BytesIO(subprocess.run(['git','cat-file','--batch'],cwd=root,input=('\n'.join(ids)+'\n').encode(),capture_output=True,check=True).stdout)
        blobs={}
        for oid in ids:
            header=out.readline().split();assert header[:2]==[oid.encode(),b'blob']
            blobs[oid]=out.read(int(header[2]));assert out.read(1)==b'\n'
        return {k:blobs[v] for k,v in refs.items()}
    except (OSError,subprocess.CalledProcessError):
        return {}

def download_bytes(root,path):
    raw=path.read_bytes(); stored=indexed_csv(root).get(path.relative_to(root).as_posix())
    if stored is not None and stored.replace(b'\r\n',b'\n')==raw.replace(b'\r\n',b'\n'):return stored
    return raw


def guides(base):
    allrows={}
    for src in sorted(base.glob('*guides.tsv')):
        for line in src.read_text('utf-8-sig').splitlines():
            if not line.strip():continue
            if '|' not in line:
                slug=line.strip()
                assert slug not in allrows,slug
                allrows[slug]={'take':[]}
            else:
                sec,zh,en=line.split('|'); assert zh.strip() and en.strip()
                if sec=='M': allrows[slug]['method']=[zh,en]
                else: allrows[slug]['take'].append((int(sec),zh,en))
    return allrows

def report_guide(r,lang,heads,records,body):
    i=int(lang=='en'); text=lambda z,a:(z,a)[i]
    d=records[r['slug']]
    assert len(d['take'])==3 and len(d['method'])==2,r['slug']
    indexes={int(m[1]):(anc,re.sub('<[^>]+>','',unescape(lab))) for anc,lab in heads if (m:=re.match(r'^\s*(\d{1,2})\s+',re.sub('<[^>]+>','',unescape(lab))))}
    items=[]
    for n,zh,en in d['take']:
        anc,lab=indexes[n]
        refinement=geo_content.FINDINGS.get(r['slug'])
        item_id=''; sources=''
        if refinement and refinement[0]==n:
            _,zh,en,refnums=refinement
            item_id=' id="key-finding"'
            for number in refnums:
                anchor='user-content-ref-'+str(number)
                assert f'id="{anchor}"' in body, (r['slug'],lang,anchor)
                sources+=f' <a href="#{anchor}" aria-label="{text("资料来源","Source")} {number}">[{number}]</a>'
            if r['slug'] in geo_content.ORIGINAL_MIRRORS:
                url,z,a=geo_content.ORIGINAL_MIRRORS[r['slug']]
                sources+=f' <a href="{escape(url)}">{escape(text(z,a))}</a>'
        items.append(f'<li{item_id}><span>{escape(text(zh,en))}</span> <a href="#{escape(anc)}" aria-label="{escape(text("查看依据：","Read evidence: ")+lab)}">{text("见第","§ ")}{n:02d}{text("节","")}</a>{sources}</li>')
    from datetime import date
    updated=date.fromisoformat(r.get('updated_on','2026-12-25'))
    updated_label=(f'{updated.year}年{updated.month}月{updated.day}日' if not i else f'{updated.day} {updated:%B %Y}')
    return f'<section class="read-guide" aria-labelledby="guide-head"><h2 id="guide-head">{text("三条结论","Three findings")}</h2><ul>{"".join(items)}</ul><p class="guide-method"><strong>{text("研究方法","Method")}</strong> {escape(d["method"][i])}</p><p class="guide-updated">{text("本页更新：","Page updated: ")}<time datetime="{updated.isoformat()}">{updated_label}</time></p></section>'

FEATURED_HOOKS={
    'luckin-singapore':('新加坡的第100家店开业后，怎样判断下一家是否值得开？','After Luckin’s 100th Singapore store, what would justify another opening?'),
    'warehouse-mobile-robots':('仓库增加机器人，为什么出库速度可能不变？','Why might adding warehouse robots leave dispatch speed unchanged?'),
    'hbm-advanced-dram':('从一台AI服务器，到一张能按期交付的内存订单。','From one AI server to a memory order that can ship on time.'),
}

def tags(r,i):
    words=re.sub(r'^.*?[:：]\s*','',r['_keywords'][i],count=1)
    parts=[p.strip() for p in re.split(r'\s*[·•;；、|]\s*',words) if p.strip()]
    if len(parts)<2:parts=[p.strip() for p in re.split(r'[,，]',words) if p.strip()]
    return '<ul class="card-tags" aria-label="'+('Topics' if i else '研究标签')+'">'+''.join('<li>'+escape(p)+'</li>' for p in parts[:3])+'</ul>'

def featured(catalog,lang,root,doc):
    i=int(lang=='en'); text=lambda z,a:(z,a)[i]
    by={r['slug']:r for r in catalog}; blocks=[]
    for slug,(z,en) in FEATURED_HOOKS.items():
        r=by[slug];blocks.append(f'<article class="pick"><h3><a href="{root+doc(lang,slug)}">{escape(r["short"][i])}</a></h3><p>{escape(text(z,en))}</p></article>')
    return '<section class="featured-research" id="featured" aria-labelledby="featured-head"><div class="pick-heading"><h2 id="featured-head">'+text('精选报告','Selected studies')+'</h2><a href="#library">'+text('全部研究','All research')+'</a></div><div class="picks">'+''.join(blocks)+'</div></section>'

def about(lang,repo):
    i=int(lang=='en');text=lambda z,a:(z,a)[i]
    return f'''<section class="about-research" id="about" aria-labelledby="about-head"><h2 id="about-head">{text('关于作品集','About the portfolio')}</h2><div class="about-grid"><div><h3 id="author">Weltin Shao</h3><p>{text('对不同行业如何运营、企业如何赚钱有浓厚兴趣。独立制作行业和公司研究，并公开报告及其依据，方便读者沿着数字回到原始披露。','Focused on how industries operate and how businesses generate returns. Independent industry and company studies are published alongside their underlying evidence so readers can trace the numbers back to original disclosures.')}</p></div><div><h3>{text('研究方法','Research method')}</h3><p>{text('先定义市场、时期和比较对象，再核对公司披露与公开统计。报告将披露值、据此复算的指标和假设情景分开；工作簿保留输入与公式。','Each study defines the market, period and comparison group before checking disclosures and official statistics. Reports distinguish reported figures, derived metrics and illustrative assumptions, while workbooks retain the inputs and formulas.')}</p></div><div><h3>{text('联系与勘误','Contact and corrections')}</h3><p>{text('发现数字、链接或口径有误？可通过公开的问题页提供报告名称、对应位置及来源，或从作者主页了解其他公开项目。','Found an incorrect figure, definition or link? Use the public issue tracker with the report title, location and source, or visit the author profile for other public projects.')}</p><a href="{repo}/issues">{text('公开反馈','Public feedback')}</a> · <a href="https://github.com/weltin12138-create">{text('GitHub 主页','GitHub profile')}</a></div></div></section>'''

STD={
'semiconductor-companies':('semi','advanced-packaging-materials china-ai-chips','半导体公司财务','Semiconductor company financials'),
'ai-chip-commercialization':('semi','china-ai-chips','AI芯片商业化','AI chip commercialization'),
'ai-inference-benchmarks':('semi','semiconductor-substitution','AI推理实测','AI inference benchmarks'),
'export-control-timeline':('semi','semiconductor-substitution','出口管制时间线','Export-control timeline'),
'robotics-evidence':('embodied','industrial-humanoid-robots','机器人市场与工厂案例','Robotics markets and factory cases'),
'humanoid-components':('embodied','humanoid-components-cost','核心零部件与成本','Humanoid components and costs'),
'embodied-ai-software-evidence':('embodied','embodied-ai-model-data-software','具身模型、数据与软件','Embodied models, data and software'),
'embodied-ai-model-benchmarks':('embodied','embodied-ai-model-data-software','具身模型试验','Embodied model benchmarks')}
KIND={'standard':('标准化 CSV','Standardized CSV'),'data':('报告底表 CSV','Report data CSV'),'sources':('来源日志 CSV','Source register CSV'),'xlsx':('Excel 工作簿','Excel workbook')}
def data_catalog(lang,root,base,out,catalog,inds,doc,source_log,public_file):
    i=int(lang=='en'); text=lambda z,a:(z,a)[i]; public=base.resolve(); rows=[]; esc=escape
    by={r['slug']:r for r in catalog}
    def add(kind,sector,slugs,path,label):
        rel=path.relative_to(base); assert path.resolve().is_relative_to(public) and path.is_file()
        # Same-origin CSVs allow direct browser downloads without JS or a trip through GitHub.
        # Keep a source manifest and compare byte hashes on every build.
        if path.suffix=='.csv':
            target=out/'assets'/'data-files'/rel; target.parent.mkdir(exist_ok=True,parents=True);target.write_bytes(download_bytes(base,path))
            assert sha256(target.read_bytes()).digest()==sha256(download_bytes(base,path)).digest()
            href=root+'assets/data-files/'+quote(rel.as_posix())
        else: href=public_file(rel)
        association=' · '.join(f'<a href="{esc(root+doc(lang,s))}">{esc(by[s]["short"][i])}</a>' for s in slugs.split())
        anchor=f' id="dataset-{esc(path.stem)}"' if kind=='standard' else ''
        desc=f'<small>{esc(DATA_DESCRIPTIONS[path.stem][i])}</small>' if kind=='standard' else ''
        if kind=='standard' and path.stem==geo_content.DATASET_KEY:
            desc+=f'<small><a href="{esc(root+geo_content.dataset_path(lang))}">{text("字段、复算示例及资料来源","Fields, worked example and sources")}</a></small>'
        rows.append(f'<tr{anchor} data-asset data-sector="{esc(sector)}" data-topics="{esc(slugs)}" data-kind="{kind}"><th scope="row"><span>{esc(label)}</span><small>{esc(path.name)}</small>{desc}</th><td>{association}</td><td>{esc(KIND[kind][i])}</td><td><a download="{esc(path.name)}" href="{esc(href)}" aria-label="{esc(text("下载：","Download: ")+label+" · "+path.name)}">{text("下载","Download")}</a></td></tr>')
    note=(f'<p id="standardized-csv-license">{text("八张标准化 CSV 中，Weltin Shao 的原创编排和注释采用","For the eight standardized CSVs, Weltin Shao’s original arrangement and annotations are licensed under")} '
          f'<a href="{CC_BY_40}">CC BY 4.0</a>{text("；第三方数据仍适用原条款。",". Third-party data retain their original terms.")} '
          f'<a href="{esc(root+CSV_LICENSE_PATH)}">{text("适用文件及完整授权说明","Covered files and full license notice")}</a></p>')
    for key,(sect,slugs,z,en) in STD.items():add('standard',sect,slugs,base/'datasets'/(key+'.csv'),text(z,en))
    for r in catalog:
        slug=r['slug'];sect=r['industry'];src=(base/source_log(slug)).resolve()
        add('xlsx',sect,slug,base/'output'/r['excel'],r['short'][i])
        add('sources',sect,slug,src,text('编号来源与定位','Numbered source register'))
        for p in sorted((base/'reports'/slug/'data').glob('*.csv')):
            if p.resolve()==src:continue
            name=p.stem.replace('-',' ').replace('_',' ').strip()
            if p.name in ('data.csv','evidence.csv'):name=text('披露与研究底表','Underlying research data')
            add('data',sect,slug,p,name)
    for item in json.loads((base/'scripts/research_site/shared_workbooks.json').read_text(encoding='utf-8')):
        assert all(s in by and by[s]['industry']==item['industry'] for s in item['studies'])
        add('xlsx',item['industry'],' '.join(item['studies']),base/'output'/item['filename'],item['title'][i])
    def options(items):return '<option value="">'+text('全部','All')+'</option>'+''.join(f'<option value="{esc(str(k))}">{esc(v)}</option>' for k,v in items)
    sectors=options([(k,v[i]) for k,v in inds.items()]);topics=options([(r['slug'],r['short'][i]) for r in catalog]);types=options([(k,v[i]) for k,v in KIND.items()])
    return f'''<main id="main" class="wrap dataset-page"><nav class="bread" aria-label="{text('导航路径','Breadcrumb')}"><a href="{root+doc(lang)}">{text('首页','Home')}</a> / {text('数据目录','Data catalogue')}</nav><header><h1>{text('数据目录','Data catalogue')}</h1><p>{text('按行业、报告或文件类型查找底表。CSV 可直接下载，Excel 保留计算公式；每篇报告的来源编号在该篇内使用。','Find the tables behind a report by industry, topic or file type. Download CSVs directly or open the workbooks with formulas. Source numbers are local to each report.')}</p>{note}</header><div class="dataset-tools" hidden><label>{text('行业','Industry')}<select id="ds-industry">{sectors}</select></label><label>{text('报告主题','Report topic')}<select id="ds-topic">{topics}</select></label><label>{text('文件类型','File type')}<select id="ds-kind">{types}</select></label><label>{text('文件检索','Find a file')}<input id="ds-q" type="search" maxlength="100"></label></div><p role="status" id="ds-count"></p><div class="dataset-table-container"><table class="dataset-table"><thead><tr><th scope="col">{text('文件','File')}</th><th scope="col">{text('关联研究','Study')}</th><th scope="col">{text('类型','Type')}</th><th scope="col">{text('下载','Download')}</th></tr></thead><tbody>{''.join(rows)}</tbody></table></div><p id="ds-empty" hidden>{text('没有匹配文件。请调整筛选条件。','No files match. Change or clear the filters.')}</p><div class="dataset-actions" hidden><button type="button" id="ds-prev">{text('上一页','Previous')}</button><button type="button" id="ds-next">{text('下一页','Next')}</button><button type="button" id="ds-clear">{text('清除筛选','Clear filters')}</button></div></main>'''

