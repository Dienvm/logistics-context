# 01 — Business context

> Source: WordPress database dump of 43logistics.vn (2026-10-18) + live site review. Values in "quotes" are verbatim from the old site.
> Anything marked `NEEDS CONFIRMATION` must be confirmed by the business owner before it is published (tracked in `11-open-questions.md`).

## Company

| Field | Value | Status |
| --- | --- | --- |
| Brand name | "43 Logistics" | Confirmed |
| Alternate name (schema) | "43Logistics.vn" | From Rank Math config |
| Tagline (WP) | "Vận chuyển hàng Quốc Tế" | Confirmed |
| Header tagline | "43 Logistics - Gửi hàng đi nước ngoài!" | Confirmed |
| Legal company name | "Công ty TNHH Dịch vụ Thương mại Xuất nhập khẩu 43 Logistics" (cased like AV and GT; Google Maps shows it title-cased). International name (tax registry): "43 LOGISTICS IMPORT EXPORT TRADING SERVICES COMPANY LIMITED" | **Confirmed** (owner, 2026-12-09: tax registry record and Google Maps listing) |
| Tax code (MST) / business licence | MST **0402199000**, active; registered and tax address "24 Bình Hòa 6, Phường Cẩm Lệ, TP Đà Nẵng" (matches the head office); managed by Thuế cơ sở 4 TP Đà Nẵng; main activity "Hoạt động dịch vụ hỗ trợ khác liên quan đến vận tải". Legal representative on record: not published | **Confirmed** (owner, tax registry record, 2026-12-09) |
| Founded | Active since **2023-07-05** (tax registry) | **Confirmed** (owner, 2026-12-09) |
| Trust numbers (years, customers, shipments) | None on the old site. The only counters ("Outlet Office", "Happy Customer", "Local Courier") are theme demo widgets on the Lorem-ipsum About pages, so they are not facts | `NEEDS CONFIRMATION` (Q-23) |
| Domain | `https://43logistics.vn` (https, non-www) | Confirmed |
| Not affiliated | `43logistics.com` ("43 LOGISTICS … International Courier Services") is an unrelated foreign company; answer engines confused the two in the 2026-11 GEO panel. Never link to it; disambiguate with the tax code, founding year, Đà Nẵng address and the `.vn` domain | Confirmed (owner, 2026-12-09) |
| Sister company | Quý Nam (`https://quynam.vn`), same HCMC address "34 Nguyễn Trọng Lội, P4, Tân Bình". **Reference for site structure only** (sitemap, page types, page count, layout, feature patterns). Its facts, prices, numbers, slogans, images and wording are **not** a source for 43logistics.vn; 43L publishes only its own facts | Confirmed by owner 2026-10-21 (Q-21, clarified the same day) |

## Locations

| Location | Address (owner list, 2026-10-26, post-2025 ward names) | Notes |
| --- | --- | --- |
| Đà Nẵng (head office / warehouse) | "24 Bình Hoà 6, P. Cẩm Lệ" | **Confirmed** by the owner, 2026-10-26 (was "24 Bình Hòa 6, Khuê Trung, Cẩm Lệ" before the 01/07/2025 reform; the old postal code 50700 is no longer published) |
| TP. Hồ Chí Minh (warehouse) | "5/5 Nguyễn Văn Vĩnh, P. Tân Sơn Nhất" | **Confirmed** by the owner, 2026-10-26; replaces "34 Nguyễn Trọng Lội, P4, Tân Bình" |
| Hà Nội (warehouse) | "526 Phúc Diễn, P. Xuân Phương, Nam Từ Liêm" | **Confirmed** by the owner, 2026-10-26 |
| Huế (warehouse) | "06 Phạm Văn Đồng, P. Vĩ Dạ" | **Confirmed** by the owner, 2026-10-26 |
| Quảng Bình (warehouse / collection point) | "60B Lý Thường Kiệt, P. Đồng Hới" | **Confirmed** by the owner, 2026-10-26. Stored with province "Quảng Trị" (Quảng Bình merged into Quảng Trị in 2025); shown under the name "Quảng Bình" |
| Quảng Trị (warehouse / collection point) | "Thôn Tân Lộc, Xã Cửa Việt" | **Confirmed** by the owner, 2026-10-26 |
| Overseas | Singapore → VN page mentions "kho Singapore" (receive, sort, repack) | Address `NEEDS CONFIRMATION` |

