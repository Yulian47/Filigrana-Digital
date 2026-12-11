const { chromium } = require(process.argv[2]); const fs = require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
for(const f of fs.readdirSync('/home/user/scratch/pdf').filter(x=>x.endsWith('.html'))){
 await p.goto('file:///home/user/scratch/pdf/'+f);
 await p.pdf({path:'/home/user/filigrana/site2/assets/'+f.replace('.html','.pdf'),format:'A4',margin:{top:'18mm',bottom:'18mm',left:'18mm',right:'18mm'}});}
await b.close();
const V='2026-12-11', C='/home/user/filigrana/contract/new/';
fs.copyFileSync(C+'Databehandleravtale.pdf','/home/user/filigrana/site2/assets/databehandleravtale-'+V+'.pdf');})();
