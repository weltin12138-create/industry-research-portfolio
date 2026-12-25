"""Build self-contained, editable evidence and model workbooks from versioned CSV files.
The AI model inputs reproduce the explicitly illustrative V10 report, not observed results.
No external spreadsheets, macros, or private links are used.
"""
from pathlib import Path
import csv, math, re, shutil
import xlsxwriter
ROOT=Path(__file__).resolve().parents[1]

def fmt(v):
    if v is None:return ''
    if isinstance(v,str) and len(v)<40 and re.fullmatch(r'[-+]?\d+(\.\d+)?',v.strip()) and not (v.startswith('0') and len(v)>1 and v[1]!='.'):
        try:return float(v)
        except ValueError:pass
    return v

class Writer:
    def __init__(self,p):
        self.w=xlsxwriter.Workbook(str(p),{'strings_to_urls':False,'strings_to_formulas':False})
        self.w.set_properties({'title':'Independent industry research — evidence and scenario models','author':'Weltin Shao','comments':'Research cutoff 2026-12-01. Scenario models are illustrative.'})
        self.head=self.w.add_format({'bold':True,'font_color':'#172B35','bg_color':'#E5EFED','text_wrap':True,'valign':'top','bottom':1,'bottom_color':'#9DB5B1'})
        self.txt=self.w.add_format({'text_wrap':True,'valign':'top'})
        self.inp=self.w.add_format({'font_color':'#134E74','bg_color':'#F1F7FA','num_format':'#,##0.00;[Red](#,##0.00)','valign':'top'})
        self.form=self.w.add_format({'font_color':'#000000','num_format':'#,##0.00;[Red](#,##0.00)','valign':'top'})
        self.percent=self.w.add_format({'font_color':'#000000','num_format':'0.00%','valign':'top'})
        self.link=self.w.add_format({'font_color':'#1B556B','underline':1,'text_wrap':True,'valign':'top'})
    def sheet(self,name,head,widths):
        sh=self.w.add_worksheet(name[:31]);sh.freeze_panes(1,1);sh.hide_gridlines(2);sh.set_row(0,29)
        sh.write_row(0,0,head,self.head)
        for c,width in enumerate(widths):sh.set_column(c,c,width)
        return sh
    def put(self,sh,row,col,val,inp=False):
        n=fmt(val)
        if isinstance(n,(int,float)):sh.write_number(row,col,n,self.inp if inp else self.form)
        elif isinstance(n,str) and n.startswith(('https://','http://')):sh.write_url(row,col,n,self.link)
        else:sh.write_string(row,col,str(n),self.txt)
    def row(self,sh,r,arr,inputs=False):
        for c,v in enumerate(arr):self.put(sh,r,c,v,inputs)
    def formula(self,sh,r,c,formula,cached,pc=False):
        sh.write_formula(r,c,formula,self.percent if pc else self.form,cached)
    def csvsheet(self,path,name):
        with path.open(encoding='utf-8-sig',newline='') as fp:
            rr=list(csv.reader(fp))
        if not rr:return
        widths=[]
        for j,col in enumerate(rr[0]):
            maxlen=max((len(x[j]) for x in rr[1:] if len(x)>j),default=0)
            widths.append(max(12,min(52,max(len(col)+3, maxlen*.68))))
        sh=self.sheet(name,rr[0],widths)
        for i,row in enumerate(rr[1:],1):
            self.row(sh,i,row)
            longest=max((math.ceil(len(s)/max(10,widths[j]-3)) for j,s in enumerate(row) if j<len(widths)),default=1)
            sh.set_row(i,max(19,min(90,16*longest)))
        sh.autofilter(0,0,len(rr)-1,len(rr[0])-1)
    def close(self):self.w.close()