**Free home pickup** (**Confirmed** by the owner, 2026-12-28, for 43, AV and GT): free in inner-city Hà Nội and inner-city TP.HCM for orders **from 5 kg**. The district list is open (Q-47), so copy always says the area and time are confirmed on Zalo. No pickup is confirmed in any other province.

**Where senders come from** (owner, 2026-12-28): Japan, South Korea and Taiwan mostly from Hà Nội and the north (Hải Phòng, Quảng Ninh, Bắc Ninh, Bắc Giang, Hải Dương, Nam Định, Thái Bình, Thanh Hoá, Nghệ An); Singapore and Malaysia mostly from TP.HCM and the south (Bình Dương, Đồng Nai, miền Tây). Provinces send by domestic courier to the Hà Nội or TP.HCM warehouse. 43 uses 0979 222 357 for both cities.

## Contact channels

| Channel | Value | Notes |
| --- | --- | --- |
| Hotline / Zalo | "0979 222 357" · E.164 `+84979222357` | Primary. `tel:+84979222357`, `https://zalo.me/0979222357` **Confirmed** by the owner, 2026-10-22 (S-05b; `projects/43logistics.vn/data/owner-confirmations.json`). |
| WhatsApp | `https://wa.me/84979222357` | Old site used `wa.me/0979222357` (broken, missing country code) **Confirmed** by the owner, 2026-10-22 (S-05b; `projects/43logistics.vn/data/owner-confirmations.json`). |
| Messenger | `https://m.me/43logistics.official` | **Confirmed** by the owner, 2026-11-26 (official page; was `m.me/43logistics`, 2026-10-22). |
| Facebook | `https://www.facebook.com/43logistics.official` | **Confirmed** by the owner, 2026-11-26 (official page; was `facebook.com/43logistics`, 2026-10-22). |
| Second number | "0827 575 567" (blog: "Call/Zalo/ Whatsapp") | `NEEDS CONFIRMATION` — still in use? Owner decision 2026-10-22: not published (one primary number, Q-06). |
| Email | "43logistics.danang@gmail.com" | Recommend a domain mailbox; old form sent from `email@43logistics.vn` (may not exist → deliverability risk) **Confirmed** by the owner, 2026-10-22 (S-05b; `projects/43logistics.vn/data/owner-confirmations.json`). |
| Opening hours | Header: "T2 - T7: 08:00 - 18:00" · Contact page: "Từ thứ 2 -> Sáng thứ 7" · schema: 09:00–17:00 · route pages: "CSKH 24/7" | **Contradictory** — `NEEDS CONFIRMATION`; store one value in `site_settings` Owner decision 2026-10-22: **T2–T7 08:00–18:00** (the header value) is Confirmed; 24/7 stays unconfirmed (Q-03). S-04b: owner confirmed "CSKH 24/7" may be published (2026-10-22). |

## Services (as described on the old site)

Outbound (Việt Nam → nước ngoài), air + sea, door-to-door, free packing and weighing at the warehouse, customs handled by 43 Logistics, partners/carriers mentioned: DHL, UPS, FedEx, CJ Logistics, EMS.

