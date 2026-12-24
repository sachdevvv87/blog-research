from lib import *
import random
T='Is Your Product Data Ready for AI Shopping in 2027?'
random.seed(7)
x=0;bars=''
for i in range(50):
    w=random.choice([3,4,5,7,9]); c='#F2B53A' if i%10==9 else '#fff'
    bars+=f'<rect x="{x}" y="0" width="{w}" height="150" fill="{c}"/>'; x+=w+random.choice([3,4,5])
art=f'<svg viewBox="0 0 {x} 178" width="100%" height="100%" preserveAspectRatio="xMidYMid meet">{bars}<text x="0" y="172" font-family="Mulish" font-weight="800" font-size="16" fill="#fff">50 bars. 50 things to get right.</text></svg>'
css='''.sm4 .who2{margin-top:5mm!important}.sm4 .hap{margin-top:5mm!important}.sm4 .hap .far{gap:3mm!important}.qs .q p:first-child{font-size:14.5pt}.qs .q .n,.qs .q .f{margin-top:2mm}.hb{display:grid;gap:2.4mm}.hb>div{display:grid;grid-template-columns:62mm 1fr 20mm;gap:4mm;align-items:center;font-weight:800;font-size:12.5pt}.hb .t{height:15px;border-radius:15px;background:var(--mint);overflow:hidden}.hb .t i{display:block;height:100%;background:var(--green);border-radius:15px}.hb .lo i{background:#F2B53A}
.ten{display:grid;gap:0;margin-top:2.5mm}.ten p{display:grid;grid-template-columns:9mm 6mm 1fr;gap:2.5mm;align-items:start;padding:1.85mm 0;border-top:1px solid var(--line);font-size:11.3pt;line-height:1.35}.ten p>b:first-child{color:var(--sage);font-weight:800}.ten i{width:13px;height:13px;border:1.8px solid var(--green);border-radius:3.5px;margin-top:2px}.ten .m i{background:#F2B53A;border-color:#B9801F}
.ten em{font-style:normal;font-size:9pt;font-weight:800;color:#7A5310;background:#FCF1D8;border-radius:5px;padding:0 5px;margin-left:4px}
.gh{display:flex;justify-content:space-between;align-items:baseline}.gh h3{font-size:19pt;color:var(--forest)}.gh span{font-size:10.5pt;color:var(--mut);font-weight:700}
.note{display:flex;gap:3mm;align-items:center;font-size:10.5pt;color:var(--mut);font-weight:700}.note i{width:13px;height:13px;background:#F2B53A;border:1.8px solid #B9801F;border-radius:3.5px;flex:none}'''
def hb(a,n): return f'<div><span>{a}</span><div class="t {"lo" if n<4 else ""}"><i style="width:{n/7*100:.0f}%"></i></div><span>{n} of 7</span></div>'
G={'Titles':['*Every product has a title.','*The title says what it is: “Wool sneaker”, not “The Drifter”.','It says who it’s for: men, kids, small dogs.','It has a word people search for, like “cotton” or “waterproof”.','Colors are full words: “Black”, not “BLK”.','No two products have the same title.','No “SALE” or “FREE SHIPPING” in the title.','No ALL CAPS and no emoji.','It’s shorter than 150 letters.','It’s the same everywhere you sell.'],
'Details':['The facts are typed out, not stuck inside a picture.','*The first two lines say what it is and who it’s for.','It says what it’s made of.','It gives the size in numbers, like 12 inches.','It gives the weight, or how much it can hold.','It says what it works with.','It says what’s in the box.','It says how to clean it.','You picked a product category in Shopify.','*It has a clear photo. Aim for 500 by 500 pixels or bigger.'],
'Barcodes':['Things you buy and resell have the maker’s barcode.','Each size and color has its own barcode.','*Have a barcode? It’s in the box called “Barcode” in Shopify.','It has 8, 12, 13 or 14 numbers.','No zeros are missing at the front.','No barcode? Leave it empty. Don’t make one up.','A pack of 3 doesn’t use the barcode for 1.','Each size and color has its own SKU (your own code for it).','You don’t use an old SKU for a new product.','“Vendor” in Shopify shows the real brand name.'],
'Price and stock':['*The price is more than $0.','The price is the same on the page and at checkout.','Sale prices stop when the sale stops.','The crossed-out price is one you really charged.','You count stock for each size and color.','Each size says “in stock” or “sold out”.','Shopify stops selling when you run out.','Made to order? Say when it ships.','Nothing says “sold out” when you have it.','*The page shows the shipping cost, where it’s for and how many days it takes.'],
'Hidden page code':['It’s there on every product page.','It has the same price as the page.','It has the stock for each size and color.','It has the brand and the barcode.','It has the shipping cost and the return rules.','Google’s free Rich Results Test shows no errors.'],
'Shopify settings':['*The product is live, and not hidden from Google.','*Your terms, privacy and return rules are filled in, under Settings, Policies.','*Your AI apps and Knowledge base are right, under Sales channels, Agentic.','You have a Google Merchant Center account, and it’s linked. Gemini needs it.']}
MUST={1,20,31,47,48}
def ten(name,start,sub):
    o=''
    for i,t in enumerate(G[name]):
        m=t.startswith('*'); o+=f'<p class="{"m" if m else ""}"><b>{start+i}</b><i></i><span>{t.lstrip("*")}{" <em>Must</em>" if start+i in MUST else ""}</span></p>'
    return f'<div class="gh"><h3>{name}</h3><span>{sub}</span></div><div class="ten">{o}</div>'
