"""Build both languages from paired text and source tables. Requires Python 3.10+ and reportlab."""
from pathlib import Path
import os, csv, re, math, shutil
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from xml.sax.saxutils import escape
ROOT=Path(__file__).resolve().parents[1]
for key,font in [('C','msyh.ttc'),('D','msyhbd.ttc'),('A','arial.ttf'),('B','arialbd.ttf')]:
    fm.registerFont(TTFont(key,os.getenv('RESEARCH_FONT_'+key,'C:/Windows/Fonts/'+font)))
W,H=A4
L=43
M=W-2*L
navy='#102A40'; ink='#233A4B'; grey='#52697B'; light='#D0DFE5'; snow='#F0F5F7';white='#FFFFFF';amber='#A74828'
def pick(z,e):return e if en else z
def tr(t):return t.split('~')[-1 if en else 0]
def rect(x,y,w,h,c):
    pdf.setFillColor(HexColor(c));pdf.rect(x,H-y-h,w,h,fill=1,stroke=0)
def line(x,y,a,b,c=light,w=.55):
    pdf.setStrokeColor(HexColor(c));pdf.setLineWidth(w);pdf.line(x,H-y,a,H-b)
def width(s,f,size):return fm.stringWidth(s,f,size)
def put(x,y,s,sz=10,c=ink,f=None,align='l',bound=None):
    f=f or reg
    if bound:sz=min(sz,sz*bound/max(1,width(s,f,sz)))
    pdf.setFont(f,sz);pdf.setFillColor(HexColor(c))
    {'l':pdf.drawString,'r':pdf.drawRightString,'c':pdf.drawCentredString}[align](x,H-y-sz,s)
def wrap(s,f,sz,w):
    tokens=re.findall(r"[A-Za-z0-9?$%'’.,/+()\-]+|\s+|.",s)
    rows=[]; cur=''
    for t in tokens:
        if width(cur+t,f,sz)>w and cur:
            if t[0] in '，。；？、）”！：%.,' and len(cur)>1:
                i=len(cur)-1
                while i>1 and cur[i-1].isascii() and cur[i-1].isalnum():i-=1
                rows.append(cur[:i].rstrip());cur=cur[i:]+t
            else:rows.append(cur.rstrip());cur=t.lstrip()
        else:cur+=t
    if cur.strip():rows.append(cur.strip())
    if len(rows)>1 and len(rows[-1])<5:
        prev=rows[-2]
        if en and ' ' in prev:
            first,tail=prev.rsplit(' ',1)
            if width(tail+' '+rows[-1],f,sz)<=w:
                rows[-2:]=[first,tail+' '+rows[-1]]
        elif not en and len(prev)>8 and w>200 and not any(c.isascii() for c in prev[-5:]) and prev[-4] not in '，。？':
            rows[-2:]=[prev[:-4],prev[-4:]+rows[-1]]
    return rows
def para(t,y,sz,ld,c=ink,f=None,x=L,w=M,paint=True):
    for s in wrap(t,f or reg,sz,w):
        if paint:put(x,y,s,sz,c,f)
        y+=ld
    return y
def click(url,x,y,w,h):
    box=(x,H-y-h,x+w,H-y)
    if url.startswith('https:'):pdf.linkURL(url,box,relative=0,thickness=0)
    else:pdf.linkRect('',url,box,relative=0,thickness=0)
def marker(n,title):
    pdf.bookmarkPage('pg'+str(n));pdf.addOutlineEntry(f'{n:02}  '+title,'pg'+str(n))
def head(n,label):
    rect(L,29,21,3,accent)
    put(L+29,24,'SEMICONDUCTORS    /    PRIVATE MARKETS',8,navy,'B')
    put(W-L,22,label,9,accent,bold,'r')
    line(L,45,W-L,45)
    line(L,794,W-L,794)
    put(L,805,author+'     /     '+topic,8,grey)
    put(W-L-77,805,pick('目录','Contents'),8,accent,bold,'r')
    click('pg2',W-L-130,802,55,18)
    put(W-L,804,f'{n:02}   /   16',9,navy,'B','r')
