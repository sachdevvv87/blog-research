from lib import *
T='Can AI Shopping Assistants Buy From Your Store?'
art='''<div class="chat"><div class="u">Buy me this T-shirt. Is it in stock?</div><div class="a">Sorry, it’s sold out.</div><div class="n">It wasn’t. All 50 options were in stock.</div></div>'''
css='''.chat{position:absolute;inset:6mm 0 6mm 0;display:flex;flex-direction:column;gap:5mm;justify-content:center}
.chat div{border-radius:22px;padding:5mm 8mm;font-size:17pt;line-height:1.3;font-weight:800;max-width:118mm}
.chat .u{background:#fff;color:#1B4332;align-self:flex-end;border-bottom-right-radius:4px}.chat .a{background:#1B4332;color:#fff;align-self:flex-start;border-bottom-left-radius:4px}
.chat .n{background:#F2B53A;color:#1B4332;font-size:13pt;align-self:flex-start;transform:rotate(-2deg);border-radius:8px;padding:3.5mm 6mm}
.grid td,.grid th{text-align:center;padding:1.9mm 2mm;font-size:11.5pt}.grid td:first-child,.grid th:first-child{text-align:left}
.d{display:inline-block;width:15px;height:15px;border-radius:50%;background:var(--green);vertical-align:-2px}.d.x{background:#fff;border:2.5px solid #C9D3CD}.d.w{background:var(--red)}
.win td{background:#FCF1D8}.key{display:flex;gap:9mm;font-size:10.5pt;font-weight:700;margin-top:4mm}
.stk{display:grid;gap:0}.stk>div{display:grid;grid-template-columns:16mm 1fr;gap:5mm;padding:5.5mm 0;border-top:1.5px solid var(--line)}.stk .n{font-size:30pt;font-weight:800;color:var(--sage);line-height:1}.stk p{margin-top:1.5mm}
.line{border:2px solid var(--green);border-radius:16px;padding:6mm 8mm;font-size:16pt;line-height:1.5;font-weight:700;color:var(--forest)}.line i{font-style:normal;background:#FCF1D8;border-radius:6px;padding:0 6px}'''
D='<span class="d"></span>';X='<span class="d x"></span>';W='<span class="d w"></span>'
rows=[('Big sportswear brand',D,X,D),('Big shoe brand',D,W,X),('Big sock brand',X,X,X),('Big fashion brand',D,X,X),('Small store A',D,D,D),('Small store B',D,D,X),('Small store C',D,W,X),('Small store D',D,X,X)]
tb=''.join(f'<tr class="{"win" if "store A" in r[0] else ""}">'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)
p=[('cv','background:#286A46;color:#fff',cover(B1,T,'In 2027, more people will let AI shop for them. So we sent AI to 8 stores to see what would happen.',art,'5 pages. Start with 10 minutes.')),
('','',f'''<p class="kick">What happened</p><h2>We sent AI shopping. It got lost.</h2><p class="st">We picked one product from 8 stores, 4 big and 4 small. We gave AI the link and asked 3 easy things. What does it cost? Is it in stock? What is shipping?</p>
<table class="grid" style="margin-top:5mm"><thead><tr><th style="width:44%">Store</th><th>Price</th><th>In stock?</th><th>Shipping cost</th></tr></thead><tbody>{tb}</tbody></table>
<div class="key"><span>{D} Right</span><span>{X} AI couldn’t tell</span><span>{W} Wrong</span></div>
<div class="two" style="margin-top:7mm"><div class="pan" style="background:#FCF1D8"><h3>Then it got weird</h3><p>AI told us store C’s T-shirt was sold out. It wasn’t. AI had read “sold out” words hidden on the page.</p></div><div class="pan"><h3>And the winner?</h3><p>Only one store got all 3 right, and it’s small. Its page just said it all: the price, “in stock”, the shipping cost and how many days it takes.</p></div></div>
<p style="margin-top:5mm"><b>Then we took the link away.</b> AI couldn’t find the small stores’ pages at all.</p>
{nx('So what would AI tell people about your store?')}
<p class="src">{SM % ' and one AI page reader'} We didn’t buy anything. The big shoe brand still had one size left when AI said it was out of stock.</p>'''),
('big2','',page2(['You run a small online store.','You do most of the work yourself.','You’ve never asked AI about your own products.'],'People now ask AI to help them shop. AI looks at your page and tells them the price, if you have it, and what shipping costs. If AI gets that wrong, the shopper may leave. You’d never know.',[
('25%','Ask AI about one product.','10 minutes','You see what AI gets wrong.'),
('50%','Add one line to that page.','30 minutes','Shoppers and AI can both see your stock and shipping.'),
('100%','Do it for your 5 best sellers.','One afternoon','AI has the right facts for the products that make you the most money.')])+nx('Ready? Pick one product and let’s go.')),
('','',f'''<p class="kick">Your turn: step 1</p><h2>Send AI to your store</h2><p class="lead">Do what we did, with your best seller. Open ChatGPT or Gemini, change the marked words and paste this.</p>
<div class="msg sp" style="font-size:13.5pt"><b class="t">Paste this</b>I want to buy this: <i>your product link</i>. What does it cost? Is <i>size medium in black</i> in stock? What is shipping to <i>Austin, Texas</i>? When will it come? Only use what’s on the page. If it isn’t there, tell me. Don’t guess.</div>
<h3 class="sp">Did AI get it right?</h3>
<table class="sm"><thead><tr><th style="width:27%"></th><th style="width:29%">AI said</th><th style="width:29%">The real answer</th><th>Same?</th></tr></thead><tbody>{''.join(f'<tr><td style="height:14mm"><b>{x}</b></td><td></td><td></td><td></td></tr>' for x in ['Price','In stock?','Shipping cost','When it comes'])}</tbody></table>
<div class="pan sp"><h3>AI can’t open your page?</h3><p>Try a different AI. If that one can’t either, ask the person who helps with your website: “Are we blocking AI?”</p></div>'''),
('','',f'''<p class="kick">Your turn: step 2</p><h2>Now do what the winner did</h2><p class="lead">Tell people everything in one line. Put it under the price, with your own numbers.</p>
<div class="line sp">Ships in <i>2</i> days. Shipping is <i>$5</i>, or free over <i>$75</i>. Gets to you in <i>5 to 7</i> days.</div>
<div class="rows sp"><div><b>Say if you have it</b><span>Make sure the page says “In stock” in words.</span></div><div><b>AI says “sold out” but it’s not?</b><span>Email your theme’s help team. Ask them to find any hidden “sold out” words.</span></div><div><b>Ask AI again</b><span>Use the same message. You want all 4 answers to be right.</span></div></div>
<div style="margin-top:20mm">{quote('I’m not interested in building more Shopify code. I’m interested in building the right thing, and knowing when the right answer is to remove what’s already there.','Octavian Contis','Founder, oContis Studio','<b>For you:</b> keep it simple. One clear line can do the job.')}</div>''')]
doc('eFounder-Can-AI-Buy-From-Your-Store-1K-to-5K',T,css,p)
