import {build} from 'esbuild';
import {readFile, writeFile} from 'node:fs/promises';
import {fileURLToPath} from 'node:url';
import path from 'node:path';
const root=fileURLToPath(new URL('../',import.meta.url));
const outdir=path.join(root,'docs/assets');
const r=await build({absWorkingDir:root, entryPoints:{'research-motion':'web-motion/index.jsx'},
  outdir, bundle:true, platform:'browser', format:'esm', target:['es2020'], minify:true,
  jsx:'automatic',define:{'process.env.NODE_ENV':'"production"'}, charset:'utf8',
  legalComments:'inline', metafile:true, logLevel:'info'
});
const pkgs = [...new Set(Object.keys(r.metafile.inputs).filter(s=>s.startsWith('node_modules/')).map(s=>s.split('/')[1]))].sort();
let notices = await readFile(path.join(root,'web-motion/REACT-BITS-LICENSE.txt'),'utf8');
for(const pkg of pkgs) {
  const dir=path.join(root,'node_modules',pkg), meta=JSON.parse(await readFile(path.join(dir,'package.json'),'utf8'));
  notices += '\n\n====================\n'+pkg+' '+meta.version+'\n'+(meta.homepage || '')+'\n\n';
  if(pkg==='gsap'){
    const source=await readFile(path.join(dir,'gsap-core.js'),'utf8'); const header=source.match(/\/\*![\s\S]*?\*\//);
    notices+=(header?.[0] || '')+'\n'+meta.license+'\n'+(await readFile(path.join(root,'web-motion/GSAP-LICENSE.txt'),'utf8')); continue;
  }
  let seen=false;
  for(const name of ['LICENSE','LICENSE.md','LICENSE.txt','CopyrightNotice.txt']){
    try {notices+=await readFile(path.join(dir,name),'utf8'); notices+='\n'; seen=true;} catch(e) {if(e.code!=='ENOENT') throw e;}
  }
  if(!seen) throw new Error('Missing license text: '+pkg);
}
await writeFile(path.join(outdir,'research-motion.NOTICES.txt'),notices.trimEnd()+'\n');
