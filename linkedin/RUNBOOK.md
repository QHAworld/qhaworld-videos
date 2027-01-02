# Daily LinkedIn post (Zakir Hussain, ACCA, SOCPA, APFA)
Owner request 2026-12-16: ONE professional post every day on LinkedIn, published between 19:00 and 21:00 Asia/Riyadh (+03:00), "just for information and knowledge, not for money".
Subject: ACCA knowledge and practical accounting / finance / audit / tax knowledge ONLY. Nothing else.

## Owner's rules (2026-12-16)
- Everything professional. Only ACCA-related technical knowledge and how it is used in practice.
- NO worked numerical examples (owner: "no need for example").
- The picture must be professional: use `card_template.html` via `make_card.py` (photo on top, navy panel, gold numbers, name in the footer). Do not change the design.
- On the picture write ONLY: the standard or area as the small gold kicker (e.g. "IAS 16", "ISA 320", "Internal Controls"), the title, and 3-6 short points.
  Do NOT write: "ACCA practical knowledge", paper names (FR, SBR, AA, AAA, TX, FM, PM...), taglines like "From the exam room to the month-end close", examples, numbers tables, emojis.
- No selling, no prices, no services, no links, no calls to hire or DM, no mention of the YouTube/TikTok channels, no politics or religion.

## Post text (LinkedIn caption), about 900-1400 characters, English
1. First line: "<Standard>: <Title>" (e.g. "IAS 16: Property, Plant and Equipment").
2. 1-2 sentences: why the topic matters in real work.
3. The core points (numbered or bullets), each with a short plain explanation.
4. "Common issues in practice:" 3-4 bullets (•).
5. One practical habit or tip ("A good habit: ...").
6. Optional: one neutral discussion question.
7. 5-6 hashtags: always #ACCA first, then the standard (e.g. #IAS16) and 3-4 of #FinancialReporting #Accounting #IFRS #Audit #Tax #InternalControls #CorporateFinance #ManagementAccounting.
Facts must be correct under the CURRENT standards (IFRS/IAS, ISA). If unsure about a detail, leave it out. No examples with numbers.

## Picture
- Write `posts/<YYYY-MM-DD>-<slug>.json`: {"kicker", "title" (use <br> for a line break, 2 lines max, ~24 letters per line), "points" (3-6, each under ~55 letters), "photo": one of `photos/*.png`}.
  Use a different photo from the previous 3 posts (see posts/*.json). Optional "size" (title font, default 68; use 60 for long titles).
- `python3 make_card.py posts/<file>.json` (needs `pip install --break-system-packages -q playwright`; chromium is pre-installed). It prints where the points end: must be < 1180.
- LOOK at the PNG before posting: nothing cut off, no overlap with the footer, title fits.

## Publish
- Buffer org 6b0b061041bf8785cd4a4f9a, LinkedIn channel 6b219cddb77058c040d791b6 (profile).
- `list_posts` with a dueAt filter (the status filter has returned nothing before): if a LinkedIn post is already scheduled or sent for today's 19:00-21:00 window, make nothing.
  Count all scheduled posts in the org: Buffer allows at most 10; if 10 are scheduled, make nothing and report it.
- Push the PNG and JSON to this branch (`linkedin-posts`), check the raw.githubusercontent.com link returns 200, Buffer `upload_asset` with that url (the direct PUT upload host is blocked from the cloud), then `create_post` on the LinkedIn channel:
  schedulingType automatic, mode customScheduled, dueAt today between 19:00 and 20:45 +03:00 (any quarter hour; must be in the future), the caption, the image with altText.
  Confirm status "scheduled". Never shareNow. Never touch other channels' posts.
- Add "buffer_post" and "due" to the post JSON, move the topic to Used in TOPICS.md, commit, push.

## Done
- 2026-12-16 IFRS 15 Revenue (made by hand with the owner, 19:30).
- 2026-12-17 ISA 320 Materiality (auto, 19:45, Buffer 6b23c9a7db27d2eb87f740e9, photo audit.png).
- 2026-12-18 IAS 16 Property, Plant and Equipment (auto, 19:45, Buffer 6b251b2f18f908a548cddc28, photo ledger.png).
- 2026-12-22 Bank Reconciliation (auto, 20:55 - run fired at 20:43 so the quarter-hour slots had passed; Buffer 6b2ab6fdfa9d6c9e0496d3d4, photo office.png).
- 2026-12-23 IFRS 16 Leases (lessee) (auto, 19:30, Buffer 6b2bb2b8b55a186b85667d12, photo charts.png).
- 2026-12-24 Internal Controls: Segregation of Duties in Purchases and Payments (auto, 19:45, Buffer 6b2d042ca67e7d5caa8c38aa, photo desk.png).
- 2026-12-25 IAS 2 Inventories: Cost and Net Realisable Value (auto, 19:30, Buffer 6b2e55b02b0a871074c9947d, photo topdown.png).
- 2026-12-26 Accruals and Prepayments (auto, 19:45, Buffer 6b2fa7381190b2fe8400d677, photo coins.png).
- 2026-12-27 IAS 12 Income Taxes: Current and Deferred (auto, 19:45, Buffer 6b30f8aee1a66c0620b99cb3, photo meeting.png).
- 2026-12-28 IAS 37 Provisions, Contingent Liabilities and Contingent Assets (auto, 19:45, Buffer 6b324a27db0813d082cb7bc0, photo desk2.png).
- 2026-12-29 Month-End Close: The Key Steps (auto, 19:45, Buffer 6b339ba90b119a85eac61dde, photo office.png).
- 2026-12-30 IAS 36 Impairment of Assets (auto, 19:45, Buffer 6b34ed34897ea29066763862, photo charts.png).
- 2026-12-31 Working Capital: Managing the Cash Conversion Cycle (auto, 19:45, Buffer 6b363eb4897ea290660884c7, photo topdown.png).
- 2027-01-01 IFRS 9 Expected Credit Losses on Trade Receivables (auto, 19:45, Buffer 6b379033392b2fb2d3a81938, photo ledger.png).
- 2027-01-02 ISA 315 (Revised 2019) Identifying and Assessing the Risks of Material Misstatement (auto, 19:45, Buffer 6b38e1be7dc5efb273c5a858, photo audit.png).
