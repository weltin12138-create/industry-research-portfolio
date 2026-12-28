# Font subset uses a local OFL face; build generates the derivative on demand.
from pathlib import Path
import os
import json
from fontTools.ttLib import TTFont
from fontTools import subset
from fontTools.varLib.instancer import instantiateVariableFont
def prepare(d,base):
    requested=Path(os.environ.get('NOTO_SERIF_SC_FONT',str(Path(os.environ.get('WINDIR',r'C:\Windows'))/'Fonts'/'NotoSerifSC-VF.ttf')))
    if not requested.is_file():raise FileNotFoundError('For native Chinese bold title embedding set NOTO_SERIF_SC_FONT to a Noto Serif SC variable true-type face.')
    outfile=base/'assets'/'serif-heading-bold-local.ttf'
    bf=TTFont(requested)
    name=bf['name'];print('heading face:',name.getDebugName(1),name.getDebugName(6),name.getDebugName(0))
    if 'OFL' not in (name.getDebugName(14) or '') and 'Open Font License' not in (name.getDebugName(13) or ''):raise ValueError('Only the expected OFL font is eligible.')
    # Exact heading characters plus printable ASCII and common editorial punctuation.
    text=d['title']['zh']+''.join(s['title']['zh'] for s in d['sections'])+'研究范围与说明资料来源图片来源设备需求的情景与敏感性'
    text+=''.join(chr(c) for c in range(32,127))+'：，、；（）。？《》·—–'
    opts=subset.Options();opts.layout_features=['*'];opts.name_IDs=['*'];opts.name_legacy=True;opts.name_languages=['*'];opts.retain_gids=True
    subsetter=subset.Subsetter(options=opts);subsetter.populate(text=text);subsetter.subset(bf)
    bf=instantiateVariableFont(bf,{'wght':700},inplace=True,updateFontNames=False)
    # Mark the locally-generated derivative clearly and avoid any original reserved naming.
    nm=bf['name']
    for id,val in {1:'Weltin Report Serif',2:'Bold',3:'Weltin Report Serif Bold Print 1.0',4:'Weltin Report Serif Bold',6:'WeltinReportSerif-Bold',16:'Weltin Report Serif',17:'Bold'}.items():
        for platform,enc,lang in [(3,1,1033),(1,0,0)]:nm.setName(val,id,platform,enc,lang)
    bf['OS/2'].usWeightClass=700
    bf['head'].macStyle|=1
    bf['OS/2'].fsSelection=(bf['OS/2'].fsSelection|32)&~64
    cmap=bf.getBestCmap();missing=[x for x in set(text) if ord(x) not in cmap]
    if any(ord(x)>=128 for x in missing):raise ValueError(f'Missing heading glyphs: {missing}')
    if 'fvar' in bf:raise ValueError('Static bold instancing incomplete')
    bf.save(outfile)
    print('static local heading face verified:', outfile.name, outfile.stat().st_size, 'weight',bf['OS/2'].usWeightClass)
if __name__=='__main__':
    b=Path(__file__).parent;prepare(json.loads((b/'report.json').read_text(encoding='utf-8-sig')),b)
