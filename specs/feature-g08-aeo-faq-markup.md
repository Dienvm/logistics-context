---
title: Mark up article and page FAQs for answer engines
type: feature
status: in_implementation
owner_repo: both
roadmap: G-08
priority: must-have
blocked_by_questions: [Q-01, Q-23, Q-31]
updated: 2026-12-09
---

## Feature: Mark up article and page FAQs for answer engines

### Problem Statement

Answer engines (ChatGPT, Claude, Perplexity, Gemini, Google AI Overviews) quote question-and-answer content. The November 2026 GEO prompt panel (`data/geo-panel-runs/2026-11-*`) found the three sites named in 20/52 ChatGPT answers and cited in 19, but in 0/52 Claude answers ("sites=none": not in its search index). A live audit on 2026-12-09 found:

- every published article on 43, AV and GT (108 translations) already ends with a `## Câu hỏi thường gặp` / FAQ section (one `###` per question), as the `tools/seo-writer` guide prescribes, but none of it was marked up;
- no site had page FAQs on home, hubs, calculator, contact or the prohibited-goods page. Home and the hubs could render them, only home emitted `FAQPage`, and the calculator, contact and goods pages could not render them at all.

Roadmap row: G-08 (`docs/context/10-roadmap.md`). Extends ADR 0011 (GEO) Decision 4 (quotable, structured answers).

### Proposed Solution

- Article pages emit `FAQPage` from the article's own FAQ section, read from the rendered markdown so the markup mirrors the visible text.
- Home, both hubs, the calculator, contact and goods pages show their published page FAQs (`faqs.page_id`) and emit `FAQPage` from the same rows.
- Each site gets its own page FAQ copy (VI and EN), written from Confirmed facts only and loaded with `pnpm db:site-copy <site> --page-faqs`.

### Acceptance Criteria

- [ ] AC-01: Given a published article whose body has a `#`/`##` heading "Câu hỏi thường gặp", "Hỏi đáp", "Frequently asked questions" or "FAQ(s)", when the article renders, then the page has one `FAQPage` whose questions are the section's `###` headings and whose answers are the text under each, in order. The last question keeps only its first block, so the closing call to action is excluded.
- [ ] AC-02: Given an article without that section, then no `FAQPage` is emitted.
- [ ] AC-03: Given published page FAQs on home, `hub-outbound`, `hub-inbound`, `calculator`, `contact` or `goods`, then the page shows them as native `<details>` and emits one `FAQPage` with the same rows; without rows, neither renders.
- [ ] AC-04: `db:site-copy <43l|av|gt> --page-faqs` dry-runs by default. `--apply` backs up first. An identical set is left alone; a set staff edited in the admin is skipped unless `--force`; a route named in a page's `routes` that is not active with a published page fails the run before any write. The `copyText` guard rejects prices and transit days.
- [ ] AC-05: The page FAQ copy holds no price, transit time, address, phone number, 24/7, insurance or delivery claim, and states opening hours only where `01-business.md` confirms them (43). AV and GT are worded apart from 43 (G-07).
- [ ] AC-06: No new client JS on public pages; lint, typecheck, boundaries, i18n and build pass on 43 and GT.

### Scope

**In scope:** the extractor, `PageFaq` / `PageFaqJsonLd` / `FaqJsonLd`, the loader flag, the three sites' page FAQ copy, the GT port, the doc updates.

**Out of scope:**

- rewriting article bodies (their FAQ and "Tóm tắt nhanh" sections already exist);
- `Organization` `alternateName` / `legalName` / `taxID` (wait for Q-01, Q-23, Q-31);
- the inbound routes' drop-off process (owner facts missing);
- `speakable` (Google limits it to news publishers);
- off-site work (G-01, G-02) and search-engine submissions (owner steps in the roadmap row).

### Affected Areas

| Repo | Layer | File / Path |
|------|-------|-------------|
| app | domain | `modules/content/domain/markdown-faq.ts` |
| app | application | `modules/content/application/markdown-faqs.ts` |
| app | ui | `modules/content/ui/page-faq.tsx`, `home/home-faq.tsx`, `calculator/calculator-page.tsx`, `goods/goods-page.tsx`, `info/contact-page.tsx` |
| app | seo | `modules/seo/ui/faq-json-ld.tsx` (replaces `home-faq-json-ld.tsx`) |
| app | pages | `app/[locale]/(site)/page.tsx`, `[slug]/{hub,calculator,goods,info}-view.tsx`, `[slug]/[post]/page.tsx` |
| app | script | `scripts/site-copy.ts`, `scripts/site-copy/{page-faqs,faqs,seo}.ts` |
| app | data | `data/seed/sites/{43l,av}/copy-page-faqs.json` (43 repo), `data/seed/sites/gt/copy-page-faqs.json` (GT repo) |
| context | docs | `docs/context/05-seo-and-tracking.md`, `10-roadmap.md`, `AGENTS.md` §7, `tools/seo-writer/knowledge/10-huong-dan-seo-geo.md` |

### Golden-rule checks

- Rules 1–2: page FAQ copy uses Confirmed facts only; prices and transit stay in the rate tables (guarded by `copyText`).
- Rule 4: `FAQPage` only where the questions are visible on the page.
- Rule 8: server-rendered `<details>`, no client JS.
- Rule 10: the existing `FaqList` (native disclosure, 44 px summary target).

### Dependencies & Risks

- Depends on: G-04 (entity graph), A-05 (page FAQs), G-07 (`db:site-copy --faqs`).
- Blocked by questions: Q-01, Q-23, Q-31 for the entity disambiguation only; nothing in this spec waits on them.
- Risk: an article whose last FAQ answer has two paragraphs loses the second in the markup (still visible text, so still valid).
- Risk: a route deactivated later leaves a stale country name in a page FAQ; re-running the loader fails on it, which flags the copy to update.

### Manual Verification Plan

- Extractor over all published translations (read-only): every one yields 4–7 questions (642 total, 2026-12-09).
- Local production server: `/kinh-nghiem/cach-doc-bang-gia-gui-hang-quoc-te/` and `/en/guides/how-to-calculate-volumetric-weight/` emit `BlogPosting` + `FAQPage`.
- Dry runs of `db:site-copy 43l|av|gt --page-faqs`: 6 pages each, validated and rolled back.
- After deploy and `--apply`: home, `/dich-vu/`, `/nhap-hang/`, `/tinh-cuoc/`, `/lien-he/`, `/hang-cam-gui/` (and `/en/` twins) on the three sites show the FAQ section and one `FAQPage` each; validate one page per type with the Rich Results Test.
- Validation commands: `pnpm lint`, `typecheck`, `check:boundaries`, `tokens:check`, `i18n:check`, `build`. Lighthouse and axe deferred (owner's phase-1 rule).

### Related

- ADR 0011 (GEO), `docs/context/05-seo-and-tracking.md` "AI assistants (GEO)"
- `specs/feature-g07-sister-site-dedup.md`
- App PRs: 43logistics.vn #123, gtlogistics.vn #27
