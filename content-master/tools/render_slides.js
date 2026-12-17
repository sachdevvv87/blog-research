// Usage: node render_slides.js decks.json [deckId ...]
// Renders each deck to ../slides/<deckId>/slide-N.png (1080x1350) in Sachin's website theme
// and writes ../slides/manifest.json (deckId -> files). Photo on the cover only. No emojis.
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const A = path.join(__dirname, 'assets');
const b64 = f => fs.readFileSync(path.join(A, f)).toString('base64');
const FONT = b64('DMSerifDisplay.ttf'), PHOTO = b64('sachin-headshot.jpg');
const esc = s => String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
const hl = (t, h) => h && t.includes(h) ? esc(t).replace(esc(h), `<span class="g">${esc(h)}</span>`) : esc(t);

const css = `
@font-face{font-family:'DMS';src:url(data:font/ttf;base64,${FONT})}
*{box-sizing:border-box;margin:0;padding:0}
body{width:1080px;height:1350px;background:#07090F;font-family:'Inter',sans-serif;color:#C4CDD9;position:relative;overflow:hidden}
.glow1{position:absolute;right:-220px;top:-220px;width:760px;height:760px;border-radius:50%;background:radial-gradient(circle,rgba(108,92,231,.38),transparent 68%)}
.glow2{position:absolute;left:-240px;bottom:-240px;width:760px;height:760px;border-radius:50%;background:radial-gradient(circle,rgba(0,212,170,.26),transparent 68%)}
.logo{position:absolute;left:72px;top:64px;font-family:'DMS';font-size:44px;color:#fff}.logo i{color:#00D4AA;font-style:normal}
.num{position:absolute;right:72px;top:74px;font-size:26px;font-weight:600;color:#8892A4;letter-spacing:2px}
.main{position:absolute;left:72px;right:72px;top:190px;bottom:190px;display:flex;flex-direction:column;justify-content:center}
.label{font-size:24px;font-weight:700;letter-spacing:5px;text-transform:uppercase;color:#00D4AA;margin-bottom:28px}
h1,h2{font-family:'DMS';font-weight:400;color:#fff;line-height:1.08}
h1{font-size:92px}h2{font-size:74px}
.g{background:linear-gradient(90deg,#00D4AA,#6C5CE7);-webkit-background-clip:text;color:transparent}
.body{font-size:36px;line-height:1.5;margin-top:34px;color:#C4CDD9}
.big{font-family:'DMS';font-size:230px;line-height:1;background:linear-gradient(90deg,#00D4AA,#6C5CE7);-webkit-background-clip:text;color:transparent;margin-bottom:10px}
.items{margin-top:34px;display:flex;flex-direction:column;gap:16px}
.item{background:#0E1117;border:1px solid rgba(255,255,255,.07);border-radius:24px;padding:22px 28px;font-size:30px;line-height:1.35;color:#C4CDD9;display:flex;gap:20px}
.item b{color:#00D4AA;font-weight:700;min-width:44px}
.src{margin-top:30px;font-size:24px;color:#8892A4}
.btn{display:inline-block;margin-top:44px;background:#6C5CE7;color:#fff;font-weight:600;font-size:34px;padding:26px 54px;border-radius:999px;align-self:flex-start}
.photo{width:330px;height:330px;border-radius:50%;border:8px solid #6C5CE7;object-fit:cover;margin-bottom:44px;box-shadow:0 0 70px rgba(108,92,231,.5)}
.pill{display:inline-block;align-self:flex-start;border:1px solid rgba(0,212,170,.5);color:#00D4AA;font-size:24px;font-weight:700;letter-spacing:3px;text-transform:uppercase;padding:12px 26px;border-radius:999px;margin-bottom:34px}
.foot{position:absolute;left:72px;right:72px;bottom:62px;display:flex;justify-content:space-between;align-items:center;font-size:26px;color:#8892A4}
.foot b{color:#fff;font-weight:600}
.swipe{background:#6C5CE7;color:#fff;font-weight:600;padding:14px 34px;border-radius:999px;font-size:26px}
.two{display:flex;flex-direction:column;gap:26px;margin-top:40px}
.panel{background:#0E1117;border:1px solid rgba(255,255,255,.07);border-radius:28px;padding:40px}
.panel .t{font-size:24px;font-weight:700;letter-spacing:4px;text-transform:uppercase;margin-bottom:18px;color:#8892A4}
.panel.a .t{color:#00D4AA}.panel p{font-family:'DMS';font-size:46px;line-height:1.2;color:#fff}.panel.b p{color:#8892A4}

.grid{position:absolute;inset:0;background-image:radial-gradient(rgba(255,255,255,.07) 2px,transparent 2px);background-size:54px 54px;-webkit-mask-image:linear-gradient(180deg,transparent 0%,#000 30%,#000 70%,transparent 100%)}
.rings{position:absolute;right:-260px;top:120px;width:760px;height:760px;border-radius:50%;border:2px solid rgba(108,92,231,.25);box-shadow:inset 0 0 0 90px rgba(108,92,231,.03),0 0 0 90px rgba(0,212,170,.03)}
.ico{width:96px;height:96px;border-radius:26px;background:linear-gradient(135deg,rgba(0,212,170,.18),rgba(108,92,231,.22));border:1px solid rgba(255,255,255,.12);display:flex;align-items:center;justify-content:center;margin-bottom:30px}
.ico svg{width:52px;height:52px;stroke:#00D4AA;fill:none;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.viz{margin-top:40px}
.donutwrap{display:flex;align-items:center;gap:44px;margin-top:30px}
.donutwrap .t{font-family:'DMS';font-size:60px;color:#fff;line-height:1.1}
.stack{display:flex;height:96px;border-radius:24px;overflow:hidden;border:1px solid rgba(255,255,255,.08);margin-top:12px}
.stack div{display:flex;align-items:center;justify-content:center;font-weight:700;font-size:28px;color:#fff}
.lg{display:flex;justify-content:space-between;font-size:26px;margin-top:16px;color:#8892A4}
.lg b{color:#fff}
.steps{margin-top:40px;position:relative;display:flex;flex-direction:column;gap:30px}
.steps:before{content:'';position:absolute;left:35px;top:36px;bottom:36px;width:3px;background:linear-gradient(180deg,#00D4AA,#6C5CE7)}
.st{display:flex;gap:30px;align-items:center;position:relative}
.st .c{width:72px;height:72px;border-radius:50%;background:#0E1117;border:3px solid #00D4AA;color:#fff;font-family:'DMS';font-size:36px;display:flex;align-items:center;justify-content:center;flex:none}
.st .x{font-size:32px;line-height:1.35;color:#C4CDD9;background:#0E1117;border:1px solid rgba(255,255,255,.07);border-radius:22px;padding:22px 28px;flex:1}
.vs{display:flex;flex-direction:column;gap:22px;margin-top:40px}
.vs .a,.vs .b{border-radius:28px;padding:34px 38px;border:1px solid rgba(255,255,255,.08)}
.vs .a{background:#0E1117}.vs .b{background:linear-gradient(135deg,rgba(0,212,170,.16),rgba(108,92,231,.22));border-color:rgba(0,212,170,.45);box-shadow:0 0 60px rgba(108,92,231,.25)}
.vs .tg{font-size:24px;font-weight:700;letter-spacing:4px;text-transform:uppercase;color:#8892A4;margin-bottom:10px}.vs .b .tg{color:#00D4AA}
.vs .tx{font-family:'DMS';font-size:54px;line-height:1.12;color:#fff}.vs .a .tx{color:#8892A4}
.vs .mid{align-self:center;font-size:24px;font-weight:700;letter-spacing:5px;color:#6C5CE7}
.score{margin-top:36px;display:flex;flex-direction:column;gap:20px}
.sr{display:flex;align-items:center;gap:24px}.sr .n{font-family:'DMS';font-size:64px;color:#fff;width:70px}
.sr .bar{height:64px;border-radius:18px;background:linear-gradient(90deg,#00D4AA,#6C5CE7);display:flex;align-items:center;padding-left:26px;font-size:28px;font-weight:600;color:#07090F;white-space:nowrap}
.sr .bar.z{background:#141824;color:#8892A4;border:1px dashed rgba(255,255,255,.2)}
.chips{display:flex;gap:12px;margin-bottom:26px}.chip{padding:10px 22px;border-radius:999px;font-size:22px;font-weight:700;letter-spacing:3px;text-transform:uppercase;background:#0E1117;border:1px solid rgba(255,255,255,.1);color:#8892A4}.chip.on{background:#6C5CE7;color:#fff;border-color:#6C5CE7}
.prog{position:absolute;left:72px;right:72px;bottom:130px;height:6px;border-radius:6px;background:rgba(255,255,255,.08)}.prog i{display:block;height:100%;border-radius:6px;background:linear-gradient(90deg,#00D4AA,#6C5CE7)}
`;