def model_ai(w):
    # Exhibit 02: three customer-cost scenarios. All monetary figures use CNY 10,000, except per-token result.
    sh=w.sheet('AI customer costs',['Illustrative input / formula','Incumbent','Domestic candidate','Cloud rental','Unit / note'],[36,19,23,20,46])
    inputs=[('Equipment acquisition',600,480,0,'CNY 10,000'),('Years of depreciation',3,3,3,'years'),('Annual cloud rent',0,0,330,'CNY 10,000, includes electricity'),('Electricity',60,55,0,'CNY 10,000; included in cloud rent'),('Operations',40,40,15,'CNY 10,000'),('Migration',0,45,20,'CNY 10,000'),('Parallel running',0,25,5,'CNY 10,000'),('Expected failure loss',10,15,10,'CNY 10,000'),('Annual compliant output',120000,120000,120000,'million tokens'),('Cards',120,120,0,'cards')]
    for i,row in enumerate(inputs,1):w.row(sh,i,row,True)
    w.row(sh,11,['Annual cost','','','','CNY 10,000'])
    w.row(sh,12,['Cost per million tokens','','','','CNY / million tokens'])
    for j,(c,val) in enumerate(zip('BCD',[310,340,380]),1):
        w.formula(sh,11,j,f'={c}2/{c}3+SUM({c}4:{c}9)',val)
        w.formula(sh,12,j,f'={c}12*10000/{c}10',val*10000/120000)
    w.row(sh,14,['Incumbent cost cap',310,'','','CNY 10,000'],True)
    w.row(sh,15,['Domestic non-migration cost','','','','CNY 10,000'])
    w.formula(sh,15,1,'=C2/C3+C4+C5+C6+C9',270)
    w.row(sh,16,['Migration + dual-run ceiling','','','','CNY 10,000'])
    w.formula(sh,16,1,'=B15-B16',40)
    w.row(sh,17,['Domestic equipment cap','','','','CNY 10,000'])
    w.formula(sh,17,1,'=(B15-(SUM(C4:C9)))*C3',390)
    w.row(sh,18,['Card price ceiling','','','','CNY / card'])
    w.formula(sh,18,1,'=B18*10000/C11',32500)
    w.row(sh,19,['Allowed cost premium',.10,'','','fraction'],True)
    w.row(sh,20,['Premium card price ceiling','','','','CNY / card'])
    w.formula(sh,20,1,'=(B15*(1+B20)-SUM(C4:C9))*C3*10000/C11',40250)

    # Exhibits 11, 12, 21: capacity and contribution, separate from corporate disclosures.
    sh=w.sheet('AI unit economics',['Illustrative input / formula','Conservative','Base','Expansion','Unit'],[37,20,20,20,32])
    ins=[('Effective orders',5000,8000,12000,'cards'),('Supply capacity',4000,7000,10000,'cards'),('Installation capacity',3500,6000,9000,'cards'),('Acceptance rate',.60,.80,.90,'fraction'),('Net price',36000,40000,40000,'CNY/card'),('Hardware',24000,24000,24000,'CNY/card'),('Direct support',4000,4000,4000,'CNY/card'),('Annual fixed cash expense',60000000,60000000,60000000,'CNY')]
    for i,row in enumerate(ins,1):w.row(sh,i,row,True)
    for i,label in enumerate(['Accepted cards','Revenue','Contribution/card','Contribution less fixed spending','Break-even accepted cards','Required installation capacity','Required acceptance rate','Maximum direct support cost'],9):
        w.row(sh,i,[label,'','','','CNY or cards; rate fraction'])
    for j,c in enumerate('BCD',1):
        k=j-1;orders=[5000,8000,12000][k];sup=[4000,7000,10000][k];inst=[3500,6000,9000][k];rate=[.6,.8,.9][k];price=[36000,40000,40000][k];a=int(min(orders,sup,inst)*rate);co=price-28000;bre=math.ceil(60000000/co)
        for ro,formula,val in [(9,f'=ROUNDDOWN(MIN({c}2:{c}4)*{c}5,0)',a),(10,f'={c}10*{c}6',a*price),(11,f'={c}6-{c}7-{c}8',co),(12,f'={c}10*{c}12-{c}9',a*co-60000000),(13,f'=ROUNDUP({c}9/{c}12,0)',bre),(14,f'=ROUNDUP({c}14/{c}5,0)',math.ceil(bre/rate)),(15,f'={c}14/{c}4',bre/inst),(16,f'={c}6-{c}7-{c}9/{c}10',price-24000-60000000/a)]:
            w.formula(sh,ro,j,formula,val,ro==15)
    w.row(sh,18,['Direct support sensitivity','High customization','Base','Reuse improvement','CNY/card or cards'])
    w.row(sh,19,['Direct support',8000,4000,2000,'CNY/card'],True)
    w.row(sh,20,['Contribution/card','','','','CNY/card']);w.row(sh,21,['Break-even accepted','','','','cards'])
    for j,c in enumerate('BCD',1):
        co=16000-[8000,4000,2000][j-1];w.formula(sh,20,j,f'=\'AI unit economics\'!$C$6-\'AI unit economics\'!$C$7-{c}20',co)
        w.formula(sh,21,j,f'=ROUNDUP($C$9/{c}21,0)',math.ceil(60000000/co))

    # Exhibits 13 and 15: month-by-month, with manufacturing prepayments.
    sh=w.sheet('AI monthly inputs',['Illustrative model input','Value','Unit'],[40,19,42])
    vin=[('Hardware manufacturing per card',2.4,'CNY 10,000/card'),('Direct support per accepted card',.4,'CNY 10,000/card'),('Net price per accepted card',4,'CNY 10,000/card'),('Manufacturing prepayment fraction',.30,'fraction'),('Initial financing',5000,'CNY 10,000, expansion only'),('Y1 monthly installations',500,'cards'),('Y1 monthly accepted cards',400,'cards'),('Y1 monthly fixed expenses',500,'CNY 10,000'),('Y2 monthly installations',750,'cards'),('Y2 monthly accepted cards',675,'cards'),('Y2 monthly fixed expenses',500,'CNY 10,000'),('Y3 monthly installations',1086,'cards'),('Y3 monthly accepted cards',977,'cards'),('Y3 monthly fixed expenses',1000,'CNY 10,000'),('Y4–5 monthly installations',1029,'cards'),('Y4–5 monthly accepted cards',977,'cards'),('Y4–5 monthly fixed expenses',1000,'CNY 10,000'),('December Y1 financing',1300,'CNY 10,000'),('January Y3 financing',1000,'CNY 10,000')]
    for i,a in enumerate(vin,1):w.row(sh,i,a,True)
    P="'AI monthly inputs'!"
    def V(i):return f"{P}$B${i+2}"
    sh=w.sheet('AI baseline cash',['Month','Installation','Acceptance','Collections','Manufacturing','Support + fixed','Cumulative balance','Unit'],[12,15,15,18,18,19,21,35])
    bal=0.
    for mo in range(13):
        rr=mo+1;X=rr+1;prev=X-1;I=500 if mo else 0;A=400 if mo else 0;cl=1600 if mo>=2 else 0;manufact=360 if mo==0 else (840 if mo==12 else 1200);support=660 if mo else 0;bal+=cl-manufact-support
        w.put(sh,rr,0,mo);w.formula(sh,rr,1,f'={V(5)}' if mo else '=0',I);w.formula(sh,rr,2,f'={V(6)}' if mo else '=0',A)
        w.formula(sh,rr,3,f'=C{prev}*{V(2)}' if mo else '=0',cl)
        fman=f'={V(5)}*{V(0)}*{V(3)}' if mo==0 else (f'=B{X}*{V(0)}*(1-{V(3)})' if mo==12 else f'=B{X}*{V(0)}*(1-{V(3)})+{V(5)}*{V(0)}*{V(3)}')
        w.formula(sh,rr,4,fman,manufact);w.formula(sh,rr,5,f'=C{X}*{V(1)}+{V(7)}' if mo else '=0',support)
        w.formula(sh,rr,6,f'=G{prev}+D{X}-E{X}-F{X}' if mo else f'=D{X}-E{X}-F{X}',bal);w.put(sh,rr,7,'CNY 10,000 (cards in B/C)')
    assert abs(bal+4720)<1e-6
    sh=w.sheet('AI growth cash',['Month','Installation','Acceptance','Following month install','Collections','Manufacturing','Support + fixed','Financing','Cash balance'],[12,15,15,20,17,18,19,16,21])
    get=lambda mo:((500,400,500,5) if mo<=12 else (750,675,500,8) if mo<=24 else (1086,977,1000,11) if mo<=36 else (1029,977,1000,14))
    bals=[]
    for mo in range(61):
        rr=mo+1;X=rr+1;prev=X-1;I,A,F,idx=get(mo);N,_,_,nidx=get(mo+1)
        if mo==0:I=A=F=0
        col=0 if mo<2 else get(mo-1)[1]*4;man=I*2.4*.7+N*2.4*.3;su=A*.4+F;finance=5000 if mo==0 else 1300 if mo==12 else 1000 if mo==25 else 0
        bal=(bals[-1] if bals else 0)+col-man-su+finance;bals.append(bal)
        w.put(sh,rr,0,mo);w.formula(sh,rr,1,f'={V(idx)}' if mo else '=0',I);w.formula(sh,rr,2,f'={V(idx+1)}' if mo else '=0',A);w.formula(sh,rr,3,f'={V(nidx)}',N)
        w.formula(sh,rr,4,f'=C{prev}*{V(2)}' if mo else '=0',col);w.formula(sh,rr,5,f'=B{X}*{V(0)}*(1-{V(3)})+D{X}*{V(0)}*{V(3)}',man)
        w.formula(sh,rr,6,f'=C{X}*{V(1)}+{V(idx+2)}' if mo else '=0',su)
        w.formula(sh,rr,7,('='+V(4) if mo==0 else '='+V(17) if mo==12 else '='+V(18) if mo==25 else '=0'),finance)
        w.formula(sh,rr,8,(f'=I{prev}+E{X}-F{X}-G{X}+H{X}' if mo else f'=E{X}-F{X}-G{X}+H{X}'),bal)
    for k,expected in [(12,1040),(24,1258.08),(36,20.72),(60,1163.12)]:assert abs(bals[k]-expected)<.01,(k,bals[k])
    summary_start=64
    w.row(sh,summary_start,['Year','Installed','Accepted','','Revenue','Contribution after fixed','Extra finance','Minimum balance','Year-end balance'])
    for y in range(1,6):
        rr=summary_start+y;a=(y-1)*12+1;b=y*12;lo=a+2;hi=b+2;I,A,F,idx=get(a);w.put(sh,rr,0,y)
        w.formula(sh,rr,1,f'=SUM(B{lo}:B{hi})',I*12);w.formula(sh,rr,2,f'=SUM(C{lo}:C{hi})',A*12)
        w.formula(sh,rr,4,f'=C{rr+1}*{V(2)}',A*12*4);w.formula(sh,rr,5,f'=C{rr+1}*({V(2)}-{V(0)}-{V(1)})-12*{V(idx+2)}',A*12*1.2-F*12)
        w.formula(sh,rr,6,f'=SUM(H{lo}:H{hi})',1300 if y==1 else 1000 if y==3 else 0)
        w.formula(sh,rr,7,f'=MIN(I{lo}:I{hi})',min(bals[a:b+1]));w.formula(sh,rr,8,f'=I{hi}',bals[b])

    # Exhibits 14 and 22: two distinct financing assumptions; no claimed market valuation.
    sh=w.sheet('AI exit sensitivity',['Input / formula','Value','Unit / interpretation'],[45,23,49])
    vs=[('Initial fund investment',50000000,'CNY'),('Initial post-money valuation',500000000,'CNY'),('Target gross multiple',3,'multiple'),('Dilution each of two independent rounds',.20,'fraction'),('First round pre-money valuation',300000000,'CNY'),('First new investment',13000000,'CNY'),('Second round pre-money valuation',400000000,'CNY'),('Second new investment',10000000,'CNY'),('Net price per card',40000,'CNY/card'),('EV/revenue high sensitivity',5,'multiple'),('EV/revenue low sensitivity',3,'multiple')]
    for i,v in enumerate(vs,1):w.row(sh,i,v,True)
    for i,l in enumerate(['Initial equity stake','After 20% + 20% dilution','Target exit equity value, dilution example','After modeled 2 financing rounds','Modeled target exit equity value','Annual revenue needed (high multiple)','Accepted cards needed (high)','Annual revenue needed (low multiple)','Accepted cards needed (low)'],12):w.row(sh,i,[l,'','CNY or fraction or cards'])
    initial=.1;frac=initial*.8*.8;exitv=150e6/frac;actual=initial*300/313*400/410;actualexit=150e6/actual
    for i,fo,va in [(12,'=B2/B3',initial),(13,'=B13*(1-B5)^2',frac),(14,'=B2*B4/B14',exitv),(15,'=B13*B6/(B6+B7)*B8/(B8+B9)',actual),(16,'=B2*B4/B16',actualexit),(17,'=B17/B11',actualexit/5),(18,'=ROUNDUP(B18/B10,0)',math.ceil(actualexit/5/40000)),(19,'=B17/B12',actualexit/3),(20,'=ROUNDUP(B20/B10,0)',math.ceil(actualexit/3/40000))]:w.formula(sh,i,1,fo,va,i in (12,13,15))
    w.row(sh,23,['Exit stake / equity value CNY million',1200,1800,2000,2500,3000],True);sh.set_column(3,5,17)
    for i,frac in enumerate([.05,.064,.08,.10],24):
        w.put(sh,i,0,frac,True)
        for j,val in enumerate([1200,1800,2000,2500,3000],1):
            col=chr(ord('A')+j);w.formula(sh,i,j,f'=$A{i+1}*{col}$24*1000000/$B$2',frac*val/50)

