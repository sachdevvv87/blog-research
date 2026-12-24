from lib import *
T='What Does AI Say About Your Reviews?'
css='''.bub{position:absolute;background:#fff;border-radius:26px;padding:6mm 8mm;text-align:center;color:#1B4332}.bub b{display:block;font-size:62pt;line-height:1;letter-spacing:-.03em;font-weight:800}.bub span{font-size:12.5pt;font-weight:700}
.cap{position:absolute;left:0;top:91mm;font-size:16pt;font-weight:800}
.big{display:grid;grid-template-columns:62mm 1fr;gap:8mm;align-items:center}.big .z{font-size:88pt;line-height:.9;font-weight:800;letter-spacing:-.05em;color:var(--green)}.big .z small{font-size:26pt;letter-spacing:-.02em;color:var(--sage)}.big p{font-size:15pt;line-height:1.45}
.vs{display:grid;grid-template-columns:1fr 1fr;border-radius:18px;overflow:hidden}.vs>div{padding:6mm 7mm}.vs .l{background:var(--mint)}.vs .r{background:#FCF1D8}.vs b.s{display:block;font-size:34pt;font-weight:800;line-height:1.1;letter-spacing:-.03em;color:var(--forest)}.vs small{font-size:10.5pt;font-weight:800;color:var(--mut)}'''
art='<div class="bub" style="left:0;top:12mm;transform:rotate(-4deg)"><b>1.5</b><span>one review site</span></div><div class="bub" style="left:57mm;top:40mm;transform:rotate(3deg)"><b>2.2</b><span>another one</span></div><div class="bub" style="right:0;top:8mm;transform:rotate(-2deg);background:#286A46;color:#fff"><b>4.6</b><span>a third one</span></div><p class="cap">One store. Three very different scores.</p>'

p=[('cv','background:#DCEAE1;color:#1B4332',cover(B2,T,'Shoppers ask AI if a store is any good. So we asked about 8 stores. The answers surprised us.',art,'5 pages. Start with 10 minutes.')),
('','',f'''<p class="kick">What happened</p><h2>AI missed 225 reviews</h2><p class="st">One small store has a great score on its website. So we asked AI, “How do customers rate this store?” AI gave us a different score, from a different place.</p>
<div class="vs" style="margin-top:5mm"><div class="l"><small>On the store’s website</small><b class="s">4.9</b>from 225 reviews</div><div class="r"><small>What AI told us</small><b class="s">4.5</b>from 11 reviews on Trustpilot</div></div>
<h3 class="sp">Was it just bad luck? We tried 7 more.</h3>
<div class="big sm"><div class="z">0<small> of 8</small></div><p>AI never used the reviews on the store’s own website. <b>Not once.</b></p></div>
<div class="rows sm"><div><b>For 6 stores</b><span>AI used other sites, like Trustpilot.</span></div><div><b>For 2 small stores</b><span>AI found nothing. So it talked about a different store.</span></div></div>
<p class="sm"><b>Then, some good news.</b> We asked about 2 products, not stores. For one of them, AI did use the reviews on the brand’s own page.</p>
{nx('So what does AI tell people about you?')}
<p class="src">{SM % ''}</p>'''),
('big2','',page2(['You have happy customers.','You have good reviews on your store.','You’ve never asked AI what it says about you.'],'Before people buy from a store they don’t know, they check it. More of them now ask AI. If AI can’t find your good reviews, it shows them something else. That can cost you the sale.',[
('25%','Ask AI about your store.','10 minutes','You know your score and where AI got it.'),
('50%','Take over that review page and ask 20 customers for a review.','1 hour','New, real reviews start to show up where AI looks.'),
('100%','Ask AI again every month.','10 minutes a month','You spot a bad or old score early, before it costs you more sales.')])+nx('Ready? Go and ask.')),
('','',f'''<p class="kick">Your turn: step 1</p><h2>Ask AI about your store</h2><p class="lead">Ask what we asked. Open ChatGPT or Gemini, and start a new chat for each question.</p>
<div class="msg sp" style="font-size:13.5pt"><b class="t">Question 1: your store</b>I want to order from <i>your store name and web address</i>. Do customers like it? What’s the score, how many reviews, and which website is it from?</div>
<div class="msg sm" style="background:#286A46;font-size:13.5pt"><b class="t">Question 2: your best seller</b>Do customers like the <i>product name</i> from <i>your store name</i>? What’s the score, how many reviews, and which website is it from?</div>
<h3 class="sp">Write it down</h3>
<table class="sm"><thead><tr><th style="width:27%"></th><th style="width:18%">Score</th><th style="width:22%">How many?</th><th>Which website?</th></tr></thead><tbody>{''.join(f'<tr><td style="height:14mm"><b>{x}</b></td><td></td><td></td><td></td></tr>' for x in ['My store','My best seller','My real score'])}</tbody></table>'''),
('','',f'''<p class="kick">Your turn: step 2</p><h2>Help AI find your good reviews</h2><p class="lead">What did AI say? Find your answer below.</p>
<div class="rows sp"><div><b>AI used a review site</b><span>Sign up there for free. Say the page is yours. Reply to the reviews.</span></div><div><b>AI found nothing</b><span>Make a free page on one review site. Use your exact store name.</span></div><div><b>AI used your own page</b><span>Great. Keep asking for reviews.</span></div></div>
<div class="msg sp"><b class="t">Send this to your last 20 customers</b>Hi <i>name</i>, thanks for buying the <i>product</i>. How was it? Good or bad, please tell other shoppers here: <i>link</i>. It takes a minute. If something went wrong, just reply and I’ll help. <i>Your name</i></div>
<p class="sm"><b>Play fair.</b> Ask everyone, not just happy customers. Don’t give gifts for good reviews.</p>
<div style="margin-top:17mm">{quote('My heart took delight in all my work, and this was the reward for all my labor.','Ann Engelbrecht','Owner and Lead Designer, Sprout Fine Floral Concepts','<b>For you:</b> good reviews are part of the reward. Put them where people and AI can see them.')}</div>''')]
doc('eFounder-What-AI-Says-About-Your-Reviews-5K-to-20K',T,css,p)
