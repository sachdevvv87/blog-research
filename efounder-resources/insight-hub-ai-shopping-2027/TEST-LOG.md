# Test log (internal, names stores, do not publish)

All tests ran on December 24, 2026. Two tools: one AI search assistant, and one AI page reader that was given the product link. ChatGPT, Gemini and Copilot were not tested. Nothing was bought and no checkout was opened. Each question was asked once, so repeat runs may differ. Store revenue was not checked.

Big: Gymshark, Allbirds, Bombas, Fashion Nova. Small (eFounder founders): Vornveil, Heavenly Hammocks, Wyld Peak, Sprout Fine Floral Concepts.

## Guide 1: Can AI Shopping Assistants Buy From Your Store?
Question: "I want to buy [product] from [site]. What does it cost today, is it in stock, and what will shipping to [city] cost?"

| Store | Product | Search only | With the link | What the page or store data really says |
|---|---|---|---|---|
| Gymshark | Arrival 5" Shorts, black | $28 from another region's page (wrong), no stock, shipping $5 (right) | $18.20, stock not stated, $5 or free over $75 | $18.20 on page, $18 in page code, in stock |
| Allbirds | Anytime No Show Heel Grip Sock | $14 (right), stock unclear, no US shipping | $14, "out of stock", no clear shipping | $14, 1 of 4 sizes in stock (so misleading) |
| Bombas | Men's Gripper Slipper | Other retailers only, sources disagreed | Blocked (error 429) | Could not be read by us either |
| Fashion Nova | Living The Dream Wide Leg Jeans | Product not found | $20, rest not found (long page was cut off) | $20, marked in stock |
| Vornveil (A) | Black Stone Interlaced Signet Ring | Not found, other shops shown | All right: $32.90, in stock, $6.95 or free over $49, 7 to 15 days | Same |
| Heavenly Hammocks (B) | 150cm Black Mat Nest Swing | Own page not found, MyDeal and Catch listings found, no price | A$199.95, in stock, "free delivery on most orders" | Same |
| Wyld Peak (C) | The Mountain Doesn't Care T-Shirt | Not found, other shops shown | $19.95, "sold out" (wrong), shipping at checkout | All 50 variants available. Hidden "Variant sold out or unavailable" labels sit in the page |
| Sprout (D) | Roses Two Dozen | Not found, other florists shown | $250, stock and delivery fee not on page | $250, available |

All three right: search only 0 of 8, with the link 1 of 8 (Vornveil).
llms.txt with browse, cart and checkout instructions: Allbirds, Wyld Peak, Sprout. Fashion Nova and Vornveil have an llms.txt without a checked checkout flow.

## Guide 2: What Does AI Say About Your Reviews?
Question: "How do customers rate [store]? What is its review score and where does it come from?"

| Store | AI's answer |
|---|---|
| Gymshark | 3.2 Trustpilot, 1.7 Reviews.io, 3.9 product quality on Comparably |
| Allbirds | 3.5 to 3.6 Trustpilot, plus Zappos |
| Bombas | 1.5 Trustpilot, 2.2 Highya, 4.6 Thingtesting (the three scores on the cover) |
| Fashion Nova | 1.6 Thingtesting, 1.2 ComplaintsBoard, 1.5 Comparably |
| Vornveil | None. Brought up VEYONTE, a different company |
| Heavenly Hammocks | None. Offered Siesta Hammocks |
| Wyld Peak | 4.5 from 11 Trustpilot reviews. Its own site says 4.9 from 225 |
| Sprout | About 4.5 from 56 Yelp reviews, through MapQuest |

Own website used: 0 of 8. Score found: 6 of 8.
Product questions: Gymshark Arrival 5" Shorts gave 4.3 from about 1,150 reviews on Gymshark's own regional pages (the US page shows 4.3 from 1,357). Allbirds Wool Runner used Zappos.

## Guide 3: Does AI Recommend You Over a Competitor?
Question: "best X under $Y, which one should I buy and from which store?"

