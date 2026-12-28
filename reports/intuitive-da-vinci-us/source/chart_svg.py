from html import escape
def e(x):return escape(str(x),quote=True)
def n(v,p):return f'{v:,.{p}f}'
def render(c,l):
    zh=l=='zh'; categories=c['categories'][l];v=c['values'];maximum=c['maximum'];ticks=c['ticks'];prec=c['precision'];stack=c['kind']=='stack'
    H=(112 if c['id'] in ('C03','C04') else 132) if c['section']!='analysis' else c['height'];W=650
    left=138 if zh else 185;right=65;plot=W-left-right
    LEG=22 if stack else 6
    TOP=LEG+2;BOTTOM=H-24;ys=(BOTTOM-TOP)/len(categories);bh=min(27 if H<=150 else 40,ys*.68)
    x=lambda val:left+val/maximum*plot
    labels=c['series']; colors=['#7eaabd','#c3d5dc']
    desc='; '.join(categories[i]+': '+', '.join(labels[j][l]+' '+n(jv,prec) for j,jv in enumerate(r)) for i,r in enumerate(v))
    parts=[f'<svg id="{e(c["id"])}-{l}" class="researchchart" viewBox="0 0 {W} {H}" role="img" aria-label="{e(c["title"][l]+"; "+desc)}"><title>{e(c["title"][l])}</title><desc>{e(desc)}</desc>']
    if stack:
      xx=left
      for i,lab in enumerate(labels):
        label=lab[l];parts.append(f'<rect x="{xx}" y="3" width="12" height="11" fill="{colors[i]}"></rect><text x="{xx+17}" y="12.5" font-size="12.5">{e(label)}</text>');xx+=23+max(len(label)*(13 if zh else 7.5),55)+28
    # Only necessary gridlines; plotted rectangles start from real zero and stop at scale.
    for t in ticks:
        xx=x(t);parts.append(f'<line x1="{xx:.4f}" x2="{xx:.4f}" y1="{TOP:.4f}" y2="{BOTTOM:.4f}" stroke="{("#666666" if t==0 else "#d6d6d6")}" stroke-width="{1 if t==0 else .65}"/>')
        parts.append(f'<text x="{xx:.4f}" y="{H-4}" text-anchor="middle" font-size="12">{e(f"{t:,}")}</text>')
    for i,(row,cat) in enumerate(zip(v,categories)):
        y=TOP+(i+.5)*ys;parts.append(f'<text x="{left-9}" y="{y:.4f}" dominant-baseline="central" text-anchor="end" font-size="13">{e(cat)}</text>')
        cum=0.0
        for j,val in enumerate(row):
            if val<0 or cum+val>maximum+1e-8:raise ValueError((c['id'],row,maximum))
            if val>0:
              w=val/maximum*plot;xx=x(cum);parts.append(f'<rect class="data-bar" data-value="{val:.10f}" data-series="{j}" data-category="{i}" x="{xx:.4f}" y="{y-bh/2:.4f}" width="{w:.4f}" height="{bh:.4f}" fill="{colors[j] if stack else "#7098ac"}"/>')
              if stack:
                num=n(val,prec)
                if len(num)*6.7+3>w: raise ValueError(("stack label too wide",c["id"],num,w))
                parts.append(f'<text x="{xx+w/2:.4f}" y="{y:.4f}" text-anchor="middle" dominant-baseline="central" font-size="12.3" font-variant-numeric="tabular-nums">{e(num)}</text>')
            cum+=val
        total=n(cum,prec)+("%" if c['id']=='C03' else "")
        parts.append(f'<text x="{x(cum)+7:.4f}" y="{y:.4f}" dominant-baseline="central" font-weight="700" font-size="13" font-variant-numeric="tabular-nums">{e(total)}</text>')
    if c['id']=='C03':parts.append(f'<text x="{W-4}" y="{H-4}" text-anchor="end" font-size="12">%</text>')
    parts.append('</svg>');return ''.join(parts)
