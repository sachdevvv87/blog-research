import json,html
E=html.escape
CSS='''*{box-sizing:border-box}body{margin:0}
.t{width:1200px;height:630px;position:relative;overflow:hidden;font-family:Inter,Arial,sans-serif}
.left{position:absolute;left:56px;top:58px;width:640px}
h1{margin:0;font-weight:800;line-height:1.08;letter-spacing:-2.5px;text-transform:uppercase;white-space:nowrap}
h1 .hl{display:inline-block;border:2px solid;border-radius:16px;padding:0 12px;line-height:1.02;margin:0 -2px}
.series{font-weight:800;font-size:15px;letter-spacing:.12em;text-transform:uppercase;margin-bottom:16px;opacity:.75}
.chips{display:flex;gap:11px;margin-top:30px}
.chips span{border-radius:999px;padding:11px 15px;font-weight:700;font-size:16px;letter-spacing:-.2px;white-space:nowrap;box-shadow:0 6px 14px rgba(23,87,58,.08)}
.desc{margin-top:26px;font-size:23px;line-height:1.45;max-width:560px;opacity:.88}
.logo{position:absolute;left:56px;bottom:46px;height:36px}
.card{position:absolute;left:700px;top:46px;width:444px;height:538px;border-radius:30px;overflow:hidden;box-shadow:0 30px 60px -20px rgba(20,70,45,.45)}
.pod{position:absolute;left:-40px;right:-40px;bottom:-250px;height:400px;border-radius:50%;background:rgba(255,255,255,.07);border-top:2px solid rgba(255,255,255,.12)}
.hand{position:absolute;font-family:Kalam,cursive;font-weight:700;color:#fff;font-size:25px;letter-spacing:.2px;white-space:nowrap}
svg.arrow{position:absolute;overflow:visible}svg.arrow path{fill:none;stroke:#fff;stroke-width:3;stroke-linecap:round;stroke-linejoin:round}
.art{position:absolute;left:0;top:130px;filter:drop-shadow(0 14px 14px rgba(0,0,0,.26))}'''
al='<svg class="arrow" style="left:50px;top:62px" width="60" height="70" viewBox="0 0 60 70"><path d="M8 4 C 0 30, 12 52, 44 60"/><path d="M30 50 L46 60 L32 70"/></svg>'
ar='<svg class="arrow" style="left:330px;top:66px" width="60" height="74" viewBox="0 0 60 74"><path d="M44 4 C 56 34, 44 56, 14 66"/><path d="M30 60 L12 66 L22 50"/></svg>'
def notes(l,r,b): return f'<div class="hand" style="left:22px;top:26px">{l}</div>{al}<div class="hand" style="right:24px;top:30px">{r}</div>{ar}<div class="hand" style="left:0;right:0;text-align:center;top:474px;font-size:26px">{b}</div>'
def svg(s): return f'<svg class="art" width="444" height="345" viewBox="0 0 444 345" font-family="Inter" font-weight="800">{s}</svg>'
# 1. a robot pushing an empty cart past a "sold out" sign
ROBOT='''<ellipse cx="222" cy="326" rx="190" ry="12" fill="rgba(0,0,0,.2)"/>
<path d="M88 70 V48" stroke="#A9C9B7" stroke-width="7" stroke-linecap="round"/><circle cx="88" cy="40" r="12" fill="#F2B53A"/>
<rect x="42" y="64" width="112" height="98" rx="24" fill="#A9C9B7"/><rect x="38" y="66" width="112" height="98" rx="24" fill="#A9C9B7"/><rect x="32" y="70" width="112" height="98" rx="24" fill="#fff"/>
<rect x="46" y="90" width="84" height="54" rx="18" fill="#1B4332"/>
<path d="M60 108 l14 14 M74 108 l-14 14" stroke="#F2B53A" stroke-width="6" stroke-linecap="round"/><path d="M102 108 l14 14 M116 108 l-14 14" stroke="#F2B53A" stroke-width="6" stroke-linecap="round"/>
<path d="M76 136 q 12 -10 24 0" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round"/>
<rect x="52" y="172" width="94" height="104" rx="22" fill="#A9C9B7"/><rect x="47" y="175" width="94" height="104" rx="22" fill="#A9C9B7"/><rect x="42" y="178" width="94" height="104" rx="22" fill="#fff"/>
<circle cx="89" cy="226" r="21" fill="#DDEBE2"/><text x="89" y="233" text-anchor="middle" font-size="19" fill="#286A46">AI</text>
<rect x="54" y="280" width="24" height="40" rx="9" fill="#C5DDCE"/><rect x="100" y="280" width="24" height="40" rx="9" fill="#C5DDCE"/>
<path d="M128 206 C 158 214, 164 206, 188 196" stroke="#fff" stroke-width="19" fill="none" stroke-linecap="round"/>
<path d="M186 186 L214 186 L246 286 H372" fill="none" stroke="#B9801F" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>
<polygon points="218,200 398,200 374,268 240,268" fill="#F2B53A"/><polygon points="218,200 398,200 384,184 232,184" fill="#B9801F"/><polygon points="230,196 388,196 378,188 238,188" fill="#7A5310"/>
<g stroke="#fff" stroke-width="4" opacity=".75"><path d="M252 206 L262 262"/><path d="M285 206 L289 262"/><path d="M318 206 L316 262"/><path d="M351 206 L343 262"/><path d="M230 233 H384"/></g>
<circle cx="262" cy="308" r="15" fill="#fff"/><circle cx="262" cy="308" r="6" fill="#286A46"/><g transform="rotate(24 366 312)"><circle cx="366" cy="310" r="15" fill="#fff"/><circle cx="366" cy="310" r="6" fill="#286A46"/></g>
<g transform="rotate(-5 304 100)"><path d="M250 64 L304 30 L358 64" stroke="#fff" stroke-width="3.5" fill="none"/><circle cx="304" cy="30" r="6" fill="#F2B53A"/><rect x="222" y="72" width="164" height="68" rx="16" fill="#9CC4AD"/><rect x="222" y="62" width="164" height="68" rx="16" fill="#fff"/><text x="304" y="105" text-anchor="middle" font-size="25" fill="#B23A32">SOLD OUT?</text></g>'''
# 2. podium with a trophy for the other guy
def block(x,y,w,h,f,s,t): return f'<polygon points="{x+w},{y} {x+w+20},{y-14} {x+w+20},{y+h-14} {x+w},{y+h}" fill="{s}"/><polygon points="{x},{y} {x+20},{y-14} {x+w+20},{y-14} {x+w},{y}" fill="{t}"/><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}"/>'
PODIUM='<ellipse cx="222" cy="326" rx="190" ry="11" fill="rgba(0,0,0,.2)"/>'+block(38,242,108,80,'#fff','#A9C9B7','#E4F0E8')+block(284,262,108,60,'#DDEBE2','#94B8A2','#EFF6F1')+block(152,192,126,130,'#fff','#A9C9B7','#E4F0E8')+'''
<text x="92" y="294" text-anchor="middle" font-size="38" fill="#286A46">2</text><text x="215" y="254" text-anchor="middle" font-size="54" fill="#286A46">1</text><rect x="160" y="272" width="110" height="34" rx="10" fill="#286A46"/><text x="215" y="295" text-anchor="middle" font-size="16.5" fill="#fff">BIG STORE</text><text x="338" y="304" text-anchor="middle" font-size="32" fill="#4D7B57">3</text>
<path d="M172 60 C 134 56, 142 110, 188 112" stroke="#C98A22" stroke-width="11" fill="none"/><path d="M264 60 C 302 56, 294 110, 248 112" stroke="#C98A22" stroke-width="11" fill="none"/>
<path d="M168 40 H268 C 268 100, 250 128, 226 134 V154 H210 V134 C 186 128, 168 100, 168 40Z" fill="#F2B53A"/><path d="M240 40 H268 C 268 100, 250 128, 226 134 C 238 112, 242 80, 240 40Z" fill="#D9982A"/>
<ellipse cx="218" cy="40" rx="50" ry="10" fill="#B9801F"/><ellipse cx="218" cy="42" rx="42" ry="6" fill="#7A5310"/>
<path d="M210 62 l5.6 11.6 12.7 1.7 -9.3 8.8 2.3 12.6 -11.3 -6.1 -11.3 6.1 2.3 -12.6 -9.3 -8.8 12.7 -1.7Z" fill="#fff"/>
<rect x="188" y="152" width="60" height="16" rx="5" fill="#C98A22"/><rect x="178" y="166" width="80" height="18" rx="5" fill="#8A5E14"/>

<g transform="rotate(5 340 204)"><path d="M318 176 C 318 146, 362 146, 362 176" stroke="#8A5E14" stroke-width="6" fill="none"/><polygon points="378,174 392,164 392,234 380,246" fill="#B9801F"/><polygon points="302,174 316,164 392,164 378,174" fill="#F6D27A"/><rect x="302" y="174" width="77" height="72" rx="4" fill="#F2B53A"/><text x="340" y="219" text-anchor="middle" font-size="25" fill="#fff">YOU?</text></g>
<g fill="#F6D27A"><circle cx="120" cy="58" r="6"/><rect x="306" y="42" width="12" height="12" rx="2" transform="rotate(24 312 48)"/><circle cx="330" cy="98" r="5"/></g><g fill="#fff" opacity=".85"><rect x="98" y="100" width="11" height="11" rx="2" transform="rotate(32 103 105)"/><circle cx="292" cy="16" r="5"/><circle cx="146" cy="16" r="5"/></g>'''
# 3. a scanner reading a parcel with a blank label
import random; random.seed(3)
x=0;b=''
for i in range(13):
    w=random.choice([3,4,6]); b+=f'<rect x="{x}" y="0" width="{w}" height="34" fill="{"#1B4332" if i<5 else "#DDE8E1"}"/>'; x+=w+random.choice([3,4])
