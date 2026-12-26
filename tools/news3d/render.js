// Kocaeli Radar 3D: kareleri çizer. Kullanım: node render.js <url> <fps> <outdir> <i0> <i1>
const {chromium}=require('playwright');
(async()=>{const [url,fps,outdir,i0,i1]=process.argv.slice(2);
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await b.newPage({viewport:{width:1080,height:1920}});
p.on('pageerror',e=>{console.log('PAGEERROR',e.message);process.exit(2)});p.on('console',m=>{if(m.type()==='error')console.log('CONSOLE',m.text())});
await p.goto(url);await p.waitForFunction('window.ready===true',{timeout:120000});
const list=i0.includes(',')?i0.split(',').filter(x=>x!=='').map(Number):Array.from({length:+i1-+i0},(_,k)=>+i0+k);
for(const i of list){await p.evaluate(t=>window.renderAt(t),i/(+fps));await p.screenshot({path:`${outdir}/f${String(i).padStart(5,'0')}.jpg`,type:'jpeg',quality:94});}
await b.close()})().catch(e=>{console.log('ERR',e.message);process.exit(1)});