const ICONS={
search:'<circle cx="11" cy="11" r="7"/><path d="M16.5 16.5L21 21"/>',
chart:'<path d="M3 20h18"/><rect x="5" y="11" width="3" height="7"/><rect x="10.5" y="6" width="3" height="12"/><rect x="16" y="9" width="3" height="9"/>',
target:'<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.5"/>',
filter:'<path d="M3 5h18l-7 8v6l-4-2v-4z"/>',
list:'<path d="M8 6h13M8 12h13M8 18h13"/><circle cx="4" cy="6" r="1"/><circle cx="4" cy="12" r="1"/><circle cx="4" cy="18" r="1"/>',
doc:'<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M9 8h6M9 12h6M9 16h4"/>',
user:'<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 4-6 8-6s8 2 8 6"/>',
repeat:'<path d="M17 2l4 4-4 4"/><path d="M3 11V9a3 3 0 013-3h15"/><path d="M7 22l-4-4 4-4"/><path d="M21 13v2a3 3 0 01-3 3H3"/>',
shield:'<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/>',
chat:'<path d="M4 5h16v11H9l-5 4z"/>',
book:'<path d="M4 5a2 2 0 012-2h13v16H6a2 2 0 00-2 2z"/><path d="M4 21V5"/>',
phone:'<rect x="7" y="2" width="10" height="20" rx="2"/><path d="M11 18h2"/>'};
const icon=n=>n?`<div class="ico"><svg viewBox="0 0 24 24">${ICONS[n]}</svg></div>`:'';
function donut(v,label){const r=120,c=2*Math.PI*r,d=c*v/100;
return `<div class="donutwrap"><svg width="320" height="320" viewBox="0 0 320 320"><defs><linearGradient id="gd" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#00D4AA"/><stop offset="1" stop-color="#6C5CE7"/></linearGradient></defs><circle cx="160" cy="160" r="${r}" fill="none" stroke="#141824" stroke-width="36"/><circle cx="160" cy="160" r="${r}" fill="none" stroke="url(#gd)" stroke-width="36" stroke-linecap="round" stroke-dasharray="${d} ${c}" transform="rotate(-90 160 160)"/><text x="160" y="178" text-anchor="middle" font-family="DMS" font-size="76" fill="#fff">${v}%</text></svg><div class="t">${esc(label||'')}</div></div>`;}
function stack(a,la,lb){return `<div class="viz"><div class="stack"><div style="width:${Math.max(a,9)}%;background:linear-gradient(90deg,#00D4AA,#6C5CE7)"></div><div style="flex:1;background:#141824;color:#8892A4"></div></div><div class="lg"><span><b>${esc(la)}</b></span><span>${esc(lb)}</span></div></div>`;}

