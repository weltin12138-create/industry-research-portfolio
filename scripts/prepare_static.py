"""Copy only the public web root and bind its SEO URLs to the chosen host.
Usage: python scripts/prepare_static.py --site-url https://www.example.com/ --out build/site
"""
import argparse,shutil,sys,re,os
from urllib.parse import unquote
from urllib.parse import urlsplit
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
from research_site.site_url import DEFAULT_SITE_URL, LEGACY_SITE_URL
def main():
    p=argparse.ArgumentParser();p.add_argument('--site-url',required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args()
    u=urlsplit(a.site_url); dest=a.out.resolve();source=ROOT/'docs'
    if u.scheme!='https' or not u.hostname or u.username or u.password or u.query or u.fragment or '..' in u.path.split('/'):p.error('Use an absolute HTTPS site URL.')
    if dest==source or dest.is_relative_to(source) or source.is_relative_to(dest) or dest.exists() and any(dest.iterdir()):p.error('Choose a new or empty output directory outside docs.')
    url=a.site_url.rstrip('/')+'/'
    raw='https://raw.githubusercontent.com/weltin12138-create/industry-research-portfolio/main/'
    copied=set()
    for f in source.rglob('*'):
        if not f.is_file() or f==source/'CNAME':continue
        t=dest/f.relative_to(source);t.parent.mkdir(parents=True,exist_ok=True)
        if f.suffix in ('.html','.xml','.txt'):
            text=f.read_text('utf-8').replace(DEFAULT_SITE_URL,url).replace(LEGACY_SITE_URL,url)
            if f.suffix=='.html':
                def asset(m):
                    source_url=m[1];relative=unquote(source_url[len(raw):]);item=(ROOT/relative).resolve()
                    if not item.is_relative_to(ROOT) or not item.is_file() or item.suffix.lower() not in {'.pdf','.xlsx','.csv','.json'}:raise ValueError('Unapproved or missing file: '+relative)
                    target=dest/'downloads'/item.relative_to(ROOT)
                    if item not in copied:
                        target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(item,target);copied.add(item)
                    return 'href="'+os.path.relpath(target,t.parent).replace(os.sep,'/')+'"'
                text=re.sub('href="('+re.escape(raw)+'[^"]+)"',asset,text)
            t.write_text(text,'utf-8',newline='\n')
        else:shutil.copy2(f,t)
    print('Public web root:',dest,'; base:',url)
if __name__=='__main__':main()

