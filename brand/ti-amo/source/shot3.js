const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1800,height:1200},deviceScaleFactor:2});
fs.mkdirSync('../final',{recursive:true});
for(const f of fs.readdirSync('.').filter(f=>/^v-.*\.html$/.test(f)).sort()){await p.goto('file://'+process.cwd()+'/'+f);
await p.evaluate(()=>Promise.all(['20px KD','italic 20px KD','300 20px "Inter Tight"','400 20px "Inter Tight"','14px "Geist Mono"'].map(x=>document.fonts.load(x,'aąėž'))));await p.waitForTimeout(250);
await p.screenshot({path:'../final/ti-amo-'+f.slice(2,-5)+'.jpg',type:'jpeg',quality:90});}
await b.close()})();
