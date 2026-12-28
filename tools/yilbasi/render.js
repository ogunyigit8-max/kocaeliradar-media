// node render.js sahne.json cikis_klasoru baslangic bitis adim [fps]  -> kare_%05d.jpg
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
(async()=>{const[,,js,dir,a,b,st,fps]=process.argv;const br=await chromium.launch({args:['--allow-file-access-from-files']});const p=await br.newPage({viewport:{width:1080,height:1920}});
p.on('pageerror',e=>{console.error(String(e));process.exit(1)});await p.goto('file://'+path.join(__dirname,'sahne.html'));await p.evaluate(s=>kur(s),JSON.parse(fs.readFileSync(js)));
for(let k=+a;k<+b;k+=+st){const d=await p.evaluate(t=>al(t,.95),k/(+fps||30));fs.writeFileSync(path.join(dir,'kare_'+String(k).padStart(5,'0')+'.jpg'),Buffer.from(d,'base64'))}
await br.close()})().catch(e=>{console.error(e);process.exit(1)});
