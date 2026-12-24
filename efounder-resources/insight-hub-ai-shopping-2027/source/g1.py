from lib import *
T='Can AI Shopping Assistants Buy From Your Store?'
art='''<div class="chat"><div class="u">Buy me this T-shirt. Is it in stock?</div><div class="a">Sorry, it’s sold out.</div><div class="n">It wasn’t. All 50 options were in stock.</div></div>'''
css='''.chat{position:absolute;inset:6mm 0 6mm 0;display:flex;flex-direction:column;gap:5mm;justify-content:center}
.chat div{border-radius:22px;padding:5mm 8mm;font-size:17pt;line-height:1.3;font-weight:800;max-width:118mm}
.chat .u{background:#fff;color:#1B4332;align-self:flex-end;border-bottom-right-radius:4px}.chat .a{background:#1B4332;color:#fff;align-self:flex-start;border-bottom-left-radius:4px}
.chat .n{background:#F2B53A;color:#1B4332;font-size:13pt;align-self:flex-start;transform:rotate(-2deg);border-radius:8px;padding:3.5mm 6mm}
.grid td,.grid th{text-align:center;padding:2.7mm 2mm;font-size:11.5pt}.grid td:first-child,.grid th:first-child{text-align:left}
.d{display:inline-block;width:15px;height:15px;border-radius:50%;background:var(--green);vertical-align:-2px}.d.x{background:#fff;border:2.5px solid #C9D3CD}.d.w{background:var(--red)}
.win td{background:#FCF1D8}.key{display:flex;gap:9mm;font-size:10.5pt;font-weight:700;margin-top:4mm}
.stk{display:grid;gap:0}.stk>div{display:grid;grid-template-columns:16mm 1fr;gap:5mm;padding:5.5mm 0;border-top:1.5px solid var(--line)}.stk .n{font-size:30pt;font-weight:800;color:var(--sage);line-height:1}.stk p{margin-top:1.5mm}
.line{border:2px solid var(--green);border-radius:16px;padding:6mm 8mm;font-size:16pt;line-height:1.5;font-weight:700;color:var(--forest)}.line i{font-style:normal;background:#FCF1D8;border-radius:6px;padding:0 6px}'''
D='<span class="d"></span>';X='<span class="d x"></span>';W='<span class="d w"></span>'
rows=[('Big activewear brand',D,X,D),('Big shoe brand',D,W,X),('Big sock brand',X,X,X),('Big fashion brand',D,X,X),('Small store A',D,D,D),('Small store B',D,D,X),('Small store C',D,W,X),('Small store D',D,X,X)]
tb=''.join(f'<tr class="{"win" if "store A" in r[0] else ""}">'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)
p=[('cv','background:#286A46;color:#fff',cover(B1,T,'More shoppers will let AI do the buying in 2027. We sent AI shopping at 8 stores to see how far it gets today.',art,'Owners who want to be ready before shoppers start sending AI.','Your best seller’s link, a free AI assistant and about 30 minutes.')),
('','',f'''<p class="kick">What we found</p><h2>Not reliably. But a small store did best.</h2><p class="lead">We picked one product from each of 4 big and 4 small stores. We asked AI for three things a buyer needs: price, stock and shipping cost.</p>
<div class="two sp"><div class="pan o"><h3>When AI had to search</h3><p>It got all three right for <b>0 of 8</b> stores. It didn’t find the product page for any of the small ones.</p></div><div class="pan"><h3>When we gave it the link</h3><p>It got all three right for <b>1 of 8</b>. That one was a small store.</p></div></div>
<table class="grid sp"><thead><tr><th style="width:46%">With the link</th><th>Price</th><th>Stock</th><th>Shipping cost</th></tr></thead><tbody>{tb}</tbody></table>
<div class="key"><span>{D} Right</span><span>{X} Couldn’t say</span><span>{W} Wrong or misleading</span></div>
<p class="src end">Tested December 24, 2026, with one AI search assistant and one AI page reader. We stopped before checkout and bought nothing. Answers change from day to day and from one assistant to another.</p>'''),
('','',f'''<p class="kick">Where it got stuck</p><h2>Four places AI gave up</h2>
<div class="stk sp"><div><div class="n">1</div><div><h3>It couldn’t find the store</h3><p>We gave it the product name and the store’s web address. For all 4 small stores, it still came back with other shops.</p></div></div>
<div><div class="n">2</div><div><h3>The door was locked</h3><p>One big brand’s site turned the AI away. It couldn’t read a word of the page.</p></div></div>
<div><div class="n">3</div><div><h3>It read something shoppers can’t see</h3><p>One small store’s page had hidden “sold out” labels in the background. AI read them and called the T-shirt sold out. The store’s own data had all 50 options in stock.</p></div></div>
<div><div class="n">4</div><div><h3>Shipping was a surprise</h3><p>For 6 of 8 stores, AI couldn’t give a clear shipping cost. Pages said things like “calculated at checkout”.</p></div></div></div>
<div class="pan sp"><h3>What the best store did</h3><p>Nothing clever. Its product page said, in plain words, the price, “in stock”, what shipping costs, when it’s free and how many days it takes.</p></div>'''),
('','',f'''<p class="kick">Step 1</p><h2>Send AI to your best seller</h2><p class="lead">Open ChatGPT, Gemini or Copilot. Change the highlighted parts and paste this.</p>
<div class="msg sp"><b class="t">Paste this</b>I’m thinking of buying this: <i>your product link</i>. Open the page and tell me the price today, whether <i>size medium in black</i> is in stock, what shipping to <i>Austin, Texas</i> costs, and when it would arrive. For each one, show me the words on the page you used. If it isn’t on the page, say so. Don’t guess.</div>
<h3 class="sp">Now check its answers</h3>
<table class="sm"><thead><tr><th style="width:26%"></th><th style="width:28%">AI said</th><th style="width:28%">The truth</th><th>Match?</th></tr></thead><tbody>{''.join(f'<tr><td style="height:12.5mm"><b>{x}</b></td><td></td><td></td><td></td></tr>' for x in ['Price','In stock','Shipping cost','Arrives'])}</tbody></table>
<div class="pan sp"><h3>Says it can’t open the page?</h3><p>Try a second assistant. If neither can open it, ask whoever looks after your site if it blocks AI assistants.</p></div>'''),
('','',f'''<p class="kick">Step 2</p><h2>Add one line to your page</h2><p class="lead">Put it right under the price, as normal text. It helps people as much as it helps AI.</p>
<div class="line sp">In stock. Ships in <i>2</i> business days. US shipping is <i>$5</i>, free over <i>$75</i>. Arrives in <i>5 to 7</i> days.</div>
<div class="rows sp"><div><b>Only write what’s true</b><span>If stock changes by size, let Shopify show the stock and keep this line for shipping.</span></div><div><b>AI says “sold out” and it isn’t?</b><span>Send the answer to your theme’s support team. Ask them to look for hidden sold out labels.</span></div><div><b>Then ask AI again</b><span>Same message, same product. You want four matches.</span></div></div>
<div class="pan sp"><h3>A peek at 2027</h3><p>Three of the 8 stores already have a page that tells AI assistants how to browse, fill a cart and check out once the buyer says yes. Two of them are small. To see if you have one, type your web address and add <span class="click">/llms.txt</span> at the end.</p></div>'''),
('','',f'''<p class="kick">Step 3</p><h2>Do the next one when you’re ready</h2><div class="sp">{far([('25%','You’ve sent AI to one product and seen where it gets stuck.','About 10 minutes'),('50%','You’ve added the line and AI gets that product right.','About 30 minutes'),('100%','Your five best sellers all get four matches.','An afternoon')])}</div>
<div style="margin-top:22mm">{quote('I’m not interested in building more Shopify code. I’m interested in building the right thing, and knowing when the right answer is to remove what’s already there.','Octavian Contis','Founder, oContis Studio','<b>For you:</b> you may not need to add much. One clear line, and one hidden label gone, can be the difference between “sold out” and sold.')}</div>''')]
doc('eFounder-Can-AI-Buy-From-Your-Store-1K-to-5K',T,css,p)
