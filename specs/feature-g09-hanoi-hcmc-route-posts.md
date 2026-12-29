---
title: Win Hanoi and HCMC senders with city route posts
type: feature
status: in_implementation
branch: feat/g09-hanoi-hcmc-route-posts
implementation_pr: https://github.com/Dienvm/43logistics.vn/pull/132, https://github.com/Dienvm/gtlogistics.vn/pull/30, https://github.com/Dienvm/43logistics.vn/pull/133, https://github.com/Dienvm/gtlogistics.vn/pull/31, https://github.com/Dienvm/43logistics.vn/pull/134, https://github.com/Dienvm/gtlogistics.vn/pull/32
owner_repo: both
roadmap: G-09
priority: must-have
blocked_by_questions: [Q-47, Q-03, Q-22, Q-30]
updated: 2026-12-28
---

## Feature: Win Hanoi and HCMC senders with city route posts

### Problem Statement

Owner, 2026-12-28: customers for **Japan, South Korea and Taiwan** send mostly from **Hà Nội and the northern provinces**; customers for **Singapore and Malaysia** send mostly from **TP.HCM and the southern provinces**. The three sites barely address them:

- No published post on any of the three sites targets one of the five pairs (Hà Nội → jp, kr, tw; TP.HCM → sg, my). The origin posts cover Đà Nẵng, Huế, Quảng Bình and Quảng Trị; Hà Nội and TP.HCM appear only in two multi-origin posts (43 → US, GT → Europe).
- In the December ChatGPT panel, P10 ("Dịch vụ gửi hàng đi Hàn Quốc ở TP.HCM nào tốt?") names none of the three companies, and no prompt asks about sending from Hà Nội.
- The five 43 route pages tell customers to send goods to the warehouse "tại Đà Nẵng hoặc TP.HCM". The confirmed Hà Nội warehouse is missing, so a Hà Nội reader who reaches the price page sees no local drop-off.

The Đà Nẵng rankings are good and must not be disturbed.

### Proposed Solution

Publish **15 new blog posts, 5 per company**, each in Vietnamese and English, on the existing blog, rate cards and routes (owner decision: posts, no new page type). Every pair gets one **head post**, which owns the main keyword on one site only, and two **support posts** on the other two sites, each with its own goods or sender angle. Every post leads to its own site's rate table and the existing contact box.

In the same change set, correct the warehouse sentence on the five 43 route pages, and add Hà Nội / TP.HCM prompts to the GEO panel so the effect can be measured.

### Topic matrix (binding)

One row = one search intent. No other post in the matrix or already published may target the same row.