def build(report):
    isai=report.name=='china-ai-chips'
    out=report/'output'/('china_ai_chips_company_comparison.xlsx' if isai else 'company_comparison.xlsx')
    w=Writer(out)
    sh=w.sheet('Read Me',['Workbook section','Meaning and provenance'],[36,91])
    for i,row in enumerate([('Data cutoff','1 December 2026; disclosed company data comes from public filings.'),('Core Financials and Company Comparison','Snapshots from the report CSV files. Values retain original reporting periods and currency.'),('Case Evidence','Original disclosure records and explicitly calculated quantities; source ID links conceptually to Source Log.'),('Scenario model sheets','Illustrative author assumptions only, not company forecasts or actual private-company results. Blue-filled cells are editable numeric inputs; calculated outputs contain Excel formulas with cached results.'),('Rebuild','Run python scripts/build_workbooks.py in the repository; no external spreadsheet links are needed.')],1):w.row(sh,i,row);sh.set_row(i,33)
    w.csvsheet(report/'data/company_financials.csv','Core Financials')
    w.csvsheet(report/'company_comparison.csv','Company Comparison')
    w.csvsheet(report/'source_log.csv','Source Log')
    for p in sorted((report/'data').glob('*.csv')):
        if p.name=='company_financials.csv':continue
        name={'case_evidence_2026.csv':'Case Evidence','segment_scorecard.csv':'Segment Scorecard','material_value_pool.csv':'Material Value Pools'}.get(p.name,p.stem.replace('_',' '))
        w.csvsheet(p,name)
    if isai:model_ai(w)
    else:model_packaging(w,report)
    w.close();shutil.copy2(out,ROOT/'output'/out.name);print(out)

