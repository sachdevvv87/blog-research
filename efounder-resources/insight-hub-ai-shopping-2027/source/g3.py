from lib import *
T='Does AI Recommend You Over a Competitor?'
css='''.bar1{position:absolute;left:0;right:0;top:0;background:#fff;color:#1B4332;border-radius:99px;padding:4.5mm 9mm;font-size:16pt;font-weight:800}
.pod{position:absolute;left:14mm;right:14mm;bottom:0;display:grid;grid-template-columns:1fr 1fr 1fr;gap:3mm;align-items:end;text-align:center;font-weight:800}.pod div{border-radius:14px 14px 0 0;padding-top:4mm;font-size:13pt;line-height:1.3}.pod b{display:block;font-size:40pt;line-height:1.1}
.led td{font-size:11.5pt;padding:2.2mm 3mm 2.2mm 0}.led td:first-child{font-weight:800}
.six{display:grid;grid-template-columns:repeat(8,1fr);gap:3mm}.six i{height:11mm;border-radius:10px;background:var(--green)}.six i.o{background:#F2B53A}
.cmp{display:grid;grid-template-columns:1fr 1fr;gap:6mm}.cmp>div{border-radius:18px;padding:6mm 7mm}.cmp small{font-weight:800;font-size:10.5pt;display:block;margin-bottom:2mm}.cmp p.q1{font-size:14.5pt;font-weight:800;line-height:1.35;margin-bottom:4mm}'''
art='<div class="bar1">best candle under $30</div><div class="pod"><div style="background:#BCD3C4;color:#1B4332;height:46mm">Runner-up<b>2</b></div><div style="background:#F2B53A;color:#1B4332;height:68mm">AI’s pick<b>1</b></div><div style="border:2.5px dashed #fff;border-bottom:0;height:28mm;font-size:18pt">You?</div></div>'
led=[('soy candle under $30','P.F. Candle Co.','Amazon'),('gothic steel ring under $50','Simons cross ring','Simons'),('kids’ sensory swing under $150','Harkla','Amazon'),('hiking T-shirt under $40','Uniqlo AIRism','Uniqlo'),('wool sneakers under $120','Allbirds','Zappos or REI'),('gym leggings under $60','Under Armour','Dick’s Sporting Goods'),('dog hoodie under $50','Reddy','Petco'),('whole bean coffee under $25','Peet’s','It didn’t say')]
p=[('cv','background:#4D7B57;color:#fff',cover(B2,T,'People ask AI what to buy. So we asked it 8 times, to see who gets picked.',art,'5 pages. Start with 15 minutes.')),
('','',f'''<p class="kick">What happened</p><h2>AI kept sending us to big stores</h2><p class="st">We asked AI what to buy, 8 times.</p>
<table class="led" style="margin-top:4mm"><thead><tr><th style="width:43%">The best...</th><th style="width:27%">AI picked</th><th>Buy it from</th></tr></thead><tbody>{''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>' for a,b,c in led)}</tbody></table>
<h3 style="margin-top:7mm">Why them?</h3>
<div class="six" style="margin-top:3mm"><i></i><i></i><i></i><i></i><i></i><i></i><i class="o"></i><i class="o"></i></div>
<div class="two" style="margin-top:3mm"><p><b style="color:var(--green)">6 of 8: someone wrote about them.</b> AI read it on a website.</p><p><b style="color:var(--amberd)">2 of 8: the store page said more.</b> It had more facts or lots of ratings.</p></div>
<div class="pan" style="margin-top:7mm"><h3>Then a small store got in</h3><p>We asked for a swing that’s 150cm wide and holds 140kg. A small store’s swing made the list. It had those numbers written down. (We tried this for 4 small stores. It worked for 1.)</p></div>
{nx('So who does AI pick when people want what you sell?')}
<p class="src">{SM % ''} When AI named a few products, we show the first one.</p>'''),
('big2','',page2(['You sell something good.','Other stores sell something like it.','You don’t know who AI picks.'],'When people ask AI what to buy, it gives them a few names. If you’re not one of them, they may never hear about you. But you can find out who AI picks, and why.',[
('25%','Ask AI for the best product like yours.','15 minutes','You know who AI picks, and where it got the idea.'),
('50%','Add the missing facts to one product page.','45 minutes','AI has more to go on when someone asks for just what you sell.'),
('100%','Write to 3 people who make “best of” lists.','2 hours','You get a chance to be on the lists AI reads.')])+nx('Ready? Let’s see who you’re up against.')),
('','',f'''<p class="kick">Your turn: step 1</p><h2>See who AI picks</h2><p class="lead">Don’t say your store’s name. Ask like a new shopper would.</p>
<div class="msg sp" style="font-size:13.5pt"><b class="t">Paste this into ChatGPT or Gemini</b>What’s the best <i>soy candle with no smell for a small bathroom</i> under <i>$30</i>? Which one should I buy, and from which store? Why did you pick it? Which websites did you read?</div>
<table class="sp"><thead><tr><th style="width:42%">Ask 3 times</th><th style="width:28%">Who won?</th><th>Which website?</th></tr></thead><tbody>{''.join(f'<tr><td style="height:14mm"><b>{x}</b></td><td></td><td></td></tr>' for x in ['Simple: best candle','Add where it’s used','Add every detail'])}</tbody></table>
<div class="pan sp"><h3>Remember the swing?</h3><p>AI picked a big name when we asked a simple question. The small store only got in when we asked for exact things. So ask 3 times, and add more each time. See if your name comes up.</p></div>'''),
('','',f'''<p class="kick">Your turn: step 2</p><h2>Now get your name in there</h2><p class="lead">Where did AI get its answer?</p>
<div class="two sp"><div class="pan"><h3>From a “best of” list?</h3><p>Write to the person who made the list. Ask if they’ll try yours.</p></div><div class="pan"><h3>From a store page?</h3><p>Look at that page, then yours. Add what’s missing: size, what it’s made of, who it’s for.</p></div></div>
<div class="msg sp"><b class="t">Send this to the list writer</b>Hi <i>name</i>, I liked your list of <i>best candles</i>. I make one too. It has <i>no smell</i>, burns for <i>50 hours</i> and costs <i>$24</i>. Can I send you one to try? It’s fine if it’s not for you. <i>Your name</i></div>
<p class="sm">Ask AI the same questions again next month. See if the answer has changed.</p>
<div style="margin-top:20mm">{quote('One distinctive piece can change the whole outfit. It should still feel like you.','Jianshuang Lai','Owner and eCommerce Operator, Vornveil','<b>For you:</b> don’t try to be the best at everything. Be the best at one clear thing.')}</div>''')]
doc('eFounder-Does-AI-Recommend-You-5K-to-20K',T,css,p)