def cover():
    marker(1,topic)
    rect(0,0,W,H,navy)
    put(L,43,'GUANQI SHAO     /     INDUSTRY RESEARCH',10,white,'B')
    put(W-L,43,'SEMICONDUCTORS    '+('02' if ai else '01'),10,mint,'B','r')
    line(L,69,W-L,69,'#557083')
    put(L,113,pick('一级市场行业研究     /     半导体','PRIVATE EQUITY & VENTURE CAPITAL'),12,mint,bold)
    put(L,149,topic,36 if en else 39,white,bold,bound=M)
    para(subtitle,213,16.5,25,'#D3E2EA',reg,w=M-5)
    def iso(i,j,h):return W/2+(i-j)*12.4,514+(i+j-16)*5.85-h
    def shape(pts,c,stroke,weight):
        p=pdf.beginPath();p.moveTo(pts[0][0],H-pts[0][1])
        for x,y in pts[1:]:p.lineTo(x,H-y)
        p.close();pdf.setLineWidth(weight);pdf.setFillColor(HexColor(c));pdf.setStrokeColor(HexColor(stroke));pdf.drawPath(p,fill=1,stroke=1)
    def layer(a,b,r,s,h,depth,tone):
        def face(items,c,edge):shape([iso(*p) for p in items],c,edge,.7)
        face([(a,s,h),(r,s,h),(r,s,h-depth),(a,s,h-depth)],'#173F57',tone)
        face([(r,b,h),(r,s,h),(r,s,h-depth),(r,b,h-depth)],'#0B2034',tone)
        face([(a,b,h),(r,b,h),(r,s,h),(a,s,h)],'#13364E',tone)
    def trace(i,j,k,l,h,c,w=.48):line(*iso(i,j,h),*iso(k,l,h),c,w)
    for h in ([-49,-12] if ai else [-58,0,58]):
        layer(-1,-1,17,17,h,9,'#6695AD')
        for i in range(17):
            trace(i,0,i,16,h,'#38677C');trace(0,i,16,i,h,'#38677C')
        for i in range(1,16,2):
            for j in range(1,16,2):
                x,y=iso(i,j,h);pdf.setFillColor(HexColor(mint));pdf.circle(x,H-y,1.15,fill=1,stroke=0)
        for i in range(1,8):
            trace(i,16,i,12+i*.35,h,mint,.74);trace(16,i,12+i*.35,i,h,mint,.74)
    for a,b,r,s in ([(2,3,9,13),(10,3,14,7),(10,9,14,13)] if ai else [(3,4,13,12)]):
        h=37 if ai else 111
        layer(a,b,r,s,h,18,mint)
        for i in range(a*2+1,r*2):trace(i*.5,b+.25,i*.5,s-.25,h,mint,.5)
        for j in range(b+1,s):trace(a+.2,j,r-.2,j,h,'#5D90A4',.55)
    line(L,711,W-L,711,'#557083')
    put(L,735,pick('作者','AUTHOR'),9,mint,bold);put(L,757,author,15,white,bold)
    put(W-L,735,pick('数据截止日','DATA AS OF'),9,mint,bold,'r')
    put(W-L,757,pick('2026 年 12 月 1 日','1 December 2026'),14,white,bold,'r')
    pdf.showPage()
def fin(foreign):
    rows=[pick(['公司','财年末' if foreign else '收入','同比','毛利率','经营现金流率'],['Company','FY end' if foreign else 'Sales','Growth','Gross margin','OCF margin'])]
    for r in records:
        if (r['currency']!='CNY')!=foreign:continue
        rv=float(r['revenue_bn']);cost=float(r.get('cost_of_sales_bn') or r.get('cost_of_revenue_bn'))
        key=int(r['source_id'][1:])
        name=r['company'] if en or foreign else zhNames[key-1]
        rows.append([name,r['fy_end'][:7] if foreign else f'{rv*1000:,.1f}',f"{float(r['revenue_growth_pct']):.1f}%",f"{100*(1-cost/rv):.1f}%",f"{100*float(r['operating_cash_flow_bn'])/rv:.1f}%"])
    return rows
