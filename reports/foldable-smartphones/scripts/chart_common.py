"""Pure editable SVG chart primitives; all text black, no embedded images or external refs."""
from pathlib import Path
import csv,json
from decimal import Decimal as D
from html import escape
ROOT=Path(__file__).resolve().parents[1]
THEME=json.loads((ROOT/'theme.json').read_text());ACC=THEME['accent'];LIGHT=THEME['rule'];GRID='#D9DDE1';NEG='#C47C4D';DARK='#303C4C'
def rows(name):
 with (ROOT/'data'/name).open(encoding='utf-8-sig',newline='') as fp:return list(csv.DictReader(fp))
def n(v):return float(v)
def fmt(v,p=0,sign=False):return f'{D(v):{("+" if sign else "")},.{p}f}'.replace('-','−')
class SVG:
 def __init__(self,w,h,title):
  self.w=w;self.h=h;self.s=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><title>{escape(title)}</title>']
 def line(self,x,y,X,Y,stroke=GRID,sw=1,dash=None):
  self.s.append(f'<line x1="{x:.4f}" y1="{y:.4f}" x2="{X:.4f}" y2="{Y:.4f}" stroke="{stroke}" stroke-width="{sw}"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>')
 def rect(self,x,y,w,h,fill,**data):
  assert w>=0 and h>=0
  at=' '.join(f'data-{k.replace("_","-")}="{escape(str(v))}"' for k,v in data.items())
  self.s.append(f'<rect x="{x:.4f}" y="{y:.4f}" width="{w:.4f}" height="{h:.4f}" fill="{fill}" {at}/>')
 def text(self,x,y,value,size=22,anchor='start',bold=False):
  self.s.append(f'<text x="{x:.4f}" y="{y:.4f}" font-family="Noto Sans CJK SC, DejaVu Sans, sans-serif" font-size="{size}" font-weight="{700 if bold else 400}" fill="#000000" text-anchor="{anchor}">{escape(str(value))}</text>')
 def arrow(self,x,y,xx,fill,h=31,**data):
  dist=abs(xx-x);z=min(12,dist*.45)
  at=' '.join(f'data-{k.replace("_","-")}="{escape(str(v))}"' for k,v in data.items())
  if dist<.4:
   self.line(xx,y-h/2,xx,y+h/2,fill,.9);return
  s=1 if xx>x else -1
  pts=[(x,y-h/2),(xx-s*z,y-h/2),(xx,y),(xx-s*z,y+h/2),(x,y+h/2)]
  p=' '.join(f'{a:.4f},{b:.4f}' for a,b in pts)
  self.s.append(f'<polygon points="{p}" fill="{fill}" {at}/>')
 def save(self,name,lang):
  dst=ROOT/'assets'/f'{name}.{lang}.svg';dst.write_text(''.join(self.s)+'</svg>',encoding='utf-8')
def legend(s,items):
 for x,fill,label in items:
  s.rect(x,10,26,17,fill);s.text(x+35,25,label,21)