PARCEL=f'''<ellipse cx="170" cy="326" rx="150" ry="12" fill="rgba(0,0,0,.2)"/>
<polygon points="30,168 170,206 170,322 30,280" fill="#fff"/><polygon points="170,206 292,160 292,272 170,322" fill="#A9C9B7"/><polygon points="30,168 154,126 292,160 170,206" fill="#E4F0E8"/>
<polygon points="86,149 104,143 242,179 224,186" fill="#F2B53A"/><polygon points="224,186 242,179 242,212 224,219" fill="#C98A22"/>
<g transform="matrix(1 .272 0 1 44 194)"><rect width="112" height="74" rx="8" fill="#F4FAF6" stroke="#BFD8CA" stroke-width="2"/><g transform="translate(10,10)">{b}</g><rect x="10" y="53" width="50" height="8" rx="4" fill="#DDE8E1"/><rect x="66" y="53" width="26" height="8" rx="4" fill="#DDE8E1"/></g>
<polygon points="312,96 100,206 168,268" fill="rgba(242,181,58,.34)"/><path d="M106 212 L164 262" stroke="#F2B53A" stroke-width="5" stroke-linecap="round"/>
<g transform="rotate(-22 350 100)"><rect x="352" y="112" width="42" height="104" rx="15" fill="#B9801F"/><rect x="342" y="106" width="42" height="104" rx="15" fill="#F2B53A"/><path d="M340 128 q -20 14 -2 36" stroke="#8A5E14" stroke-width="7" fill="none" stroke-linecap="round"/><rect x="312" y="66" width="106" height="58" rx="19" fill="#C98A22"/><rect x="304" y="58" width="106" height="58" rx="19" fill="#F6C65A"/><rect x="298" y="66" width="18" height="42" rx="7" fill="#1B4332"/><rect x="338" y="72" width="52" height="28" rx="9" fill="#fff"/><text x="364" y="92" text-anchor="middle" font-size="17" fill="#286A46">AI</text></g>
<g transform="rotate(-6 100 74)"><path d="M96 98 L112 128 L128 98Z" fill="#fff"/><rect x="36" y="50" width="136" height="58" rx="18" fill="#9CC4AD"/><path d="M98 100 L112 122 L128 100Z" fill="#fff"/><rect x="36" y="42" width="136" height="58" rx="18" fill="#fff"/><text x="104" y="80" text-anchor="middle" font-size="26" fill="#1B4332">Um... what?</text></g>'''.replace('font-size="26" fill="#1B4332">Um','font-size="20" fill="#1B4332">Um')
V=[dict(f='efounder-ai-shopping-1k-to-5k-thumbnail',card='linear-gradient(150deg,#2E7A57,#1B4332)',lines=["AI CAN’T SHOP",'TO SAVE'],hl='ITS LIFE',size=78,chips=['8 STORES TESTED','START IN 10 MIN','$1K TO $5K A MONTH'],desc='We sent AI to 8 stores to find the price, stock and shipping. It nailed just one.',art=ROBOT,n=notes('AI goes shopping...','empty cart','...is your store next?')),
dict(f='efounder-ai-shopping-5k-to-20k-thumbnail',card='linear-gradient(150deg,#3C9468,#286A46)',lines=['WHY’S AI','HYPING UP'],hl='THE OTHER GUY?',size=70,chips=['8 QUESTIONS, TWICE','START IN 15 MIN','$5K TO $20K A MONTH'],desc='We asked AI what to buy, and it kept sending us to the big stores.',art=PODIUM,n=notes('AI’s favorite...','still waiting','...when’s your turn?')),
dict(f='efounder-ai-shopping-20k-plus-thumbnail',card='linear-gradient(150deg,#5E9970,#3D7254)',lines=['IS AI DRAWING','A BLANK ON'],hl='YOUR STUFF?',size=74,chips=['50 SMALL THINGS','REAL STORES CHECKED','$20K+ A MONTH'],desc='We looked at what AI can read. Only 1 store in 7 had its barcode there.',art=PARCEL,n=notes('your product...','AI’s best try','...what’s missing?'))]
for v in V:
    open(v['f']+'.html','w').write(f'''<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;700;800&family=Kalam:wght@700&display=swap"><style>{CSS}
.t{{background:radial-gradient(900px 500px at 15% 10%,#fff 0%,#EAF3EE 70%);color:#1B4332}}h1{{font-size:{v['size']}px}}h1 .hl{{background:#D5EBDF;border-color:#BFDCCB}}.chips span{{background:#D5EBDF}}.card{{background:{v['card']}}}</style></head><body><div class="t"><div class="left"><div class="series">Insight Hub</div><h1>{'<br>'.join(E(l) for l in v['lines'])}<br><span class="hl">{E(v['hl'])}</span></h1><div class="chips">{''.join(f'<span>{E(c)}</span>' for c in v['chips'])}</div><p class="desc">{E(v['desc'])}</p></div><img class="logo" src="logo.png"><div class="card"><div class="pod"></div>{svg(v['art'])}{v['n']}</div></div></body></html>''')
json.dump([v['f'] for v in V],open('jobs.json','w'))
