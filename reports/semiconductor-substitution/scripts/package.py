"""Save approved, user-editable source evidence and outputs in an offline archive. No publishing."""
from pathlib import Path
import zipfile,hashlib,json
D=Path(__file__).resolve().parents[1]
def build():
 entries=[D/'README.md',D/'README.en.md',D/'复现说明.md',D/'report_brief.md',D/'report.json',D/'theme.json']+list(D.glob('*.csv'))
 for sub,pat in [('data','*.csv'),('assets','*.svg'),('scripts','*.py'),('output','semiconductor-substitution-report-*.pdf'),('output','*.xlsx')]:
  entries+=list((D/sub).glob(pat))
 entries=sorted(set(entries));assert all(p.exists() for p in entries);assert any(p.name=='source_log.csv' for p in entries),'Final numbered source log not present'
 sums={str(p.relative_to(D)):hashlib.sha256(p.read_bytes()).hexdigest() for p in entries}
 out=D/'output'/'半导体国产替代研究_中文可编辑资料包_V2.zip'
 with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED,compresslevel=7) as z:
  for p in entries:z.write(p,str(p.relative_to(D)))
  z.writestr('SHA256.json',json.dumps(sums,ensure_ascii=False,indent=2)+'\n')
 with zipfile.ZipFile(out) as z:
  assert z.testzip() is None
  for fp,digest in sums.items():assert hashlib.sha256(z.read(fp)).hexdigest()==digest
 print(out,len(entries),hashlib.sha256(out.read_bytes()).hexdigest(),out.stat().st_size)
if __name__=='__main__':build()