function html(deck, s, i, n) {
  const last = i === n - 1, cover = s.kind === 'cover';
  let m = '';
  if (s.icon && !cover) m += icon(s.icon);
  if (cover) m += `<img class="photo" src="data:image/jpeg;base64,${PHOTO}">`;
  if (s.tag) m += `<div class="pill">${esc(s.tag)}</div>`;
  else if (s.label) m += `<div class="label">${esc(s.label)}</div>`;
  if (s.big) m += `<div class="big">${esc(s.big)}</div>`;
  if (s.title) m += `<${cover ? 'h1' : 'h2'}>${hl(s.title, s.hl)}</${cover ? 'h1' : 'h2'}>`;
  if (s.panels) m += `<div class="two">${s.panels.map((p, k) => `<div class="panel ${k ? 'a' : 'b'}"><div class="t">${esc(p.tag)}</div><p>${esc(p.text)}</p></div>`).join('')}</div>`;
  if (s.donut) m += donut(s.donut[0], s.donut[1]);
  if (s.stack) m += stack(s.stack[0], s.stack[1], s.stack[2]);
  if (s.versus) m += `<div class="vs"><div class="a"><div class="tg">${esc(s.versus[0][0])}</div><div class="tx">${esc(s.versus[0][1])}</div></div><div class="mid">VS</div><div class="b"><div class="tg">${esc(s.versus[1][0])}</div><div class="tx">${esc(s.versus[1][1])}</div></div></div>`;
  if (s.steps) m += `<div class="steps">${s.steps.map((x,k)=>`<div class="st"><div class="c">${k+1}</div><div class="x">${esc(x)}</div></div>`).join('')}</div>`;
  if (s.score) m += `<div class="score">${s.score.map(x=>`<div class="sr"><div class="n">${x[0]}</div><div class="bar ${x[0]==0?'z':''}" style="width:${x[0]==0?300:150+x[0]*190}px">${esc(x[1])}</div></div>`).join('')}</div>`;
  if (s.chips) m = `<div class="chips">${s.chips.map((c,k)=>`<span class="chip ${k==s.on?'on':''}">${esc(c)}</span>`).join('')}</div>` + m;
  if (s.body) m += `<div class="body">${esc(s.body)}</div>`;
  if (s.items) m += `<div class="items">${s.items.map(x => `<div class="item"><b style="min-width:${String(x[0]).length>2?110:44}px">${esc(x[0])}</b><span>${esc(x[1])}</span></div>`).join('')}</div>`;
  if (s.source) m += `<div class="src">${esc(s.source)}</div>`;
  if (s.button) m += `<div class="btn">${esc(s.button)}</div>`;
  return `<html><head><meta charset="utf-8"><style>${css}</style></head><body><div class="glow1"></div><div class="glow2"></div><div class="grid"></div>${cover?'<div class="rings"></div>':''}
<div class="logo">Sachin<i>.</i></div>${n > 1 ? `<div class="num">${String(i + 1).padStart(2, '0')} / ${String(n).padStart(2, '0')}</div>` : ''}
<div class="main">${m}</div>
${n>1?`<div class="prog"><i style="width:${Math.round((i+1)/n*100)}%"></i></div>`:''}<div class="foot"><span><b>Sachin Devmurari</b> &nbsp;sachindevmurari.com</span>${last || n === 1 ? '' : '<span class="swipe">Swipe</span>'}</div></body></html>`;
}
(async () => {
  const decks = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const only = process.argv.slice(3);
  const out = path.join(__dirname, '..', 'slides');
  const manifest = {};
  const br = await chromium.launch(); const pg = await br.newPage({ viewport: { width: 1080, height: 1350 } });
  for (const d of decks) {
    if (only.length && !only.includes(d.id)) continue;
    fs.mkdirSync(path.join(out, d.id), { recursive: true }); manifest[d.id] = [];
    for (let i = 0; i < d.slides.length; i++) {
      await pg.setContent(html(d, d.slides[i], i, d.slides.length)); await pg.evaluate(() => document.fonts.ready);
      const f = path.join(out, d.id, `slide-${i + 1}.png`); await pg.screenshot({ path: f }); manifest[d.id].push(f);
    }
  }
  fs.writeFileSync(path.join(out, 'render-log.json'), JSON.stringify(manifest, null, 2));
  await br.close(); console.log(Object.entries(manifest).map(([k, v]) => k + ': ' + v.length).join('\n'));
})();
