const {chromium}=require('playwright');const J=require('./jobs.json');
(async()=>{const b=await chromium.launch();
const l=await b.newPage({viewport:{width:1000,height:346}});await l.setContent('<body style="margin:0"><img src="data:image/svg+xml;base64,'+require('fs').readFileSync('logo.svg').toString('base64')+'" style="width:1000px;display:block">');await l.waitForTimeout(500);await l.screenshot({path:'logo_raw.png',omitBackground:true});
require('child_process').execSync(`python3 -c "from PIL import Image;im=Image.open('logo_raw.png').convert('RGBA');bb=im.getchannel('A').getbbox();im.crop(bb).save('logo.png');print(bb)"`,{stdio:'inherit'});
await Promise.all(J.map(async n=>{const p=await b.newPage();await p.goto('file://'+process.cwd()+'/'+n+'.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
const o=await p.evaluate(()=>[...document.querySelectorAll('.pg')].map((s,i)=>{const f=s.querySelector('.ft');const lim=(f?f.getBoundingClientRect().top:s.getBoundingClientRect().bottom-40)-8;let m=0;s.querySelectorAll(':scope > *:not(.ft)').forEach(e=>{m=Math.max(m,e.getBoundingClientRect().bottom)});return [i+1,Math.round(lim-m)]}));
console.log(n,JSON.stringify(o));await p.pdf({path:n+'.pdf',preferCSSPageSize:true,printBackground:true});await p.close();}));await b.close();})();