def returns():
    heads=pick('退出持股' if ai else '变现折扣','Exit stake' if ai else 'Haircut')
    levels=([1200,1800,2000,2500,3000] if ai else [600,900,1125,1200,1500])
    rows=[[heads]+[f'{i:,}' for i in levels]]
    for rate in ([.05,.064,.08,.10] if ai else [0,.10,.20,.30]):
        rows.append([f'{rate:.1%}']+[f'{v*(rate/50 if ai else (1-rate)*.08/30):.2f}x' for v in levels])
    return rows
def table(t,y,k,draw,style=''):
    n=len(t[0]); assert all(len(x)==n for x in t),t
    numeric=[all(re.fullmatch(r'[-\d%,.x]+',r[i]) for r in t[1:]) for i in range(n)]
    if style in ('global','domestic'):ratios=[.29,.16,.145,.18,.225]
    elif style=='returns':ratios=[.20]+[.16]*5
    elif n==3:ratios=[.23,.35,.42] if not numeric[1] else [.34,.19,.47]
    elif n==4:ratios=[.37,.20,.20,.23] if numeric[1] else [.195,.26,.295,.25]
    elif n==5:ratios=[.29,.18,.18,.175,.175]
    else:ratios=[.23]+[.154]*5
    sizes=[v*M for v in ratios]
    fs=(9.55 if en else 9.65)*k; ld=fs*1.39
    for i,r in enumerate(t):
        cols=[wrap(v,bold if i==0 or j==0 else reg,fs,sizes[j]-13) for j,v in enumerate(r)]
        ht=max(map(len,cols))*ld+12*k
        if draw:
            rect(L,y,M,ht,navy if i==0 else (snow if i%2 else white))
            x=L
            for j,rr in enumerate(cols):
                right=numeric[j] or (style in ('global','domestic','returns') and j>0)
                color=white if not i else (amber if r[j].startswith('-') and numeric[j] else ink)
                if style=='returns' and j and i and float(r[j][:-1])>=3:
                    rect(x,y,sizes[j],ht,tint);color=accent
                for h,v in enumerate(rr):
                    put(x+sizes[j]-7 if right else x+7,y+(ht-len(rr)*ld)/2+h*ld,v,fs,color,bold if i==0 or j==0 else reg,'r' if right else 'l',sizes[j]-12)
                x+=sizes[j]
            line(L,y+ht,W-L,y+ht)
        y+=ht
    return y
