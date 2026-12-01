const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1800,height:1200},deviceScaleFactor:+(process.env.DSF||2)});
const out=path.resolve('../premium');fs.mkdirSync(out,{recursive:true});
const only=process.argv[2];
for(const f of fs.readdirSync('premium').filter(f=>f.endsWith('.html')&&(!only||f.startsWith(only))).sort()){
 await p.goto('file://'+path.resolve('premium',f),{waitUntil:'networkidle'});
 await p.evaluate(()=>Promise.all(['20px KD','italic 20px KD','300 20px "Inter Tight"','400 20px "Inter Tight"','13px "Geist Mono"'].map(x=>document.fonts.load(x,'aąėž'))));
 await p.waitForTimeout(200);
 await p.screenshot({path:path.join(out,'ti-amo-'+f.replace('.html','.jpg')),type:'jpeg',quality:92});}
await b.close()})();
