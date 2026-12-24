const {chromium}=require('playwright');const J=require('./jobs.json'),fs=require('fs');
(async()=>{const b=await chromium.launch();
const l=await b.newPage({viewport:{width:1000,height:346}});await l.setContent('<body style="margin:0"><img src="data:image/svg+xml;base64,'+fs.readFileSync('logo.svg').toString('base64')+'" style="width:1000px;display:block">');await l.waitForTimeout(500);await l.screenshot({path:'logo_raw.png',omitBackground:true});
require('child_process').execSync(`python3 -c "from PIL import Image;im=Image.open('logo_raw.png').convert('RGBA');im.crop(im.getchannel('A').getbbox()).save('logo.png')"`);
for(const n of J){const p=await b.newPage({viewport:{width:1200,height:630},deviceScaleFactor:2});await p.goto('file://'+__dirname+'/'+n+'.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
console.log(n,await p.evaluate(()=>[...document.querySelectorAll('h1,.chips span:last-child,.desc')].map(e=>{const r=document.createRange();r.selectNodeContents(e);const q=r.getBoundingClientRect();return [Math.round(q.right),Math.round(q.bottom)]})));
await p.screenshot({path:'../'+n+'.png'});await p.close();}await b.close();})();