def chart(name,y,k,draw,save=False):
    svg=[]
    def bar(x,a,w,h,c):
        if draw:rect(L+x,y+a,w,h,c)
        svg.append(f'<rect x="{x}" y="{a}" width="{w}" height="{h}" fill="{c}"/>')
    def txt(x,a,v,c=ink,sz=10,align='l'):
        if draw:put(L+x,y+a,v,sz,c,reg,align)
        anc='start' if align=='l' else 'end'
        svg.append(f'<text x="{x}" y="{a+sz}" text-anchor="{anc}" font-size="{sz}" fill="{c}">{escape(v)}</text>')
    if name=='mix':
        labels=pick(['产品解决方案','授权与服务'],['Products','Licensing and services']) if ai else pick(['电镀液及配套试剂','光刻胶及配套试剂'],['Plating and reagents','Resist and reagents'])
        vals=[[46.4,34.5],[92,94.5]] if ai else [[44.82,38.79],[22.21,35.51]]
        for j,c in enumerate(['#8EA4B4',accent]):
            bar(145+j*92,6,12,8,c);txt(163+j*92,3,str(2024+j),grey,9)
            for i,pair in enumerate(vals):
                a=31+i*53+j*19
                if not j:txt(0,a+8,labels[i])
                w=pair[j]*(3.18 if ai else 6.8)
                bar(145,a,w,12,c);txt(151+w,a-1,f'{pair[j]:.2f}%',ink,9.4)
        ht=130
    elif name=='cohort':
        for i,(nm,v) in enumerate(zip(pick(['四家新增大客户','前五名中的长期客户','其他客户'],['Four new accounts','Long-term top-five buyer','All others']),[4522.1783,1238.1264,736.891498])):
            a=10+40*i;txt(0,a,nm);w=250*v/4522.1783;bar(143,a,w,14,[accent,'#597F9A','#899FAD'][i]);txt(M-5,a,f'{v:,.1f}   ({v/64.97196198:.1f}%)',navy,10,'r')
        ht=126
    elif name=='bridge':
        labels=pick(['合并净利润','存货变动','经营性应收','经营性应付','其他调整','经营现金流'],['Net profit','Inventory','Receivables','Payables','Other items','Operating CF'])
        vals=[2058.487389,-3303.343838,-325.758109,371.513912] if ai else [109.260109,-53.01148,-395.510695,158.841056]
        ocf=-498.398137 if ai else -100.634402
        vals.extend([ocf-sum(vals),ocf])
        level=0; scale=310/(3900 if ai else 510);z=140+(1670 if ai else 365)*scale
        bar(z,4,.65,163,'#8FA4AF')
        for i,(nm,v) in enumerate(zip(labels,vals)):
            a=9+27*i
            if i==5:level=0
            start=z+scale*level;level+=v;end=z+scale*level
            txt(0,a,nm);bar(min(start,end),a,abs(end-start),14,navy if i in (0,5) else (accent if v>0 else amber))
            if i<4:bar(end,a+14,.6,13,'#7992A5')
            txt(M-2,a,format(v,',.1f' if i in (0,5) else '+,.1f'),navy,10,'r')
        ht=172
    if save:
        p=report/'assets'/(name+'.'+lang+'.svg')
        p.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="1020" height="{ht*2}" viewBox="-2 0 {M+4} {ht}" font-family="Arial,Microsoft YaHei,sans-serif"><rect x="-2" width="100%" height="100%" fill="white"/>'+''.join(svg)+'</svg>',encoding='utf8')
    return y+ht
