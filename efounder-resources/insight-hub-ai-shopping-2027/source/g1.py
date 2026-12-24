from lib import *
T='Can AI Shopping Assistants Buy From Your Store?'
art='''<div class="chat"><div class="u">Buy me this T-shirt. Is it in stock?</div><div class="a">Sorry, it’s sold out.</div><div class="n">It wasn’t. All 50 options were in stock.</div></div>'''
css='''.chat{position:absolute;inset:6mm 0 6mm 0;display:flex;flex-direction:column;gap:5mm;justify-content:center}
.chat div{border-radius:22px;padding:5mm 8mm;font-size:17pt;line-height:1.3;font-weight:800;max-width:118mm}
.chat .u{background:#fff;color:#1B4332;align-self:flex-end;border-bottom-right-radius:4px}.chat .a{background:#1B4332;color:#fff;align-self:flex-start;border-bottom-left-radius:4px}
.chat .n{background:#F2B53A;color:#1B4332;font-size:13pt;align-self:flex-start;transform:rotate(-2deg);border-radius:8px;padding:3.5mm 6mm}
.grid td,.grid th{text-align:center;padding:1.45mm 2mm;font-size:11.5pt}.grid td:first-child,.grid th:first-child{text-align:left}
.d{display:inline-block;width:15px;height:15px;border-radius:50%;background:var(--green);vertical-align:-2px}.d.x{background:#fff;border:2.5px solid #C9D3CD}.d.w{background:var(--red)}
.fx td{padding:2.1mm 4mm 2.1mm 0}.win td{background:#FCF1D8}.key{display:flex;gap:9mm;font-size:10.5pt;font-weight:700;margin-top:4mm}
.ans{background:var(--forest);color:#fff;border-radius:18px;padding:5mm 8mm;margin-top:5mm}.ans p{margin-top:1.5mm;font-size:13pt}
.stk{display:grid;gap:0}.stk>div{display:grid;grid-template-columns:16mm 1fr;gap:5mm;padding:5.5mm 0;border-top:1.5px solid var(--line)}.stk .n{font-size:30pt;font-weight:800;color:var(--sage);line-height:1}.stk p{margin-top:1.5mm}
.line{border:2px solid var(--green);border-radius:16px;padding:6mm 8mm;font-size:16pt;line-height:1.5;font-weight:700;color:var(--forest)}.line i{font-style:normal;background:#FCF1D8;border-radius:6px;padding:0 6px}'''
D='<span class="d"></span>';X='<span class="d x"></span>';W='<span class="d w"></span>'
rows=[('Big sportswear brand',D,X,D),('Big shoe brand',D,W,X),('Big sock brand',X,X,X),('Big fashion brand',D,X,X),('Small store A',D,D,D),('Small store B',D,D,X),('Small store C',D,W,X),('Small store D',D,X,X)]
tb=''.join(f'<tr class="{"win" if "store A" in r[0] else ""}">'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)
p=[('cv','background:#286A46;color:#fff',cover(B1,T,'AI can shop for people now. So we sent it to 8 stores to see what would happen.',art,'5 pages. Start with 10 minutes.')),
('','',f'''<p class="kick">What happened</p><h2>We sent AI shopping. It got lost.</h2><p class="st">We picked one product from 8 stores, 4 big and 4 small. We gave AI the link and asked 3 easy things. What does it cost? Is it in stock? What is shipping?</p>
<table class="grid" style="margin-top:5mm"><thead><tr><th style="width:44%">Store</th><th>Price</th><th>In stock?</th><th>Shipping cost</th></tr></thead><tbody>{tb}</tbody></table>
<div class="key"><span>{D} Right</span><span>{X} AI couldn’t tell</span><span>{W} Wrong</span></div>
<div class="two" style="margin-top:5mm"><div class="pan" style="background:#FCF1D8"><h3>Then it got weird</h3><p>AI told us store C’s T-shirt was sold out. It wasn’t. AI had read “sold out” words hidden on the page.</p></div><div class="pan"><h3>And the winner?</h3><p>Only one store got all 3 right, and it’s small. Its page showed the price, “in stock” and the shipping cost.</p></div></div>
<p style="margin-top:5mm"><b>Then we took the link away.</b> AI couldn’t find the small stores’ pages at all.</p>
<div class="ans"><h3>So, can AI buy from your store?</h3><p>Often, yes. If you’re on Shopify, it may already be turned on. But if AI gets your facts wrong, you can still lose the sale.</p></div>
<p class="src end">{SM % ' and one AI page reader'} We didn’t buy anything. The big shoe brand still had one size left when AI said it was out of stock.</p>'''),
('big2','',page2(['You run a small online store.','You do most of the work yourself.','You don’t know if AI can sell your products.'],'People now ask AI to help them shop. AI looks at your page and tells them the price, if you have it, and what shipping costs. If AI gets that wrong, the shopper may leave. You’d never know.',[
('25%','Check that AI can buy from you.','10 minutes','You know if AI apps can sell your products.'),
('50%','Test your best seller, and fix that page.','45 minutes','Shoppers and AI can both see your price, stock and shipping.'),
('100%','Do it for your 5 best sellers.','One afternoon','AI can find clear facts on the products you sell most.')])+nx('Ready? Let’s start with the 10-minute part.')),
('','',f'''<p class="kick">Your turn: step 1</p><h2>Check that AI can buy from you</h2><p class="lead">On Shopify? Look at these 3 things. It takes about 10 minutes.</p>
<div class="rows sm"><div><b>1. Are the AI apps on?</b><span>Go to <b>Sales channels</b>, then <b>Agentic</b>. You’ll see which AI apps can sell your products, like ChatGPT, Gemini and Copilot. You can preview your products there too.</span></div><div><b>2. Are your rules filled in?</b><span>Go to <b>Settings</b>, then <b>Policies</b>. Fill in your terms, privacy and return rules. AI apps need all three.</span></div><div><b>3. Is your product ready?</b><span>It needs a name, a photo and a price. It must be live on your store.</span></div></div>
<p class="sm" style="font-size:11pt;line-height:1.5;margin-top:4mm"><b>Good to know:</b> ChatGPT and Copilot need you to sell to shoppers in the US. Gemini needs a Google Merchant Center account. Not on Shopify? Go to step 2.</p>
<p class="kick" style="margin-top:10mm">Your turn: step 2</p><h2>Now send AI to your store</h2>
<div class="msg sm" style="font-size:13pt"><b class="t">Paste this into ChatGPT or Gemini</b>I want to buy this: <i>your product link</i>. What does it cost? Is <i>size medium in black</i> in stock? What is shipping to <i>Austin, Texas</i>? When will it come? Only use what’s on the page. If it isn’t there, tell me. Don’t guess.</div>
<p class="src end">AI can’t open your page? Try a different AI. If that one can’t either, ask the person who helps with your website: “Are we blocking AI?”</p>'''),
('','',f'''<p class="kick">Your turn: step 3</p><h2>Fix what AI got wrong</h2>
<table class="fx sm"><thead><tr><th style="width:24%"></th><th style="width:22%">What AI said</th><th>Wrong or missing? Do this</th></tr></thead><tbody>{''.join(f'<tr><td><b>{a}</b></td><td></td><td>{b}</td></tr>' for a,b in [('Price','Show one clear price near the product name.'),('In stock?','Write “In stock” in words, for each size. AI still says “sold out”? Ask your theme’s help team to find hidden “sold out” words.'),('Shipping cost','Add the line below.'),('When it comes','Add the line below.')])}</tbody></table>
<h3 style="margin-top:6mm">Put this line under your price</h3>
<div class="line" style="margin-top:3mm;padding:4.5mm 8mm">Ships in <i>2</i> days. Shipping is <i>$5</i> anywhere in <i>the US</i>, or free over <i>$75</i>. Gets to you in <i>5 to 7</i> days.</div>
{tried('Does this work? We tried it','We made a T-shirt page with the wrong stock and no shipping cost. Then we fixed it.','0 of 5','5 of 5','How often AI got the stock, shipping and days right. It was a made-up page, and one AI read it. It doesn’t prove more sales.','margin-top:6mm')}
<p class="sm" style="margin-top:5mm"><b>How will you know it worked?</b> Ask AI again next month. All 4 answers should be right. On Shopify, Agentic also shows how your products are doing.</p>
<div class="end">{quote('It almost never needs to look better. It needs to tell the truth sooner. What does shipping cost? When does it arrive? Can I return it? Is it in stock?','Nirmal Gyanwali, on product pages','Founder, WP Creative','<b>For you:</b> answer those 4 questions, and you help shoppers and AI.')}</div>''')]
doc('eFounder-Can-AI-Buy-From-Your-Store-1K-to-5K',T,css,p)
