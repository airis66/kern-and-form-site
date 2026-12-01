const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
for(const dir of fs.readdirSync('../package').filter(d=>/^\d-/.test(d))){
 const out=`../package/${dir}/png`;fs.mkdirSync(out,{recursive:true});
 for(const f of fs.readdirSync(`../package/${dir}/svg`)){
  const src=fs.readFileSync(`../package/${dir}/svg/${f}`,'utf8');const vb=src.match(/viewBox="([^"]+)"/)[1].split(' ').map(Number);
  const W=f.includes('simbolis')?1600:3000;const H=Math.round(W*vb[3]/vb[2]);
  const big=f.includes('simbolis')? (H>2400?2400/H:1):1;
  const w=Math.round(W*big),h=Math.round(H*big);
  await p.setViewportSize({width:w,height:h});
  await p.setContent(`<style>*{margin:0}body{background:transparent}</style>${src.replace('<svg ',`<svg width="${w}" height="${h}" `)}`);
  await p.screenshot({path:`${out}/${f.replace('.svg','.png')}`,omitBackground:true});}}
await b.close()})();
