"""Read only a local cover SVG and a scoped non-text theme palette."""
import json,re
from pathlib import Path
from lxml import etree
from cover_photo import input_photo_markup, load_credit
def load_theme(report):
 p=Path(report)
 cfg=json.loads((p/'theme.json').read_text())
 must=('accent','table_fill','rule','cover_background')
 assert all(re.fullmatch('#[a-fA-F0-9]{6}',cfg.get(k,'')) for k in must),(p,cfg)
 photo=input_photo_markup(p)
 if photo is not None:
  xml=photo
 else:
  svg=etree.parse(str(p/'assets'/'cover.svg'),etree.XMLParser(resolve_entities=False,no_network=True))
  root=svg.getroot()
  assert root.tag.endswith('svg') and root.get('viewBox') and not any(etree.QName(n).localname in ('text','tspan','textPath','image','foreignObject','script') for n in svg.iter() if isinstance(n.tag,str)), 'Cover must be local text-free vector art'
  for n in svg.iter():
   if not isinstance(n.tag,str):continue
   for k,v in n.attrib.items():
    assert 'href' not in k or v.startswith('#'), 'No external artwork references'
    assert not k.endswith('script') and not k.startswith('on')
  root.set('preserveAspectRatio','xMidYMid meet')
  root.set('overflow','hidden')
  xml=etree.tostring(root,encoding='unicode')
 # Match original style metrics exactly; change only colors of lines, table fills, and artwork backing.
 css=f"""
 .maker{{border-color:{cfg['accent']};}}
 .chapter.sources,.exhibit{{border-top-color:{cfg['accent']};}}
 .v8-preview .coverart{{background:{cfg['cover_background']};overflow:hidden;height:69.3333mm;bottom:32.3333mm;}}
 th{{background:{cfg['table_fill']};border-bottom-color:{cfg['accent']};}}
 td,.sources p{{border-bottom-color:{cfg['rule']};}}
 blockquote,.navlist,.v6-preview .methods,.v8-preview .methods{{border-color:{cfg['rule']};}}
 .v8-preview .coverart svg {{overflow:hidden;height:69.3333mm;}}
 """
 if photo is not None:
  rw,rh=load_credit(p).get("cover_ratio",[9,4]);height=min(118,69.3333*(rh/rw)/(4/9))
  css=css.replace("69.3333mm",f"{height:.4f}mm")
  if height==118:css+= "\n.v8-preview .coverart {background:white;}\n"
 return xml,css