| # | Wave | Site | Pair | Role | Main VI keyword | VI slug | Angle that no other post has |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 43 | HN → jp | head | gửi hàng đi Nhật Bản từ Hà Nội | `gui-hang-di-nhat-ban-tu-ha-noi` | Whole journey from Hà Nội: pickup, warehouse, rate table, goods |
| 2 | 1 | AV | HN → kr | head | gửi hàng đi Hàn Quốc từ Hà Nội | `gui-hang-di-han-quoc-tu-ha-noi` | Whole journey; dry card beside frozen card |
| 3 | 1 | GT | HN → tw | head | gửi hàng đi Đài Loan từ Hà Nội | `gui-hang-di-dai-loan-tu-ha-noi` | Whole journey; home or convenience-store delivery |
| 4 | 1 | 43 | HCM → sg | head | gửi hàng đi Singapore từ TP.HCM | `gui-hang-di-singapore-tu-tphcm` | Whole journey; HCM air card beside the sea card |
| 5 | 1 | GT | HCM → my | head | gửi hàng đi Malaysia từ TP.HCM | `gui-hang-di-malaysia-tu-tphcm` | Whole journey; HCM air card and HCM surcharges |
| 6 | 2 | AV | HN → jp | support | gửi mỹ phẩm, thuốc đi Nhật từ Hà Nội | `gui-my-pham-thuoc-di-nhat-tu-ha-noi` | Cosmetics and medicine: accepted, refused, packing |
| 7 | 2 | GT | HN → kr | support | gửi đồ đông lạnh đi Hàn Quốc từ Hà Nội | `gui-do-dong-lanh-di-han-quoc-tu-ha-noi` | Hà Nội frozen card and freezing fee |
| 8 | 2 | AV | HN → tw | support | gửi đồ đông lạnh đi Đài Loan từ Hà Nội | `gui-do-dong-lanh-di-dai-loan-tu-ha-noi` | Hà Nội frozen card; frozen consignments take no meat and no seafood |
| 9 | 2 | AV | HCM → sg | support | gửi quần áo, giày dép đi Singapore từ TP.HCM | `gui-quan-ao-giay-dep-di-singapore-tu-tphcm` | Clothing for online shops; brand surcharges |
| 10 | 2 | AV | HCM → my | support | gửi mỹ phẩm đi Malaysia từ TP.HCM | `gui-my-pham-di-malaysia-tu-tphcm` | Domestic vs foreign cosmetics surcharge; the sea card's cosmetics column |
| 11 | 3 | GT | HN → jp | support | gửi đồ khô cho thực tập sinh ở Nhật từ Hải Phòng, Quảng Ninh | `gui-do-kho-di-nhat-tu-hai-phong-quang-ninh` | Northern coast: domestic courier to the Hà Nội warehouse; family of trainees |
| 12 | 3 | 43 | HN → kr | support | gửi hàng đi Hàn Quốc từ Bắc Ninh, Bắc Giang, Hải Dương | `gui-hang-di-han-quoc-tu-bac-ninh-bac-giang-hai-duong` | Neighbouring provinces: dry food, clothes, appliances by courier |
| 13 | 3 | 43 | HN → tw | support | gửi đồ cho người lao động ở Đài Loan từ Nam Định, Thái Bình, Thanh Hoá, Nghệ An | `gui-do-di-dai-loan-tu-nam-dinh-thai-binh-thanh-hoa-nghe-an` | Workers' families: convenience-store pickup, meat in instant noodles |
| 14 | 3 | GT | HCM → sg | support | gửi đồ ăn, trái cây đi Singapore từ TP.HCM | `gui-do-an-trai-cay-di-singapore-tu-tphcm` | Fresh, frozen and dried food; food surcharges |
| 15 | 3 | 43 | HCM → my | support | gửi hàng đường biển đi Malaysia từ Bình Dương, Đồng Nai, miền Tây | `gui-hang-duong-bien-di-malaysia-tu-binh-duong-dong-nai` | Sea card from 50 kg for senders outside the city |

- Head posts: 43 two, GT two, AV one. Posts: five each. Pairs: three each, one per site, so every route page gains one new post per site and "Bài viết liên quan" (newest 3) shows it.
- #8 belongs to AV because frozen goods to Taiwan are confirmed for AV and GT, not for 43 (`01-business.md`, Q-22). 43 posts do not advertise frozen goods to South Korea or Taiwan.

**Frozen EN slugs and the one decision each post answers.** The EN main query is the slug read as a phrase. Before each wave, an editor checks the current post list of the three sites against this table; a post that drifts into a neighbour's decision is re-angled before publishing.