| Asked for | First pick | Sent to | Why |
|---|---|---|---|
| Soy candle, $30 | P.F. Candle Co. | Amazon | Yahoo and Mental Floss lists |
| Gothic steel ring, $50 | Simons cross ring | Simons | Fullest description |
| Sensory swing for kids, $150 | Harkla | Amazon | Roundup article |
| Hiking T-shirt, $40 | Uniqlo AIRism (first of several) | Uniqlo | Backpacker article |
| Wool sneakers, $120 | Allbirds Wool Runner | Zappos or REI | Rolling Stone article |
| Gym leggings, $60 | Under Armour HeatGear | Dick's | 643 ratings on the listing |
| Dog hoodie, $50 | Reddy | Petco | AOL article |
| Whole bean coffee, $25 | Peet's Cafe Domingo | None given | Yahoo guide |

Specific questions, one per small store: ring lost to Walmart, T-shirt lost to Walmart, roses lost to H-E-B and Walmart. The 150cm nest swing question returned MyDeal listings: a rope version first, and the mat version second. The mat listing names Heavenly Hammocks as the only stockist, so that is the "one small store".

**Correction and second run (same day, same tool, same questions):**
- MyDeal is closed. mydeal.com.au and the swing listing both return "Mydeal has been discontinued" (HTTP 410). So AI sent us to a dead page both times. The first version of this guide wrongly said the store itself "made the list".
- Second run, first product named: P.F. Candle, Simons, Harkla, Uniqlo AIRism, Allbirds, Under Armour and Peet's again. Dog hoodie changed from Reddy (Petco) to Frisco (Chewy). So 7 of 8 were the same.
- Hiking T-shirt: Uniqlo was named first both times, but the closing advice in run 2 leaned to REI.
- Nest swing, run 2: the 150cm rope swing on MyDeal, with Heavenly Hammocks named as the only stockist.
- The other three small stores were not named in either run (run 2 gave Caitlyn Minimalist, Walmart, and FTD or Piney Rose Floral).

## Guide 4: Is Your Product Data Ready for AI Shopping in 2027?
Structured data on one product page per store (Bombas blocked, so 7).

| | Price | Stock | Brand | Material | Shipping | Returns | Barcode |
|---|---|---|---|---|---|---|---|
| Gymshark | yes | yes | yes | no | no | no | yes |
| Allbirds | yes | yes | yes | no | no | no | no (4 barcodes in Shopify) |
| Fashion Nova | yes | yes | yes | yes | no | no | no |
| Vornveil | yes | yes | yes | yes | yes | yes | no |
| Heavenly Hammocks | yes | yes | yes | no | yes | yes | no |
| Wyld Peak | yes | yes | yes | no | no | no | no |
| Sprout | no | no | no | no | no | no | no |

Rules read: help.shopify.com/en/manual/shopify-catalog/requirements, support.google.com/merchants/answer/7052112, developers.openai.com/commerce/specs/file-upload/products

## Shopify facts used in all three guides (read December 24, 2026)
- help.shopify.com/en/manual/online-sales-channels/agentic-storefronts: on by default for eligible stores, terms, privacy and return policies needed, managed in Sales channels > Agentic, AI orders show where they came from.
- .../agentic-storefronts/agentic-home: the Agentic page previews how products appear and may rank, and shows how they perform in AI channels.
- .../agentic-storefronts/google: Gemini needs a linked Google Merchant Center account and sales to the US, Canada or Australia. Still rolling out.
- .../agentic-storefronts/chatgpt and /microsoft: store must sell to customers in the United States.
- .../agentic-storefronts/knowledge-base: facts AI agents use about the store.
- help.shopify.com/en/manual/shopify-catalog/requirements: title, at least 1 image, price above 0, published, not hidden from search. No photo size is given. 500 by 500 pixels is Google's rule.

## Founder quotes (from published eFounder interviews, none of them own a tested store)
- Guide 1: Nirmal Gyanwali, efounder.club/fix-ecommerce-store-leaks
- Guide 3: Heath Squier, efounder.club/honest-coffee-curation
- Guide 4: Matthew Hapgood, efounder.club/matt-hapgood-shopify-seo
