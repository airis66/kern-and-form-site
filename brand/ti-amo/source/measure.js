const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+process.cwd()+'/marks-measure.html');
const r=await p.evaluate(()=>Object.fromEntries([...document.querySelectorAll('svg')].map(s=>{const bb=s.querySelector('g').getBBox();return [s.id,[bb.x,bb.y,bb.width,bb.height]]})));
require('fs').writeFileSync('marks-bbox.json',JSON.stringify(r));console.log(r);await b.close()})();