| Route | Old URL | Legacy price (VND) | Legacy transit | Other facts on page |
| --- | --- | --- | --- | --- |
| Singapore | `/dich-vu/gui-hang-di-singapore/` | 1-5kg 150.000đ/kg · 6-20kg 88.000đ/kg · 21-100kg 68.000đ/kg · Trên 100kg 57.000đ/kg (blog 11/2025 says air 85.000 VND/kg, sea ≈0,8 SGD/kg) | 1-2 ngày làm việc kể từ ngày bay; frozen 24h | "Lịch bay thứ 3-5-7 hàng tuần"; "Giá chưa bao gồm VAT, phí bảo hiểm hàng hóa nếu có"; free home delivery |
| Malaysia | `/dich-vu/gui-hang-di-malaysia/` | 1-50kg 68.000đ/kg · 51-100kg 58.000đ/kg · Trên 100kg 52.000đ/kg · Trên 300kg liên hệ | Air 2-4 ngày làm việc; frozen 1-2 ngày; sea 7-10 ngày; Sabah/Sarawak +1-2 ngày | |
| Hàn Quốc | `/dich-vu/gui-hang-di-han-quoc/` | Đồng giá 1-100kg 75.000đ/kg (blog 11/2025: 68.000 VND/kg) | 2-4 ngày làm việc | Tracking via CJ Logistics, EMS; free delivery in Korea > 5kg |
| Đài Loan | `/dich-vu/gui-hang-di-dai-loan/` | Đồng giá 1-100kg 95.000đ/kg | 2-4 ngày làm việc | Page copy duplicated with Japan page |
| Nhật Bản | `/gui-hang-di-nhat-ban-2-chieu/` | Đồng giá 1-100kg 95.000đ/kg | 2-4 ngày làm việc | "2 chiều" (two-way) in title — inbound JP→VN `NEEDS CONFIRMATION`; free delivery > 5kg |
| Thái Lan | `/gui-hang-di-thai-lan/` | 5-10kg 100.000 · 10-30kg 90.000 · 30-40kg 80.000 · 40-50kg 70.000 · 50-70kg 65.000 · 70-100kg 60.000 (đ/kg) · >100kg liên hệ | 2-3 ngày bay nhanh / 7-10 ngày bay chậm | "không có phụ thu cho từng loại"; delivery fee may apply |
| Mỹ | `/gui-hang-di-my/` | 0.5kg 1.146.215đ · 1kg 1.227.963đ · 5kg 2.123.931đ · 10kg 3.143.272đ · 12kg 3.595.778đ · 15kg 4.214.357đ · 17kg 4.596.289đ · 20kg 5.173.026đ · 21kg+ 220.000đ/kg | 8-12 ngày (bay chậm), 3-5 ngày (bay thẳng), 3-4 tuần (biển) | Weight rounded up to 0.5kg; prices for normal goods only |

Inbound (nước ngoài → Việt Nam): **Singapore → VN** (`/van-chuyen-hang-singapore/`) — air to HN/HCM, sea for big shipments, prices not public ("sẽ không được công khai"), insurance 10% → 100% compensation, otherwise "đền bù x3 lần phí vận chuyển". Malaysia → VN and Thailand → VN exist only as empty menu items — `NEEDS CONFIRMATION`.

Common rules shown on many pages:

- Volumetric weight: **(Dài × Rộng × Cao) cm / 5000 = kg** (the chargeable weight is the higher of actual and volumetric).
- New-customer offer: "Bạn là khách hàng mới? Nhận ngay 10% ưu đãi" — **Confirmed running** by the owner, 2026-10-22 (Q-07).
- Process (4 steps on home): 1 Tiếp nhận & tư vấn → 2 Nhận hàng tại kho, cân kiểm → 3 Đóng gói & thanh toán → 4 Thông quan, vận chuyển, giao hàng. "Người gửi chỉ thanh toán một lần duy nhất và người nhận chỉ nhận hàng!"

> **Owner confirmation, 2026-10-22 (S-05b):** the per-route prices and transit times in `projects/43logistics.vn/data/seed/routes.legacy.json` for SG, MY, KR, TW, JP, TH and US are **Confirmed** as published on the live site, and `pnpm db:confirm` marks those routes verified. SG→VN stays "liên hệ". VAT/insurance/surcharge rules remain open (Q-04).
>
> All legacy prices date from Dec 2023 – Jan 2024 except the 2025 blog posts. Treat any price not listed in the confirmation above as unverified seed data (`projects/43logistics.vn/data/seed/routes.legacy.json`, `is_verified = false`). The public site must show `updated_at` next to each rate table.

## Route page content (owner decisions, 2026-10-22, S-04b)