def model_packaging(w,report):
    # Exhibit 03: illustrative customer substitution cost.
    sh=w.sheet('Materials customer cost',['Input / formula','Incumbent','Candidate','Unit'],[40,22,22,47])
    data=[('Monthly wafer starts',25000,25000,'wafers'),('Certified wafer share',.8,.8,'fraction'),('Net material use',4,4,'grams/wafer'),('Yield',.98,.98,'fraction'),('Net price',2200,2000,'CNY/kg'),('Initial qualification/testing',0,12,'CNY 10,000'),('Downtime and switch loss',0,8,'CNY 10,000')]
    for i,row in enumerate(data,1):w.row(sh,i,row,True)
    for i,label in enumerate(['Annual certified wafers','Annual material use','Good output wafers','Annual procurement','First-year total cost','First-year cost per good wafer'],8):w.row(sh,i,[label,'','',''])
    for j,c in enumerate('BC',1):
        cost=[211.2,192][j-1];first=cost+[0,20][j-1]
        for ro,fo,val in [(8,f'={c}2*{c}3*12',240000),(9,f'={c}9*{c}4/1000',960),(10,f'={c}9*{c}5',235200),(11,f'={c}10*{c}6/10000',cost),(12,f'={c}12+{c}7+{c}8',first),(13,f'={c}13*10000/{c}11',first*10000/235200)]:w.formula(sh,ro,j,fo,val)
    w.row(sh,15,['Candidate net price cap','','','CNY/kg']);w.formula(sh,15,1,'=(B13-C7-C8)*10000/C10',(211.2-20)*10000/960)
    w.row(sh,16,['Qualification + switching cost cap','','','CNY 10,000']);w.formula(sh,16,1,'=B13-C12',19.20)

    # Exhibits 12 and 13: scenario demand and contribution capacity.
    sh=w.sheet('Materials demand',['Input / formula','Conservative','Base','Expansion','Unit'],[41,19,19,19,30])
    data=[('Monthly actual wafer starts',20000,25000,30000,'wafers'),('Qualified share',.5,.8,1,'fraction'),('Net material use',4,4,4,'g/wafer'),('Supplier purchasing share',.25,.5,.6,'fraction'),('Net price',1800,2000,2000,'CNY/kg')]
    for i,row in enumerate(data,1):w.row(sh,i,row,True)
    w.row(sh,6,['Annual sold material','','','','kg']);w.row(sh,7,['Annual sales per line','','','','CNY 10,000'])
    for j,c in enumerate('BCD',1):
        qty=[120,480,864][j-1];price=[1800,2000,2000][j-1];w.formula(sh,6,j,f'={c}2*{c}3*{c}4/1000*{c}5*12',qty);w.formula(sh,7,j,f'={c}7*{c}6/10000',qty*price/10000)
    w.row(sh,9,['Contribution scenarios','Base','Price −10%','Price −10%, cost +10%','Unit'])
    for i,row in enumerate([('Selling price',2000,1800,1800,'CNY/kg'),('Direct variable cost',1200,1200,1320,'CNY/kg'),('Annual fixed cash spending',600,600,600,'CNY 10,000')],10):w.row(sh,i,row,True)
    w.row(sh,13,['Annual contribution per equivalent line','','','','CNY 10,000'])
    w.row(sh,14,['Break-even line requirement','','','','equivalent lines'])
    for j,c in enumerate('BCD',1):
        contr=[38.4,28.8,23.04][j-1];w.formula(sh,13,j,f'=($C$7*({c}11-{c}12))/10000',contr);w.formula(sh,14,j,f'=ROUNDUP({c}13/{c}14,0)',math.ceil(600/contr))
    w.row(sh,16,['Annual sales goal',3000,'','','CNY 10,000'],True)
    w.row(sh,17,['Equivalent base lines needed','','','','lines']);w.formula(sh,17,1,'=ROUNDUP(B17/$C$8,0)',32)

    # Exhibit 14: monthly cash, separate scenarios for customer payment lag.
    sh=w.sheet('Materials monthly inputs',['Illustrative input','Value','Unit'],[44,22,48])
    vals=[('Equivalent production lines',20,'lines'),('Monthly sold and accepted per line',40,'kg'),('Monthly additional unaccepted production',40,'kg total'),('Net selling price',2000,'CNY/kg'),('Variable manufacturing cost',1200,'CNY/kg'),('Manufacturing prepayment percentage',.3,'fraction'),('Fixed monthly cash expenses',50,'CNY 10,000'),('Base collection lag',1,'months'),('Extended collection lag',3,'months'),('Project initial cash for financing case',200,'CNY 10,000'),('Proposed follow-on financing',500,'CNY 10,000')]
    for j,row in enumerate(vals,1):w.row(sh,j,row,True)
    def v(i):return f"'Materials monthly inputs'!$B${i+2}"
    sh=w.sheet('Materials monthly cash',['Month','Accepted kg','Produced kg','Manufacturing','Fixed costs','Base receipts','Extended receipts','Base cumulative','Extended cumulative','Base pre-receipt','Ext pre-receipt'],[12,17,16,18,16,18,18,20,20,21,21])
    base=ext=0;preb=[];pree=[];bals=[];exts=[]
    for mo in range(13):
        rr=mo+1;X=rr+1;P=X-1;ac=800 if mo else 0;prod=840 if mo else 0;man=30.24 if mo==0 else 70.56 if mo==12 else 100.8;fixed=50 if mo else 0;rc=160 if mo>=2 else 0;re=160 if mo>=4 else 0;pre1=base-man-fixed;pre2=ext-man-fixed;base=pre1+rc;ext=pre2+re
        preb.append(pre1);pree.append(pre2);bals.append(base);exts.append(ext)
        w.put(sh,rr,0,mo)
        w.formula(sh,rr,1,f'={v(0)}*{v(1)}' if mo else '=0',ac);w.formula(sh,rr,2,f'=B{X}+{v(2)}' if mo else '=0',prod)
        fma=f'=({v(0)}*{v(1)}+{v(2)})*{v(4)}*{v(5)}/10000' if mo==0 else f'=C{X}*{v(4)}*(1-{v(5)})/10000' if mo==12 else f'=C{X}*{v(4)}/10000'
        w.formula(sh,rr,3,fma,man);w.formula(sh,rr,4,f'={v(6)}' if mo else '=0',fixed)
        for col,i,receipt in [(5,7,rc),(6,8,re)]:w.formula(sh,rr,col,f'=IF(A{X}>{v(i)},INDEX($B$2:$B$14,A{X}-{v(i)}+1)*{v(3)}/10000,0)',receipt)
        w.formula(sh,rr,9,f'=H{P}-D{X}-E{X}' if mo else f'=-D{X}-E{X}',pre1);w.formula(sh,rr,10,f'=I{P}-D{X}-E{X}' if mo else f'=-D{X}-E{X}',pre2)
        w.formula(sh,rr,7,f'=J{X}+F{X}',base);w.formula(sh,rr,8,f'=K{X}+G{X}',ext)
    assert abs(base+49.6)<1e-6 and abs(ext+369.6)<1e-6
    assert abs(min(bals)+181.04)<1e-6 and abs(min(exts)+482.64)<1e-6 and abs(min(preb)+331.84)<1e-6 and abs(min(pree)+633.44)<1e-6
    for r0,lab,formula,value in [(15,'Peak base month-end funding','=-MIN(H2:H14)',-min(bals)),(16,'Peak extended month-end funding','=-MIN(I2:I14)',-min(exts)),(17,'Peak base intramonth funding','=-MIN(J2:J14)',-min(preb)),(18,'Peak extended intramonth funding','=-MIN(K2:K14)',-min(pree)),(19,'Funding surplus after proposed injection',f'={v(9)}+{v(10)}-B19',200+500+min(pree))]:
        w.row(sh,r0,[lab,'','CNY 10,000']);w.formula(sh,r0,1,formula,value)
    # Exhibits 15,16,22: independent haircut/dilution sensitivities.
    sh=w.sheet('Materials equity scenarios',['Illustrative input / formula','Value','Unit'],[46,24,38])
    vals=[('Initial investment',30000000,'CNY'),('Initial post-money valuation',300000000,'CNY'),('Target gross multiple',3,'multiple'),('Single-round dilution assumption',.20,'fraction'),('Haircut sensitivity',.20,'fraction'),('Annual base-line revenue',960000,'CNY/line'),('EV / revenue high',5,'multiple'),('EV / revenue low',3,'multiple'),('Alternative round pre-money',250000000,'CNY'),('Alternative new equity investment',5000000,'CNY')]
    for i,row in enumerate(vals,1):w.row(sh,i,row,True)
    initial=.1;stake=.08;target=90000000/stake;hair=target/.8;alt=.1*250/255;altv=90000000/alt
    for ro,lab,fo,val,unit in [(11,'Initial stake','=B2/B3',initial,'fraction'),(12,'Diluted stake','=B12*(1-B5)',stake,'fraction'),(13,'Required equity value','=B2*B4/B13',target,'CNY'),(14,'Required equity value with haircut','=B14/(1-B6)',hair,'CNY'),(15,'No haircut / 5x necessary lines','=ROUNDUP(B14/B8/B7,0)',math.ceil(target/5/960000),'lines'),(16,'No haircut / 3x necessary lines','=ROUNDUP(B14/B9/B7,0)',math.ceil(target/3/960000),'lines'),(17,'Haircut / 5x necessary lines','=ROUNDUP(B15/B8/B7,0)',math.ceil(hair/5/960000),'lines'),(18,'Haircut / 3x necessary lines','=ROUNDUP(B15/B9/B7,0)',math.ceil(hair/3/960000),'lines'),(19,'Alternative financing stake','=B12*B10/(B10+B11)',alt,'fraction'),(20,'Alternative equity target','=B2*B4/B20',altv,'CNY'),(21,'Alternative target with haircut','=B21/(1-B6)',altv/.8,'CNY'),(22,'Alternative 5x lines with haircut','=ROUNDUP(B22/B8/B7,0)',math.ceil(altv/.8/5/960000),'lines')]:
        w.row(sh,ro,[lab,'',unit]);w.formula(sh,ro,1,fo,val,unit=='fraction')
    w.row(sh,24,['Haircut / nominal exit CNY million',600,900,1125,1200,1500],True);sh.set_column(3,5,17)
    for i,rate in enumerate([0,.1,.2,.3],25):
        w.put(sh,i,0,rate,True)
        for j,ev in enumerate([600,900,1125,1200,1500],1):
            col=chr(ord('A')+j);w.formula(sh,i,j,f'=(1-$A{i+1})*{col}$25*1000000*$B$13/$B$2',(1-rate)*ev*1e6*stake/30e6)