def toc(y,paint):
    if paint:
        line(L,y,W-L,y,accent,1)
        put(L,y+9,pick('目录','Contents'),11,accent,bold)
        for i,(_,short,_) in enumerate(pages[1:]+[('',pick('资料来源','Sources'),'')]):
            x=L+(i//5)*173;yy=y+34+(i%5)*19
            put(x,yy,f'{i+3:02}',9,accent,'B')
            put(x+21,yy,short,9,navy,reg,bound=146)
            click('pg'+str(i+3),x,yy,161,15)
    return y+130
def drawpage(blocks,k,draw):
    y=64
    for what,s in blocks:
        if what=='title':
            y=para(s,y,20.4*k,27.6*k,navy,bold,paint=draw)+15*k
        elif what=='!':
            y=para(s,y,12.3*k,19.5*k,accent,bold,paint=draw)+18*k
        elif what=='+':
            y=para(s,y,12.2*k,17*k,navy,bold,paint=draw)+6*k
        elif what=='#':
            if draw:line(L,y,W-L,y,accent,1.1)
            y=para(s,y+8,10.2*k,14.5*k,navy,bold,paint=draw)+8*k
        elif what=='>':
            start=y
            y=para(s,y,10.5*k,16.7*k,navy,bold,L+13,M-15,draw)
            if draw:rect(L,start+2,2.5,y-start-4,accent)
            y+=6
        elif what=='toc':y=toc(y,draw)
        elif what=='chart':y=chart(s,y,k,draw)+12*k
        elif what=='table':y=table(s[0],y,k,draw,s[1])+18*k
        else:y=para(s,y,10.95*k,18*k,ink,reg,paint=draw)+16*k
    return y
def mdtable(rows):
    return '\n'.join('| '+' | '.join(r)+' |' for r in [rows[0],['---']*len(rows[0]),*rows[1:]])
def build():
    global pdf,pages,reg,bold,topic,subtitle,author,accent,mint,tint,zhNames,lang
    reg,bold=pick(('C','D'),('A','B'))
    accent,mint,tint=('#2259A4','#80C9FF','#DCEAFB') if ai else ('#006D68','#70E1CE','#D3F0EA')
    topic=pick('国产 AI 芯片与加速器','China’s AI Chips and Accelerators') if ai else pick('先进封装材料','Advanced Packaging Materials')
    subtitle=pick('从集群验收到现金回收的项目筛选','Underwriting deployment, customer acceptance and cash recovery') if ai else pick('从产线认证到持续采购的投资判断','From production qualification to repeat orders and exit value')
    author=pick('邵观奇','Guanqi Shao')
    zhNames=('寒武纪 海光信息 景嘉微 云天励飞 芯原股份 复旦微电 瑞芯微 全志科技 地平线 黑芝麻智能 壁仞科技' if ai else '华海诚科 德邦科技 飞凯材料 上海新阳 安集科技 晶瑞电材 联瑞新材 艾森股份').split()
    lang=pick('zh','en');file=report.name+'-report-'+lang+'.pdf'
    pdf=canvas.Canvas(str(ROOT/'output'/file),pagesize=A4,pageCompression=1)
    pdf.setTitle(topic+' | '+subtitle);pdf.setAuthor(author);pdf.setSubject('Semiconductor industry research / PE & VC')
    pages=[]
    for entry in (report/'research.txt').read_text(encoding='utf8').strip().split('@')[1:]:
        title,*content=entry.strip().splitlines()
        short,long=map(tr,title.split('^'))
        pages.append((long,short,content))
    assert len(pages)==14
    cover()
    url='https://github.com/weltin12138-create/industry-research-portfolio/raw/main/output/'
    excel=('china_ai_chips_' if ai else '')+'company_comparison.xlsx'
    md=['# '+topic+' / '+subtitle,pick('**中文**  |  [English](README.en.md)','[中文](README.md)  |  **English**'),author+pick('　　半导体行业研究　　数据截至 2026 年 12 月 1 日','   /   Semiconductor research   /   Data as of 1 December 2026'),f'[中文 PDF]({url}{report.name}-report-zh.pdf) · [English PDF]({url}{report.name}-report-en.pdf) · [Excel]({url}{excel}) · ['+pick('来源日志','Source log')+'](source_log.csv) · ['+pick('公司比较','Company profiles')+'](company_comparison.csv)']
    count=0
    for n,(title,short,lines) in enumerate(pages,2):
        marker(n,short);head(n,short)
        blocks=[('title',title)]
        md.extend([f'<a name="section-{n}"></a><a name="user-content-section-{n}"></a>',f'## {n-1:02}　'+short+' / '+title])
        for row in lines:
            if not row:continue
            tag=row[0];v=tr(row[1:])
            if tag=='|':
                if blocks[-1][0]!='table':blocks.append(('table',([],'')))
                blocks[-1][1][0].append(tr(row).lstrip('|').split('|'))
                continue
            if blocks[-1][0]=='table' and not blocks[-1][1][1]:md.append(mdtable(blocks[-1][1][0]))
            if tag==':':
                ids,note=row[1:].split('^')
                ids=ids.split(',') if ids else []
                refs=' '.join(f'[[{num}]](#user-content-ref-{num})' for num in ids)
                md.append('*'+pick('资料与口径　','Sources and notes  ')+refs+' '+tr(note)+'*')
                continue
            if tag=='%':
                if v=='toc':
                    blocks.append(('toc',''))
                    md.append(' · '.join(f'[{sh}](#user-content-section-{j})' for j,(_,sh,_) in enumerate(pages[1:],3)))
                elif v in ('global','domestic','returns'):
                    rows=returns() if v=='returns' else fin(v=='global')
                    blocks.append(('table',(rows,v)));md.append(mdtable(rows))
                else:
                    chart(v,0,1,False,True)
                    blocks.append(('chart',v));md.append(f'![{blocks[-2][1]}](assets/{v}.{lang}.svg)')
            elif tag in '!+#>':
                if tag=='#':
                    count+=1;v=pick('图表 ','Exhibit ')+f'{count:02}    '+v
                    if lines[lines.index(row)+1]=='%returns':v+=pick('（列为股权价值，人民币百万元）',' (RMB m)')
                blocks.append((tag,v))
                md.append({'+':'### '+v,'#':'**'+v+'**','!':'**'+v+'**','>':'> '+v}[tag])
            else:blocks.append(('p',tr(row)));md.append(tr(row))
        k=1.15 if en else 1.16
        while drawpage(blocks,k,False)>740 and k>.77:k-=.0125
        y=drawpage(blocks,k,True)
        print(n,round(k,2),int(y),end=' / ')
        assert y<744,(n,title,y)
        x=L
        line(L,752,W-L,752)
        label=pick('资料与口径','Sources and notes')
        put(x,757,label,8.1,grey,bold);x+=width(label,bold,8.1)+8
        for num in ids:
            q=f'[{num}]';put(x,757,q,8.35,accent,'B')
            click(refsById[int(num)]['url'],x,755,18,14)
            x+=width(q,'B',8.35)+6
        assert para(tr(note),770,8.35,10.3,grey)<793
        if n==2:
            memo='\n\n'.join(md[0:4]+md[5:-2]+[md[-1].replace('#user-content-',pick('README.md','README.en.md')+'#user-content-')])
        pdf.showPage()
    print(file)
    label=pick('资料来源与查阅说明','Sources and reading notes')
    marker(16,label);head(16,pick('附录','Appendix'))
    put(L,63,label,22,navy,bold)
    para(pick('点击条目可打开原始资料。正文页码按 PDF 文件顺序计算。未注明发布日期的技术网页仅用于说明产品功能。','Select a source to open it. Page references count from the first PDF page. Undated product pages describe functions only.'),101,10.4,15,grey)
    md.append('## '+label)
    for i,r in refsById.items():
        y=145+(i-1)*(28.5 if ai else 26.5)
        name=r['organization_or_company']
        if not en and i<=len(zhNames):name=zhNames[i-1]+'   '+name
        title=r['title'].replace('Form 10-K for fiscal year ended','10-K  /').replace('Form 20-F for fiscal year ended','20-F  /')
        put(L,y,f'[{i:02}]',9,accent,'B')
        put(L+32,y,name,9.15,navy,bold,bound=193)
        put(L+235,y,title,9,accent,reg,bound=M-237)
        line(L,y+18,W-L,y+18)
        click(r['url'],L,y-3,M,20)
        md.append(f'<a name="ref-{i}"></a><a name="user-content-ref-{i}"></a>\n\n[{i}] [{name} — {title}]({r["url"]})  '+r['published_date'])
    note=pick('年报与公告为公司披露，技术资料仅说明产品用途。未披露的客户名称、市场份额及国产化率未纳入测算。相关文件的发布日期、链接与使用口径见来源日志。','Issuer filings support financial comparisons. Product pages establish function only. The source log records publication dates, links and scope. Undisclosed customer names and market shares are excluded.')
    para(note,698,10.25,15,grey)
    put(L,758,pick('在线资料     /     公司对比表与来源日志','Online data     /     Company comparison and source log'),10,accent,bold)
    click('https://github.com/weltin12138-create/industry-research-portfolio/tree/main/reports/'+report.name,L,755,M,18)
    pdf.showPage();pdf.save()
    shutil.copy2(ROOT/'output'/file,report/'output'/file)
    (report/pick('README.md','README.en.md')).write_text('\n\n'.join(md)+'\n',encoding='utf8')
    return memo
if __name__=='__main__':
    for report in sorted((ROOT/'reports').iterdir()):
        if not (report/'research.txt').exists():continue
        ai=report.name=='china-ai-chips'
        records=list(csv.DictReader((report/'data/company_financials.csv').open(encoding='utf-8-sig')))
        refsById={int(s['source_id'][1:]):s for s in csv.DictReader((report/'source_log.csv').open(encoding='utf-8-sig'))}
        for en in [False,True]:
            memo=build()
            if not en:cn=memo
        (report/'investment_memo.md').write_text(cn+'\n\n---\n\n'+memo+'\n',encoding='utf8')
