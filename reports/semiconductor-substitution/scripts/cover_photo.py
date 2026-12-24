"""Reproducible licensed cover photo and compact source credit for existing reports."""
from pathlib import Path
from io import BytesIO
import argparse, base64, hashlib, json, re, tempfile, unicodedata
from html import escape
import pymupdf as fitz
from PIL import Image, ImageOps

COVER=fitz.Rect(76.53543090820312,487.0868225097656,518.7401733398438,683.6221923828125)
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def load_credit(root):
    p=Path(root)/'assets/cover-photo-license.json'
    if not p.exists():return None
    c=json.loads(p.read_text())
    for k in ('title','creator','license','license_url','source_url','original_filename','crop_box','original_sha256','cropped_sha256'):
        assert c.get(k),(p,k)
    for k in ('license_url','source_url'):
        assert c[k].startswith('https://'),(p,k)
    assert sha(p.parent/c['original_filename'])==c['original_sha256']
    assert sha(p.parent/'cover-photo.jpg')==c['cropped_sha256']
    return c

def crop_photo(src,dst,meta,box=None,focus=(.5,.5)):
    """Use the full original bytes and make a proportion-preserving 9:4 photograph."""
    im=ImageOps.exif_transpose(Image.open(src)).convert('RGB')
    ow,oh=im.size
    rot=int(meta.get('rotation_degrees_clockwise',0))%360
    assert rot in (0,90,180,270)
    if rot:im=im.rotate(-rot,expand=True)
    w,h=im.size
    rw,rh=map(int,meta.get('cover_ratio',[9,4]));assert (rw,rh) in ((9,4),(9,5))
    if box is None:
        if w*rh>=h*rw:cw=h*rw//rh;ch=h
        else:cw=w;ch=w*rh//rw
        x=round(w*focus[0]-cw/2);y=round(h*focus[1]-ch/2)
        x=max(0,min(w-cw,x));y=max(0,min(h-ch,y));box=(x,y,x+cw,y+ch)
    box=tuple(map(int,box));assert 0<=box[0]<box[2]<=w and 0<=box[1]<box[3]<=h
    cropped=im.crop(box)
    # Correct at most a few pixels for an exact 9:4 crop; no stretching.
    factor=min(cropped.width//rw,cropped.height//rh)
    target_h=rh*factor;target_w=rw*factor
    assert target_h>100 and target_w>300,(target_w,target_h)
    dx=(cropped.width-target_w)//2;dy=(cropped.height-target_h)//2
    box=(box[0]+dx,box[1]+dy,box[0]+dx+target_w,box[1]+dy+target_h)
    out=im.crop(box)
    if out.width>2250:out=out.resize((2250,2250*rh//rw),Image.Resampling.LANCZOS)
    out.save(dst,format='JPEG',quality=94,optimize=True,subsampling=0)
    meta.update(original_dimensions=[ow,oh],oriented_dimensions=[w,h],crop_box=list(box),cropped_dimensions=list(out.size),
        original_sha256=sha(src),cropped_sha256=sha(dst),changes=('Rotated, cropped and resized without color changes.' if rot else 'Proportional cropping and resizing; original colors retained.'))
    return meta

def segments(c,lang):
    # No research-source numbering: the image has its own attribution block.
    desc=c.get('context_en' if lang=='en' else 'context_zh','')
    rot=bool(c.get('rotation_degrees_clockwise',0))
    changes=('Rotated, cropped and resized.' if rot else 'Cropped and resized.') if lang=='en' else ('原图经旋转、等比裁切与缩放。' if rot else '原图经等比裁切与缩放。')
    return [(c['title'],c['source_url']),(' · '+c['creator'],c.get('creator_url')),(' · '+c.get('license_display_en' if lang=='en' else 'license_display_zh',c['license']),c['license_url']),(' · '+changes,None)]+([(' '+desc,None)] if desc else [])

def credit_md(c,lang):
    heading='Image credit' if lang=='en' else '图片来源'
    def q(t,u):return ('['+t.replace('[','\\[').replace(']','\\]')+']('+u+')') if u else t
    return '\n\n## '+heading+'\n\n'+''.join(q(t,u) for t,u in segments(c,lang))+'\n'
def strip_credit(text):
    # The source section is appended as the final section; render it using the
    # unchanged last-page overlay instead of shifting the existing bibliography.
    return re.sub(r'\n\n## (?:图片来源|Image credit)\s*\n.*\Z','',text,flags=re.S)
def install_markdown(root):
    c=load_credit(root)
    for lang in ('zh','en'):
        p=Path(root)/('README.en.md' if lang=='en' else 'README.md')
        if p.exists():
            base=strip_credit(p.read_bytes().decode('utf-8'))
            p.write_bytes((base+credit_md(c,lang)).encode('utf-8'))
def input_photo_markup(root):
    p=Path(root)/'assets/cover-photo.jpg'
    if not p.exists():return None
    c=load_credit(root)
    rw,rh=c.get('cover_ratio',[9,4]);vh=900*rh//rw
    enc=base64.b64encode(p.read_bytes()).decode()
    return f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 900 {vh}" overflow="hidden" preserveAspectRatio="xMidYMid meet"><image x="0" y="0" width="900" height="{vh}" preserveAspectRatio="none" xlink:href="data:image/jpeg;base64,{enc}"/></svg>'

def append_credit(doc,root,lang):
    """Render a small, transparent, linked source credit and embed it as PDF vector/text."""
    from weasyprint import HTML
    c=load_credit(root)
    if not c:return None
    page=doc[-1];label='Image credit' if lang=='en' else '图片来源'
    spans=[s for b in page.get_text('dict')['blocks'] if 'lines' in b for l in b['lines'] for s in l['spans'] if s['text'].strip()]
    body_bottom=max(s['bbox'][3] for s in spans if s['bbox'][1]<800)
    footer_top=min((s['bbox'][1] for s in spans if s['bbox'][1]>=800),default=810)
    x0,x1=53.86,541.4;top=body_bottom+5.5;bottom=footer_top-4.5
    width=x1-x0;height=bottom-top
    def item(value,url):
        val=escape(value)
        if url:
            nowrap=' style="white-space:nowrap"' if 'Stojković' in c['creator'] and url==c['license_url'] else ''
            return f'<a href="{escape(url,quote=True)}"{nowrap}>{val}</a>'
        if 'Stojković' in c['creator'] and '原图经' in value:return f'<span style="white-space:nowrap">{val}</span>'
        return val
    credit_text=''.join(item(v,u) for v,u in segments(c,lang))
    latin_diacritics=any(ord(ch)>127 and 'LATIN' in unicodedata.name(ch,'') for ch in c['creator']+c['title'])
    credit_font="'DejaVu Sans','Noto Sans CJK SC',sans-serif" if latin_diacritics else "'Noto Sans CJK SC','DejaVu Sans',sans-serif"
    selected=None
    # The small PDF's media box is identical to the available space on the target page.
    # Thus no scaling of either the old page or the new text is needed.
    for hsize in (17,13,11,0):
        for size in (8.5,8.2,8,7.7):
            heading=f'<h2>{escape(label)}</h2>' if hsize else ''
            prefix='' if hsize else f'<strong>{escape(label)}{"：" if lang=="zh" else ": "}</strong>'
            stylesheet=f"""@page {{size:{width}pt {height}pt; margin:0;}}
html,body {{margin:0;padding:0;color:#000;background-color:transparent;}}
body{{font-family:{credit_font};font-size:{size}pt;line-height:1.35;}}
h2{{font-family:'Noto Serif CJK SC','DejaVu Serif',serif;font-size:{hsize or 11}pt;line-height:1.2;margin:0 0 1.6pt;font-weight:700;}}
p{{margin:0;overflow-wrap:break-word;white-space:normal;}}a{{color:#000;text-decoration:none;}}"""
            html=f'<html lang="{lang}"><head><meta charset="utf-8"><style>{stylesheet}</style></head><body>{heading}<p>{prefix}{credit_text}</p></body></html>'
            data=HTML(string=html).write_pdf()
            tiny=fitz.open(stream=data,filetype='pdf')
            if len(tiny)!=1:
                tiny.close();continue
            t=tiny[0]
            strs=[s for b in t.get_text('dict')['blocks'] if 'lines' in b for l in b['lines'] for s in l['spans'] if s['text'].strip()]
            norm=lambda x:re.sub(r'\s+','',x)
            expected=norm(label+''.join(v for v,u in segments(c,lang)))
            got=norm(t.get_text()).replace('图片来源：','图片来源').replace('Imagecredit:','Imagecredit')
            if not strs or max(s['bbox'][3] for s in strs)>height+.2 or any(s['bbox'][0]<-.1 or s['bbox'][2]>width+.2 or s['color']!=0 for s in strs) or got!=expected:
                tiny.close();continue
            selected=(tiny,max(s['bbox'][3] for s in strs),size,hsize);break
        if selected:break
    assert selected,(Path(root),lang,height,c['title'])
    tiny,used,size,hsize=selected
    region=fitz.Rect(x0,top,x1,bottom)
    page.show_pdf_page(region,tiny,0,keep_proportion=False,overlay=True)
    for link in tiny[0].get_links():
        if link['kind']!=fitz.LINK_URI:continue
        f=link['from'];dest=fitz.Rect(x0+f.x0,top+f.y0,x0+f.x1,top+f.y1)
        page.insert_link({'kind':fitz.LINK_URI,'from':dest,'uri':link['uri']})
    tiny.close()
    return [x0,top,x1,top+used]

def update_pdf(source,destination,root,lang,overlay=True):
    c=load_credit(root)
    assert c,root
    d=fitz.open(source);p=d[0]
    if overlay:
        # Eliminate the old artwork instead of leaving it concealed beneath the photograph.
        p.add_redact_annot(COVER,fill=None,cross_out=False)
        p.apply_redactions(images=fitz.PDF_REDACT_IMAGE_REMOVE,graphics=fitz.PDF_REDACT_LINE_ART_REMOVE_IF_TOUCHED,text=fitz.PDF_REDACT_TEXT_NONE)
        rw,rh=c.get('cover_ratio',[9,4]);frame=fitz.Rect(COVER.x0,COVER.y1-COVER.width*rh/rw,COVER.x1,COVER.y1)
        assert not any(fitz.Rect(s['bbox']).intersects(frame) for b in p.get_text('dict')['blocks'] if 'lines' in b for l in b['lines'] for s in l['spans'] if s['text'].strip())
        p.insert_image(frame,filename=str(Path(root)/'assets/cover-photo.jpg'),keep_proportion=False,overlay=True)
    credit=append_credit(d,root,lang)
    dest=Path(destination)
    if Path(source).resolve()==dest.resolve():
        tmp=dest.with_suffix('.tmp.pdf');d.save(tmp,garbage=4,deflate=True);d.close();tmp.replace(dest)
    else:d.save(dest,garbage=4,deflate=True);d.close()
    return credit

def finish_render(path,root,lang):
    if load_credit(root):return update_pdf(path,path,root,lang,overlay=False)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True)
    p.add_argument('--input',type=Path,required=True);p.add_argument('--output',type=Path,required=True);p.add_argument('--lang',choices=['zh','en'],required=True)
    a=p.parse_args();print(update_pdf(a.input,a.output,a.root,a.lang))