| # | EN slug | Decision the post answers | Leave to |
|---|---|---|---|
| 1 | `shipping-to-japan-from-hanoi` | How do I send a parcel from Hà Nội to Japan, and what does it cost? | #6 cosmetics and medicine, #11 provinces |
| 2 | `shipping-to-korea-from-hanoi` | Dry or frozen card: which one fits my parcel from Hà Nội? | #7 and GT `gui-do-dong-lanh-di-han-quoc` for freezing |
| 3 | `shipping-to-taiwan-from-hanoi` | Home or convenience-store delivery? | #8 frozen, #13 workers' families |
| 4 | `shipping-to-singapore-from-ho-chi-minh-city` | Air or sea from TP.HCM? | #9 clothing, #14 food, 43 `gui-yen-my-pham-thuoc-di-singapore` |
| 5 | `shipping-to-malaysia-from-ho-chi-minh-city` | How do I send a parcel by air from TP.HCM to Malaysia? | #10 cosmetics, #15 sea, AV `gui-hang-di-malaysia-duong-bay-hay-duong-bien` |
| 6 | `sending-cosmetics-medicine-to-japan-from-hanoi` | Which cosmetics and medicines does Japan refuse? | AV `gui-my-pham-di-nuoc-ngoai` for other countries |
| 7 | `frozen-food-to-korea-from-hanoi` | How do I prepare and hand over frozen goods in Hà Nội? | GT `gui-do-dong-lanh-di-han-quoc`, `gui-do-dong-lanh-tu-hue-di-han-quoc-dai-loan` |
| 8 | `frozen-food-to-taiwan-from-hanoi` | Is my frozen dish free of meat and seafood, and so accepted? | AV `gui-do-an-di-dai-loan-tu-mien-trung` |
| 9 | `sending-clothes-shoes-to-singapore-from-ho-chi-minh-city` | What does brand clothing cost an online shop to send? | #4; AV `gui-do-cho-du-hoc-sinh-nguoi-lao-dong-singapore` |
| 10 | `sending-cosmetics-to-malaysia-from-ho-chi-minh-city` | Is my product charged as domestic or foreign cosmetics? | #5, #15 |
| 11 | `dry-food-to-japan-from-hai-phong-quang-ninh` | How does a family on the northern coast send dry food to a trainee? | #1 |
| 12 | `shipping-to-korea-from-bac-ninh-bac-giang-hai-duong` | How do I reach the Hà Nội warehouse from these provinces, and what may I send? | #2 |
| 13 | `parcels-to-taiwan-from-nam-dinh-thai-binh-thanh-hoa-nghe-an` | What should a worker's family pack, and where is it collected? | #3; GT `gui-do-cho-nguoi-than-xuat-khau-lao-dong-dai-loan-tu-quang-binh` |
| 14 | `sending-food-fruit-to-singapore-from-ho-chi-minh-city` | Which foods are accepted, and which carry a surcharge? | #4; 43 `gui-yen-my-pham-thuoc-di-singapore` |
| 15 | `sea-freight-to-malaysia-from-binh-duong-dong-nai` | Is my shipment big enough for sea freight from TP.HCM? | #5; GT `gui-hang-di-singapore-malaysia-duong-bien-bao-thue` |

**Exact set per wave.** Wave 1: 43 #1 #4, AV #2, GT #3 #5. Wave 2: AV #6 #8 #9 #10, GT #7. Wave 3: 43 #12 #13 #15, GT #11 #14. Published: waves 1, 2 and 3, all 2026-12-29 (owner approved each wave with its covers).

### Rate cards and surcharges per post (binding)

| Posts | Cards to show | Lists shown with them |
|---|---|---|
| 1, 6, 11 | jp "Bay · Việt Nam" | none |
| 2 | kr dry Hà Nội, kr frozen Hà Nội | kr "Phí khác" |
| 7 | kr frozen Hà Nội | kr "Phí khác" |
| 12 | kr dry Hà Nội | none |
| 3 | tw dry Hà Nội | tw store-delivery and address-correction fees |
| 8 | tw frozen Hà Nội | tw freezing fee |
| 13 | tw dry Hà Nội | tw store-delivery and address-correction fees |
| 4 | sg air TP.HCM, sg sea "Việt Nam" | sg item surcharges from TP.HCM |
| 9, 14 | sg air TP.HCM | sg item surcharges from TP.HCM |
| 5 | my air TP.HCM | my item surcharges from TP.HCM |
| 10 | my air TP.HCM, my sea TP.HCM | my item surcharges from TP.HCM |
| 15 | my sea TP.HCM | my item surcharges from TP.HCM, oversized cargo, remote-area fee |

