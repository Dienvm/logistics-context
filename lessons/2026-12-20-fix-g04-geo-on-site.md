---
title: Keep route facts in context
date: 2026-12-20
trigger: fix-implement
categories: [SPEC_AMBIGUITY]
related_spec: specs/feature-g04-geo-on-site.md
status: open
---

# Keep route facts in context

G-04 AC-09 paired several prices with one transit range. On the Singapore route a reader could attribute an air estimate to sea freight. The minimum price also lost its weight band in the summary.

The pricing module now retains the winning row, reuses the table label for summaries and FAQs, and limits aggregate transit to single-method routes.

## Follow-up

After deployment, verify both Singapore directions in both languages. Compare the summary, FAQ, Offer eligibleQuantity and source rows. Check the mobile hero and confirm that no assistant answer assigns air transit to sea or quotes bulk pricing for a small parcel. Track branded and generic citations separately.