The route pages publish the owner's live-site content, rewritten, from `projects/43logistics.vn/data/seed/route-content.json`:
- **Confirmed:** (a) "CSKH 24/7"; (d) accepted goods per route as listed on the live site, including medicine, cosmetics and fresh food (as approved `goods_rules`); (f) free home delivery (KR/TW/JP over 5 kg) and the per-route price notes.
- **Not confirmed, so not published:** (b) insurance/compensation promises (Q-09); (c) a Hà Nội warehouse (Q-02; superseded: **confirmed** on 2026-10-26, see Locations); (e) carrier names (DHL/UPS/FedEx, Q-08).
- **Never published:** counterfeit goods, unlabelled cosmetics, links to other companies, unconfirmed services (checkout/order/permit, marketplace buying).

## Audience (confirmed for the rebuild)

1. **Senders in Vietnam shipping abroad** — families sending food/gifts to relatives, small online shops. Mobile-first, Zalo users, care about price per kg, days, what is allowed, and trust.
2. **Vietnamese living abroad** (Singapore, Korea, Japan, Taiwan, USA…) — receivers of parcels and senders back to Vietnam. Use Zalo plus WhatsApp/Messenger; sometimes read English.

Secondary (not designed for yet): businesses with regular freight, foreigners in Vietnam.

## Goals & KPIs

| Goal | KPI |
| --- | --- |
| More contacts from organic + ads | `contact_events` (Zalo/call/WhatsApp/Messenger) + `leads` per week, by route and by source |
| Measurable ads | Every lead/contact carries `utm_*` + click IDs; conversions sent to Google Ads, Meta, TikTok |
| Trust | Real photos, verified prices with date, legal info, policies, consented testimonials |
| Bilingual | VI + EN for home, 7 outbound routes, SG→VN, contact, about |
| Speed | LCP < 2.5 s mobile on route pages |

## Sister site: AV Logistics (avlogistics.vn, ADR 0012)

A separate legal entity in the group. Facts are confirmed per site (rule 1). Until MS-02 they live in the fork's `projects/avlogistics.vn/app/data/seed/site-settings.legacy.json` and `data/owner-confirmations.json`.