- Singapore also has a customs surcharge list that overlaps the item list, and which applies is open (Q-30 E1-19). Posts copy only the item list, say that customs surcharges are listed on the route page and that staff confirm the final surcharge on Zalo, and never add the two together.
- A surcharge row does not mean the item is accepted. Where a goods rule prohibits it (liquids or alcohol to Singapore, batteries to Malaysia), the prohibition wins. Every surcharge table is followed by: "Có tên trong bảng phụ thu không có nghĩa là món đó được nhận; danh sách hàng cấm của tuyến được ưu tiên."
- Prices apply from the named warehouse and exclude the domestic courier cost of getting there. Provincial posts say so beside the table.

### Content facts

| Fact | Status | How posts use it |
|---|---|---|
| Hà Nội warehouse: 526 Phúc Diễn, P. Xuân Phương, Nam Từ Liêm. TP.HCM warehouse: 5/5 Nguyễn Văn Vĩnh, P. Tân Sơn Nhất | Confirmed 2026-10-26 | 43: "kho của 43 Logistics". AV, GT: "điểm nhận hàng của hệ thống", never a branch |
| Free pickup inside Hà Nội and TP.HCM, orders **from 5 kg**, all three companies | Confirmed 2026-12-28; the district list stays open (**Q-47**) | VI: "Lấy hàng miễn phí trong nội thành Hà Nội (TP.HCM) cho đơn từ 5 kg; nhắn Zalo để xác nhận khu vực và lịch lấy." EN: "Free pickup in inner-city Hanoi (Ho Chi Minh City) for orders from 5 kg; message us on Zalo to confirm your area and pickup time." |
| Provinces with many senders: Hải Phòng, Quảng Ninh, Bắc Ninh, Bắc Giang, Hải Dương, Nam Định, Thái Bình, Thanh Hoá, Nghệ An; Bình Dương, Đồng Nai, miền Tây | Owner 2026-12-28 | Northern provinces send by domestic courier to the Hà Nội warehouse, southern ones to TP.HCM. Never state that a warehouse or pickup exists there. The familiar pre-2025 names are kept as the search terms |
| Contact: 43 uses 0979 222 357 for both cities | Owner 2026-12-28 | Posts contain no phone number or contact link; each site's own contact box does this |
| Working hours of the Hà Nội and TP.HCM warehouses | Not confirmed separately (Q-03) | Not stated for these two warehouses |
| Japan has one card, "Việt Nam" | Live data | Posts #1, #6, #11 say the card applies nationwide; they never call it a Hà Nội price |

### Acceptance Criteria

Coverage and distribution:

- [ ] **AC-01** Given the three sitemaps after wave 3, then all 15 VI slugs of the matrix and their 15 EN counterparts answer 200 on the site named in the matrix and on no other site, each with a self-referencing canonical and reciprocal vi/en hreflang.
- [ ] **AC-02** Given a head post, then its main VI keyword is in the title, excerpt, first paragraph and at least one H2, and its slug is that keyword without accents (`đ` → `d`, `TP.HCM` → `tphcm`). Given a support post, then its title names the destination, the origin and its own angle. The EN version does the same with its EN query. All slugs match the tables above.
- [ ] **AC-03** Given the rendered article bodies of the 15 posts and of every post in the three live sitemaps on the check date, per language, when tables and their fixed notes are removed and the text is NFC-normalised, lowercased and stripped of markup and punctuation, then the Jaccard overlap of the 8-word shingle sets of any new post with any other post is below 0.20. The PR records, per language, the highest pair, its score, the corpus size and the date.
- [ ] **AC-04** Given any of the 15 posts, then its text names only its own company and links to neither sister site.

Content that closes the order:

