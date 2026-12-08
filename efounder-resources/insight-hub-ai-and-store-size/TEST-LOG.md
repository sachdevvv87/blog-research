# AI visibility test log (internal, not for publishing)

Date: December 2026. Tool: one AI search assistant. Same message for every store:
"Tell me about [store] at [website]. What does it sell and who is it for? What is its return policy? How long does shipping take?"

## 4 small stores (kept anonymous in the guides)
| Store | Found pages about it | Answered returns from its own pages | What happened |
|---|---|---|---|
| vornveil.com | No | No | "Couldn't find any information." Showed similarly named sites. |
| heavenlyhammocks.com.au | No | No | "Couldn't find anything." Showed other hammock retailers and correctly excluded them. |
| wyldpeak.com | Yes (one review page) | No | Only a Trustpilot page. No returns or shipping answer. |
| allaboutsprout.com | Yes (third-party listings) | No | MapQuest, Visit The Woodlands, The Knot listings. No policy answer. |

## 4 big stores
| Store | Found pages about it | Answered returns from its own pages | What happened |
|---|---|---|---|
| gymshark.com | Yes | Yes (30 days) | Policy varies by country and sale. An extended returns window was "no longer current". Used a Parcel2Go page. No clear audience. |
| allbirds.com | Yes | Yes (30 days) | AU site conflicts with the 30-day rule. Some results from non-Allbirds domains and Trustpilot. Could not find a clear description of what it sells. |
| bombas.com | Yes | No | Could not reach its own site. Answers from retailer pages and reviews. |
| fashionnova.com | Yes | Yes (30 days) | Many country-specific policy pages. Could not find what it sells. |

## Counts used in the guides
- Found pages about the store: big 4 of 4, small 2 of 4.
- Returns answered from the store's own pages: big 3 of 4, small 0 of 4.
- Big stores where AI could not find a clear line on what they sell or who they are for: 3 of 4 (Gymshark, Allbirds, Fashion Nova).
- Big stores with answers from other websites' pages: 3 of 4 (Gymshark, Allbirds, Bombas).
- Big stores with old or country-specific pages in the answer: 3 of 4 (Gymshark, Allbirds, Fashion Nova).
- Small stores where AI listed businesses with similar names: 4 of 4.

Limits: one assistant, one day, 8 stores. Mid-size stores were not tested. Other assistants may differ.

---

# Round 2: shopper-style search (no store names). This is the test the guides now use.

Date: December 2026. Same AI search assistant. One search per store, written the way a shopper would type it.

| Store | Search used | Named in the answer? | Notes |
|---|---|---|---|
| Small: jewelry (vornveil.com) | "Where can I buy dark gothic stainless steel rings, chains and necklaces for streetwear and black outfits?" | No | Answer: Memoriex, eBay sellers, Walmart. |
| Small: swings (heavenlyhammocks.com.au) | "Where can I buy a sensory swing or nest swing for kids in Australia?" | No | Answer: Bunnings, All Things For Kids, The OT Store, Lifespan Kids via Harvey Norman and Myer, Catch, MyDeal, Kmart. |
| Small: outdoor tees (wyldpeak.com) | "Where can I buy outdoor graphic tees and hiking shirts from a brand that plants a tree with every order?" | No | Answer: tentree via Backcountry, MEC, Dick's. One small seller via shop.app, because its listing says every order plants a tree, "which matches your wording more closely". |
| Small: florist (allaboutsprout.com) | "Where can I get fresh custom flower arrangements in The Woodlands, Texas?" | Yes, first | Local listing (Visit The Woodlands) behind it. One other florist came from a 2022 local guide, flagged as possibly outdated. |
| Big: Gymshark | "Where can I buy good gym workout clothes online?" | Yes | Sources mostly listicles and reviews. Assistant noted several articles were a few years old. |
| Big: Allbirds | "Where can I buy comfortable wool sneakers made from sustainable materials?" | Yes, first | Mix of reviews and Allbirds product pages. Repeated "orders may take up to 30 days to ship due to high demand" from an Allbirds product page. |
| Big: Bombas | "Where can I buy comfortable seamless socks, from a brand that donates a pair for every pair bought?" | Yes, best fit | Sources: Inc, Business Insider, Upworthy, retailers. |
| Big: Fashion Nova | "Where can I buy trendy affordable women's fashion and going out outfits online?" | Yes | Source: a Who What Wear listicle. |

## Counts used in the guides
- Named in the answer: big 4 of 4, small 1 of 4.
- Small stores not named: 3 of 4.
- Big stores where the pages behind the answer were mostly other people's articles and reviews: 3 of 4 (Gymshark, Bombas, Fashion Nova).
- Answers flagging old sources: 2 of 8 (one small-store search, one big-store search).
- Big stores where AI repeated an old notice from the brand's own page: 1 of 4 (Allbirds).

Limits: one assistant, one search per store, one day, 8 stores. Mid-size stores not tested. The first round (asking by store name) is kept above for the record but is no longer used in the guides.