must='<p class="note end"><i></i>Yellow = do these 10 first. “Must” = AI apps on Shopify need it.</p>'
assert sum(len(v) for v in G.values())==50 and sum(t.startswith('*') for v in G.values() for t in v)==10
bars='<div class="hb" style="margin-top:4mm">'+hb('Had the price',6)+hb('Had the shipping cost',2)+hb('Had the barcode',1)+'</div>'
p=[('cv','background:#1B4332;color:#fff',cover(B3,T,'AI can’t sell what it can’t read. So we looked at 8 stores to see what AI sees.',art,'5 pages. Start with your best seller.')),
('sm4','',f'''<p class="kick">What happened</p><h2>We looked at 8 stores the way AI does</h2><p class="st">AI can read hidden code on your product pages. So we read it too. One store shut us out. The other 7, big and small, mostly left things out.</p>{bars}'''+tried('Then we fixed a page','We made a shoe page and left out 5 facts, like what it’s made of. Then we typed them in.','0 of 5','5 of 5','How many of the 5 facts AI could tell us. It was a made-up page, and one AI read it 5 times.','margin-top:5mm')+page2(['You sell a lot of products, and someone helps you run the store.','You think some product pages are missing facts.'],'AI reads the facts, then tells shoppers what to buy. No fact? AI may skip you.',[
('25%','Do the 10 yellow ones for your best seller.','About 1 hour','Your top product has the basics AI needs.'),
('50%','Do all 50 for your top 10 products.','1 week','AI gets clear facts on what sells most.'),
('100%','Check every product, old and new.','About 1 month','Your whole store is easier for AI to read.')])+nx('Here are the 50. Start with the 10 yellow ones.')),
('','',f'''<p class="kick">1 to 20</p><h2 style="font-size:23pt">First, say what it is</h2><div class="sm">{ten('Titles',1,'The product name')}</div><div class="sp">{ten('Details',11,'What’s on the page')}</div>{must}'''),
('','',f'''<p class="kick">21 to 40</p><h2 style="font-size:23pt">Next, say which one, and if you have it</h2><div class="sm">{ten('Barcodes',21,'So AI knows it’s the right product')}</div><div class="sp">{ten('Price and stock',31,'So AI tells people the truth')}</div>{must}'''),
('','',f'''<p class="kick">41 to 50</p><h2 style="font-size:23pt">Last, open the door to AI</h2><div class="sm">{ten('Hidden page code',41,'For your web person')}</div><div style="margin-top:6mm">{ten('Shopify settings',47,'For you')}</div>
<div class="msg sm" style="font-size:11.5pt;line-height:1.45;padding:4.5mm 7mm"><b class="t">Send this to your web person</b>I’ve attached a guide. Please check numbers 41 to 46 on <i>your product link</i>. That’s our structured data. Tell me what’s missing and how long it will take to add.</div>
<p class="sm"><b>How will you know it worked?</b> Go to Sales channels, then Agentic, once a month. It shows how your products are doing in AI apps.</p>
<div class="qs sm">{quote('Now I write the first line of every key page to be liftable – a direct, self-contained answer ChatGPT or Google’s AI can quote without needing the rest of the page.','Matthew Hapgood','Founder, matthapgood.co','<b>For you:</b> that’s number 12. Start there.')}</div>
<p class="src end">From Shopify, Google and OpenAI rules, and our look at 8 stores on December 24, 2026. AI apps can also get your facts straight from Shopify, not just page code. Doing all 50 helps, but AI may still pick someone else.</p>''')]
doc('eFounder-Product-Data-for-AI-Shopping-20K-and-Beyond',T,css,p)