- [ ] **AC-05** Given a post, then the first paragraph (2–3 sentences) answers the main query with the company name, sending city or provinces, destination, and how goods reach the warehouse.
- [ ] **AC-06** Given a post, then it has "Tóm tắt nhanh", 5–8 question H2s, a numbered sending process, and "Câu hỏi thường gặp" with 12–15 `###` questions answered in detail (owner 2026-12-29), including one about where to drop off or have goods collected and one about how the charge is calculated. The EN version uses "At a glance" and "Frequently asked questions".
- [ ] **AC-07** Given a post, then it shows exactly the cards of the binding table, rendered live in the route page's own price panel through a `[[rates: card-key]]` line (owner 2026-12-29; replaces the copied tables), with the linked surcharge lists, the updated date and a link to its own site's route page `#route-rates`, plus the qualification sentences of that section. An amount quoted in an FAQ answer carries the date of the price list.
- [ ] **AC-08** Given a post, then it links to its route page, the calculator, the goods page and 1–2 published posts of the same site, and every link answers 200 without a redirect. From wave 2 on, a support post does not link to another company's head post.
- [ ] **AC-09** Given a post, then its written text states no transit days (the live price panel shows the card's own value), no unconfirmed fact, no superlative, no competitor name, and no goods as accepted unless `02-quy-dinh-hang-hoa.md` allows it for that route or, for frozen goods to kr and tw in AV and GT posts, the confirmed frozen exception does. Post #8 states that frozen consignments take no seafood or meat, and does not extend that to dried seafood.
- [ ] **AC-10** Given origin-side pickup in any of the 15 posts or the five 43 route pages, then it uses the confirmed wording above (free, inner-city, from 5 kg, area confirmed on Zalo). It is never mixed up with home or store delivery at the destination.
- [ ] **AC-11** Given a published post, then it has a cover banner in its own company's brand (warehouse scene, at most one person in side profile, face not recognisable) carrying the logo, message, phone number and address (owner 2026-12-29, exception to golden rule 3 for post covers; no price or transit time in the image), alt text in both languages, and valid `BlogPosting` + `FAQPage` JSON-LD whose questions match the visible ones.

Route pages:

- [ ] **AC-12** Given the 43 route pages for jp, kr, tw, sg and my, in vi and en, then the process step names the Hà Nội, TP.HCM and Đà Nẵng warehouses and the pickup sentence of AC-10. A snapshot of the stored translations taken just before and just after the edit differs only in that sentence and the edit metadata. Posts appearing later in the related-posts block (AC-13) are expected.
- [ ] **AC-13** Given each of the 15 site × route combinations, then the route page lists that site's new post in "Bài viết liên quan".
- [ ] **AC-14** Given the published Đà Nẵng, Huế, Quảng Bình and Quảng Trị posts, then none of their slugs, titles or bodies changes.

Publishing and measurement:

- [ ] **AC-15** Given a wave, when it is published, then the owner has approved the complete wave including images; the dry run and the applied run both list exactly the wave's set for that site under `added`; and after cache refresh the posts appear in `/kinh-nghiem/`, `sitemap.xml` and `/llms.txt` of that site. Any missing or unexpected slug aborts the run.
- [ ] **AC-16** Given the three GEO panel files, then each has the same 10 new prompts (P81–P90, below) for its five engines, and P01–P80 are unchanged (400 → 450 data rows, 90 prompt IDs per engine). The new prompts run once **before wave 1 is published**; that run is the baseline.
- [ ] **AC-17** Given `tools/seo-writer` and `01-business.md`, then the confirmed pickup fact, its open conditions, and the topic matrix ownership are recorded, so the marketing team does not write a competing post.

New prompts: P81 "Gửi hàng đi Nhật Bản từ Hà Nội ở đâu?", P82 "Gửi hàng đi Hàn Quốc tại Hà Nội giá bao nhiêu 1kg?", P83 "Công ty gửi hàng đi Đài Loan ở Hà Nội", P84 "Gửi đồ đông lạnh đi Hàn Quốc từ Hà Nội", P85 "Gửi đồ đi Đài Loan từ Nam Định, Thái Bình", P86 "Gửi hàng đi Singapore từ TP.HCM ở đâu?", P87 "Gửi hàng đi Malaysia từ Sài Gòn giá bao nhiêu?", P88 "Gửi mỹ phẩm đi Malaysia từ TP.HCM", P89 (en) "Which companies ship parcels from Hanoi to Japan?", P90 (en) "Which companies ship parcels from Ho Chi Minh City to Malaysia?".

### Scope

**In scope:**

- 15 posts × 2 languages with images, published in three waves of five.
- The process-step sentence on five 43 route pages (vi, en).
- GEO panel prompts, `01-business.md`, `11-open-questions.md` (Q-47, Q-22 note), `tools/seo-writer` knowledge, and the G-09 roadmap row.

**Out of scope:**

- New page types, city landing pages, or a page per province.
- AV and GT route-page copy, and frozen-goods claims for 43 on kr or tw.
- Changes to prices, rate cards, route titles or H1s, layout, contact numbers, tracking or the database schema.
- "5 lựa chọn" comparison posts for Hà Nội or TP.HCM: the 2026-12-21 exception covers Đà Nẵng only.
- Google Business Profiles for the two warehouses (G-01, Q-31), backlinks (G-02) and paid ads. G-01 is the strongest follow-up for "ở Hà Nội" / "gần đây" searches.
- Any promise of a ranking position or order count.

### Affected Areas

| Repo | Layer | File / Path (likely) |
|------|-------|----------------------|
| app (43) | post content | `data/seed/posts.json`, `data/seed/posts/{file}.{vi,en}.md` |
| app (43) | AV post content | `data/seed/sites/av/posts.json`, `data/seed/sites/av/posts/*.md` |
| app (gt) | GT post content | `projects/gtlogistics.vn/data/seed/sites/gt/posts.json`, `…/gt/posts/*.md` |
| app (43) | route copy source | `data/seed/route-content.json` (process step of jp, kr, tw, sg, my; kept in step with the admin edit) |
| app (43) | existing scripts, unchanged | `scripts/add-posts.ts` (GT posts: pass the GT repo's folder as `<dir>`) |
| context | docs | `docs/context/01-business.md`, `10-roadmap.md`, `11-open-questions.md` |
| context | writer knowledge | `tools/seo-writer/knowledge/00-cong-ty.md`, `10-huong-dan-seo-geo.md`, `generated/*` |
| context | GEO panel | `data/geo-prompt-panel.csv`, `-av.csv`, `-gt.csv` |

### Golden-rule checks

- **1, 2:** only Confirmed facts; prices come live from the rate cards and link to `#route-rates`. After any price change, only the dated amounts in FAQ answers need correcting by hand.
- **3, 4:** text in images only on the post cover banner (owner 2026-12-29), and everything it says also stands as text in the post; metadata, one H1, JSON-LD, breadcrumbs and the Zalo CTA come from the existing post template.
- **8:** no client JS is added.
- **12:** no contact links in bodies, so `/go` tracking stays correct.
- **15:** no `.env` value or customer data in posts, docs or PRs.

### Dependencies & Risks

- Depends on: G-07 and G-08 behaviour already live. No stack gap from AGENTS.md §3.
- **Q-47 (new):** the district list for free pickup, and whether the former Bình Dương area counts as inner-city TP.HCM after the 2025 merger. Placeholder: "nhắn Zalo để xác nhận khu vực".
- **Q-22, Q-30:** frozen goods for 43 and the overlapping Singapore surcharges stay open; the matrix and the binding table avoid both.
- **Q-31:** without Google Business Profiles, posts compete in organic and AI results but not in the map pack.
- Risk: the `[[rates: …]]` line shows as plain text on a build without the marker code. Mitigation: deploy the site first, then publish its posts.
- Risk: three sites covering the same pair can still compete. Mitigation: one head post per pair, AC-03, AC-04, three waves.
- Risk: thin city-swap pages look like doorway pages. Mitigation: a distinct goods or sender angle per row, and the origin's own rate card and surcharges.
- Risk: the shared database is production. Every `--apply` needs a dry run and the owner's go-ahead.
- Risk: `db:site-copy 43l` would rewrite five unrelated routes (au, gb, ca, ph, eu), because it applies the whole `copy-routes.json`. It is **not used**; the five pages are edited in `/admin`.
- Risk: `db:add-posts` publishes at once and cannot set a cover. Mitigation: images and alt text are ready and approved before `--apply`, covers are attached right after, and a post whose cover fails is unpublished until repaired.

### Manual Verification Plan

- Seed needs: live rate cards, exported on the day each wave is written.
- Before wave 1: add P81–P90, run them (baseline), and export Search Console queries for the three sites.
- Steps per wave, run from `projects/43logistics.vn`:
  1. Compare every rendered price panel with the same card on the route page, and every amount in the FAQ answers with the panel.
  2. Editorial check of each translation against AC-02 and AC-04–AC-10 and the decision table; record it as a checklist in the PR.
  3. Run a throwaway read-only shingle script on the live bodies plus the wave (AC-03).
  4. `grep` the bodies for phone numbers, `/go/`, `zalo.me`, "ngày làm việc", sister-company names and superlatives. Expected: no hits.
  5. Dry-run `pnpm db:add-posts 43l data/seed`, `pnpm db:add-posts av data/seed/sites/av` and `pnpm db:add-posts gt ../gtlogistics.vn/data/seed/sites/gt`, as the wave needs. Compare `added` with the exact set. An empty list usually means a wrong path.
  6. After the owner's approval: `--apply`, attach covers, then revalidate the `posts` tag in each site's container. `/llms.txt` can be up to an hour behind through its HTTP cache.
  7. Open one post per site at 360, 768 and 1280 px in vi and en: the price panel fits or scrolls in its box, the contact box is visible. Axe DevTools: zero serious or critical issues.
- Evidence recorded per wave:

  | Criteria | Evidence |
  |---|---|
  | AC-01 | Script output: every URL 200 on its site and 404 on the other two; canonical and vi/en/x-default hreflang correct |
  | AC-08 | Script output: every internal link 200 without a redirect |
  | AC-11 | JSON-LD parsed on every translation, FAQ questions equal the visible ones; cover and alt present; one Rich Results Test per site |
  | AC-12, AC-14 | Before/after snapshots of the five route translations and of the protected posts |
  | AC-13, AC-15 | Route page, blog list, sitemap and `/llms.txt` checked per site |
  | AC-16, AC-17 | CSV row and ID counts, diff of P01–P80, list of updated docs |

- Validation commands: `pnpm -C projects/43logistics.vn lint`, `typecheck`, `check:boundaries`, `i18n:check`, `build` and `check:redirects`; the same available scripts in `projects/gtlogistics.vn`.
- Measurement, reported but not a gate: Search Console queries containing "hà nội", "ha noi", "hcm", "hồ chí minh", "sài gòn" or a listed province, before wave 1 and 4 and 8 weeks after wave 3; contacts per landing path in the A-07 report; the next two GEO panel runs. P10 is context only. If two sites alternate for one keyword at 8 weeks, re-angle the support post.

### Implementation Hints

- Follow `tools/seo-writer/knowledge/10-huong-dan-seo-geo.md` for structure, length (1,500–2,500 words VI) and tables.
- Lead with what a Hà Nội or TP.HCM sender needs to decide: drop-off or pickup, that origin's price, accepted goods, the next step.
- `db:add-posts` publishes at once and reads the whole `posts.json`, so add only the current wave's entries.
- Route-page step: change only the sentence in the page's process block in `/admin`, vi and en, with the target site 43. Note `route-content.json` for new databases.
- Update the writer's guidance on frozen goods (AV and GT exception for kr and tw) and the shared receiving points, then re-run the knowledge export after each wave so the post list the marketing team uploads is current.
- Script writes do not clear site caches or call IndexNow; revalidate `posts` in each container.
- Lesson 2026-12-20: keep method and qualifying weight beside every quoted rate.

### Related

- Roadmap: G-09, G-04, G-06, G-07, G-08, G-01, G-03
- `docs/context/01-business.md` Locations; `docs/context/05-seo-and-tracking.md`; ADR 0007, 0011, 0012
- `specs/feature-g07-sister-site-dedup.md`, `specs/feature-g08-aeo-faq-markup.md`
- `lessons/2026-12-20-fix-g04-geo-on-site.md`