| Field | Value | Status |
| --- | --- | --- |
| Brand name | "AV Logistics" | Confirmed (logo, owner 2026-10-30) |
| Slogan | "Nhanh - An toàn - Tiết kiệm" | Confirmed (logo and office sign) |
| Legal name | Công ty TNHH Dịch vụ Thương mại Xuất nhập khẩu AV Logistics (EN: AV Logistics Import Export Trading Services Company Limited) | Confirmed (masothue.com, given by the owner 2026-10-30) |
| Tax code | 0402317649 (active since 2026-01-16) | Confirmed (same source) |
| Address / warehouse | 20 Tú Quỳ, Phường Hòa Khánh, TP Đà Nẵng; also the receiving warehouse | Confirmed (owner 2026-10-30) |
| Phone / Zalo | 0905 985 963 (Zalo is the same number) | Confirmed (owner 2026-10-30) |
| Email | avlogistics.danang@gmail.com | Confirmed (owner `info.txt`) |
| Routes and retail rate cards | The same as 43 Logistics (shared tables) | Confirmed (owner 2026-10-30: "giống") |
| Hours | — | `NEEDS CONFIRMATION` (43's T2–T7 08:00–18:00 shown only in preview) |
| Facebook | `https://www.facebook.com/people/AV-Logistics-Official/61596062579012/` (Messenger `https://m.me/61596062579012`) | **Confirmed** by the owner, 2026-11-26 (official page; replaces the 2026-11-12 share link) |
| Zalo OA, GTM, new-customer offer | Exist; the owner will send them | `NEEDS CONFIRMATION` (owner: "cập nhật sau") |
| Domain / DNS | `avlogistics.vn` | DNS details pending (owner: "gửi sau") |
| Brand colours | Forest green #04563C, yellow #F5D30A (from the logo) | Confirmed (logo) |

## Sister site: GT Logistics (gtlogistics.vn, ADR 0012, MS-09)

A separate legal entity in the group. Its site is the separate repo `projects/gtlogistics.vn/` (`github.com/Dienvm/gtlogistics.vn`, private; owner 2026-10-31: one folder and repo per company) on 43's shared database and admin (`site = 'gt'`). Owner originals are in `projects/gtlogistics.vn/owner-assets/` (untracked).

| Field | Value | Status |
| --- | --- | --- |
| Brand name | "GT Logistics" | Confirmed (logo, owner 2026-10-31) |
| Legal name | Công ty TNHH Dịch vụ Thương mại Xuất nhập khẩu GT Logistics | Confirmed (owner 2026-10-31) |
| Tax code | 0402341673 | Confirmed (owner 2026-10-31) |
| Legal representative | Nguyễn Đức Thắng | Confirmed (owner 2026-10-31); not published |
| Registered office | 20 Tú Quỳ, Phường Hòa Khánh, TP Đà Nẵng (the same address as AV) | Confirmed (owner 2026-10-31) |
| Company phone / Zalo | 0906 579 119 (Zalo is the same number) | Confirmed (owner `info.txt` and 2026-10-31) |
| Hotline / WhatsApp | 0347 018 779 per the owner's company record, which also lists it as Zalo | `NEEDS CONFIRMATION` (conflicts with "Zalo = 0906 579 119"; not published) |
| Email | gtlogistics.danang@gmail.com | Confirmed (owner `info.txt`) |
| Facebook page | `https://www.facebook.com/people/GT-Logistics-Official/61595684745443/` (Messenger `https://m.me/61595684745443`) | **Confirmed** by the owner, 2026-11-26 |
| Domain | `gtlogistics.vn` | Confirmed (owner 2026-10-31) |
| Routes and retail rate cards | The same as 43 Logistics (shared tables) | Confirmed (owner 2026-10-31) |
| Warehouses | The group's six receiving warehouses, shared by 43, AV and GT: Đà Nẵng, TP.HCM, Hà Nội, Huế, Quảng Bình, Quảng Trị (Cửa Việt). Addresses are in the `offices` setting. GT presents them as the group's receiving points, not its own branches. | Confirmed (owner 2026-11-17) |
| Nationwide receiving | GT accepts goods nationwide: customers in a province without a warehouse send by domestic courier to the nearest warehouse | Confirmed (owner 2026-11-17) |
| Frozen goods (AV and GT) | Accepted where an approved goods rule or an owner-confirmed rate card allows it (approved goods rules: SG, MY, TH; owner-confirmed rate cards: the KR and TW frozen air tabs, and TW takes no seafood or meat) | Confirmed (owner 2026-11-17, "theo quy định hàng hoá hiện tại") |
| US express air transit (GT) | About 5–7 flight days, counted from departure from Vietnam (an estimate, not a guarantee). Owner-approved exception to golden rule 2 for the GT blog post `/kinh-nghiem/gui-hang-di-my-bay-nhanh-5-7-ngay/` only; route pages still take transit from the rate cards | Confirmed (owner in session, 2026-12-03) |
| Duty-inclusive sea freight (GT) | GT offers "bao thuế" (duty and import clearance handled by GT) for sea freight to Singapore and Malaysia; the scope (item types, shipment value) is set in each quote, and item surcharges from the rate tables can still apply | Confirmed (owner in session, 2026-12-03); scope details open |
| Hours | — | `NEEDS CONFIRMATION` |
| Brand colours | Navy #1E3250 (logo); amber #F59E0B accent from the parcel tape in the owner's photos | Navy confirmed (logo); amber is a design choice |

## Brand voice

- **Vietnamese (target):** like a knowledgeable friend in the trade — clear, concrete numbers (price, days, flight days), few adjectives, address the reader as "bạn" in marketing copy and "quý khách" in policies. Avoid superlatives without proof ("tối ưu nhất", "uy tín nhất").
- **English (target):** plain, neutral, short sentences; written for Vietnamese diaspora and foreign recipients — no idioms.
- **Old site voice (for reference):** salesy, many exclamation marks, ALL-CAPS headings, frequent typos.