if __name__=='__main__':
    for report in sorted((ROOT/'reports').iterdir()):
        if (report/'data/company_financials.csv').is_file():build(report)
        elif report.name=='semiconductor-substitution' and (report/'scripts/workbook.py').exists():
            import sys,subprocess
            subprocess.run([sys.executable,str(report/'scripts/workbook.py')],check=True)
            src=report/'output'/'研究底表与情景复算.xlsx'
            shutil.copy2(src,ROOT/'output'/'semiconductor_substitution_evidence.xlsx')
        elif report.name=='industrial-humanoid-robots' and (report/'scripts/workbook.py').exists():
            import sys,subprocess
            subprocess.run([sys.executable,str(report/'scripts/workbook.py')],check=True)
            src=report/'output'/'工业人形机器人_研究底表与情景复算.xlsx'
            shutil.copy2(src,ROOT/'output'/'industrial_humanoid_robots_evidence.xlsx')

        elif report.name=='humanoid-components-cost' and (report/'scripts/workbook.py').exists():
            import sys,subprocess
            subprocess.run([sys.executable,str(report/'scripts/workbook.py')],check=True)
            src=report/'output/核心零部件与成本_研究底表与情景复算.xlsx'
            shutil.copy2(src,ROOT/'output'/'humanoid_components_cost_evidence.xlsx')

        elif report.name=='embodied-ai-model-data-software' and (report/'scripts/workbook.py').exists():
            import sys,subprocess
            subprocess.run([sys.executable,str(report/'scripts/workbook.py')],check=True)
            src=report/'output/具身智能模型与数据软件_研究底表与情景复算.xlsx'
            shutil.copy2(src,ROOT/'output'/'embodied_ai_model_data_software_evidence.xlsx')

        elif report.name=='smartphone-premiumization' and (report/'scripts/workbook.py').exists():
            import sys,subprocess
            subprocess.run([sys.executable,str(report/'scripts/workbook.py')],check=True)
            src=report/'output/smartphone_premiumization_evidence.xlsx'
            shutil.copy2(src,ROOT/'output'/'smartphone_premiumization_evidence.xlsx')

        elif report.name=='ai-pc-commercialization' and (report/'scripts/workbook.py').exists():
            import sys,subprocess
            subprocess.run([sys.executable,str(report/'scripts/workbook.py')],check=True)
            src=report/'output/ai_pc_commercialization_evidence.xlsx'
            shutil.copy2(src,ROOT/'output'/'ai_pc_commercialization_evidence.xlsx')

        elif report.name=='ai-smart-glasses' and (report/'scripts/workbook.py').exists():
            import sys,subprocess
            subprocess.run([sys.executable,str(report/'scripts/workbook.py')],check=True)
            src=report/'output/ai_smart_glasses_evidence.xlsx'
            shutil.copy2(src,ROOT/'output'/'ai_smart_glasses_evidence.xlsx')

        elif report.name=='foldable-smartphones' and (report/'scripts/workbook.py').exists():
            import sys,subprocess
            subprocess.run([sys.executable,str(report/'scripts/workbook.py')],check=True)
            src=report/'output/foldable_smartphones_evidence.xlsx'
            shutil.copy2(src,ROOT/'output'/'foldable_smartphones_evidence.xlsx')

        elif report.name=='smart-home-aiot-commercialization' and (report/'scripts/workbook.py').exists():
            import sys,subprocess
            subprocess.run([sys.executable,str(report/'scripts/workbook.py')],check=True)
            src=report/'output/smart_home_aiot_commercialization_evidence.xlsx'
            shutil.copy2(src,ROOT/'output'/'smart_home_aiot_commercialization_evidence.xlsx')

        elif report.name=='robot-vacuum-globalization' and (report/'scripts/workbook.py').exists():
            import sys,subprocess
            subprocess.run([sys.executable,str(report/'scripts/workbook.py')],check=True)
            src=report/'output/robot_vacuum_globalization_evidence.xlsx'
            shutil.copy2(src,ROOT/'output'/'robot_vacuum_globalization_evidence.xlsx')

        elif report.name=='smart-wearables-health-services' and (report/'scripts/workbook.py').exists():
            import sys,subprocess
            subprocess.run([sys.executable,str(report/'scripts/workbook.py')],check=True)
            src=report/'output/smart_wearables_health_services_evidence.xlsx'
            shutil.copy2(src,ROOT/'output'/'smart_wearables_health_services_evidence.xlsx')

        elif report.name=='wireless-earbuds-brand-premium' and (report/'scripts/workbook.py').exists():
            import sys,subprocess
            subprocess.run([sys.executable,str(report/'scripts/workbook.py')],check=True)
            src=report/'output/wireless_earbuds_brand_premium_evidence.xlsx'
            shutil.copy2(src,ROOT/'output'/'wireless_earbuds_brand_premium_evidence.xlsx')

        elif report.name=='gaming-consoles-platform-economics' and (report/'scripts/workbook.py').exists():
            import sys,subprocess
            subprocess.run([sys.executable,str(report/'scripts/workbook.py')],check=True)
            src=report/'output/gaming_consoles_platform_economics_evidence.xlsx'
            shutil.copy2(src,ROOT/'output'/'gaming_consoles_platform_economics_evidence.xlsx')

        elif report.name=='consumer-electronics-supply-chain' and (report/'scripts/workbook.py').exists():
            import sys,subprocess
            subprocess.run([sys.executable,str(report/'scripts/workbook.py')],check=True)
            src=report/'output/consumer_electronics_supply_chain_evidence.xlsx'
            shutil.copy2(src,ROOT/'output'/'consumer_electronics_supply_chain_evidence.xlsx')
