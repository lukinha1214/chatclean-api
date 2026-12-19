# Ready-to-paste copy — free channels only

Drafts only. Do not publish without Lucas approval. Replace `[DEMO_URL]`, `[PRICE]` and metrics on the day. Keep claims honest: pre-revenue and no paying customers unless proven otherwise. Decline every paid extra.

## Core facts to reuse

- Name: ChatClean API
- One-liner: Turn messy WhatsApp and Telegram exports into clean JSON/CSV.
- For: automation builders, support workflows, research pipelines and AI-agent developers.
- Includes: WhatsApp text parser, Telegram JSON parser, multi-line joining, sender/timestamp/message type, counts, link/media markers, top words, optional anonymization of names, emails, phone numbers and Brazilian CPF numbers.
- Status: local MVP, tested; not publicly launched yet; no revenue claimed.
- Privacy line: Process only exports you have the right to use. Demo uses fake data. Do not store raw chats by default.

## Product Hunt

**Name:** ChatClean API

**Tagline (60 chars max):** Clean WhatsApp & Telegram exports into JSON/CSV

**Description (500 chars max):**
ChatClean turns exported WhatsApp text and Telegram JSON into structured data for automation and AI agents. It joins multi-line messages, labels text/link/media, counts participants and messages, and can anonymize names, emails, phone numbers and Brazilian CPF numbers before the data enters your workflow.

**First comment:**
Hi Product Hunt — I built ChatClean because chat exports are useful but messy: date formats change, messages break across lines, and personal identifiers leak into datasets. ChatClean is a small API that returns predictable JSON/CSV and can anonymize identifiers first. The demo uses fake data. I would love feedback from automation and agent builders: which export format breaks your workflow most often?

**Tags:** API, Developer Tools, Artificial Intelligence

## Indie Hackers product page

**Name:** ChatClean API

**Tagline:** WhatsApp and Telegram exports, cleaned for automation

**Description:**
A focused micro-API that converts exported WhatsApp text and Telegram JSON into structured JSON/CSV, with optional anonymization. Built as a boring utility for automation tools, support workflows, research pipelines and AI agents.

## Indie Hackers launch post

**Title:** I built a boring API to clean WhatsApp/Telegram exports — pre-revenue, looking for format feedback

**Body:**
I am testing a small utility called ChatClean. It takes exported WhatsApp text or Telegram JSON and returns structured messages: timestamp, sender, type, counts, link/media markers and top words. It can also anonymize names, emails, phone numbers and Brazilian CPF numbers before the data is used downstream.

Current status, honestly: local MVP, automated tests passing, no revenue and no paying customers yet. I am not looking for hype; I want to know whether automation/agent builders hit this problem often enough to pay for a hosted endpoint instead of writing another parser.

Demo: [DEMO_URL]

Question for builders: where does chat-export cleanup break for you today — date formats, multi-line messages, media placeholders, privacy, or something else?

## RapidAPI listing

**API name:** ChatClean API

**Short description:**
Convert WhatsApp and Telegram chat exports into clean structured JSON/CSV, with optional anonymization for privacy-aware automation and AI-agent workflows.

**Long description:**
ChatClean parses exported WhatsApp text (common Brazilian and US formats) and Telegram JSON. It joins multi-line messages and returns timestamps, senders, message types, participant/message counts, link and media markers, first/last message times and top words. Optional anonymization replaces names and masks emails, phone numbers and Brazilian CPF numbers.

Use it before sending chat data to an LLM, loading it into a spreadsheet/database, building support summaries, or feeding an automation pipeline. Only process exports you have the right to use. The public demo uses fake data.

**Endpoint summary:**
- `GET /health` — service status
- `POST /clean` — send export content and receive structured JSON/CSV

**Suggested plans to test:**
- BASIC: free small quota for format testing
- PRO: US$19/month
- ULTRA: US$49/month
- MEGA: US$149/month

Confirm quotas, rate limits, payout country/method and the 25% marketplace fee before publishing.

## SideProjectors / IndieExit / Sell Micro SaaS asset-sale listing

**Title:** ChatClean API — pre-revenue WhatsApp & Telegram export cleaner for automation/AI agents

**Asking price:** [PRICE] — negotiable only within owner-approved minimum

**Summary:**
ChatClean is a focused micro-API that turns messy WhatsApp text exports and Telegram JSON into clean structured JSON/CSV for automation tools, support workflows, research pipelines and AI agents. It joins multi-line messages, labels text/link/media, summarizes participants and activity, and can anonymize names, emails, phone numbers and Brazilian CPF numbers.

**Status, stated honestly:**
- Working local MVP with automated tests
- Sales/demo page and documentation prepared
- Pre-revenue; no paying customers claimed
- Not publicly launched yet, unless updated here with proof
- Best for a buyer who already has distribution to automation builders, no-code users, support teams or AI-agent developers

**Included in sale:**
- Python source code (standard library only)
- WhatsApp and Telegram parsers
- JSON/CSV output and optional anonymization
- Health endpoint and automated tests
- Static demo/sales page
- English sales copy, usage documentation, pricing notes and launch plan
- Handover notes and short agreed transition support

**Not included unless separately agreed:**
- Revenue, customers or traffic
- Hosted production account or payment account
- Domain/trademark/social accounts
- Ongoing support beyond the agreed transition
- Legal/privacy compliance guarantee

**Why it may fit a buyer:**
Chat data is valuable only after it is predictable and privacy-aware. Raw exports vary by locale, break across lines and leak identifiers. ChatClean packages that cleanup behind one endpoint, ready for a buyer with an audience to launch through free/low-cost channels first.

**Transfer safety:**
Use written agreement and protected payment/escrow where available. Code and rights transfer after payment protection is confirmed. Seller credentials are never included.

## Gumroad product copy, only if packaged as a simple digital product

**Title:** ChatClean — WhatsApp & Telegram Export Cleaner

**Description:**
Turn exported WhatsApp text and Telegram JSON into clean structured data for spreadsheets, automation and AI workflows. ChatClean joins multi-line messages, labels links/media, summarizes participants and can anonymize names, emails, phone numbers and Brazilian CPF numbers.

Includes source package, documentation and examples. This is a developer utility, not a hosted service unless the product page says otherwise on purchase day. Only process exports you have the right to use.

**Price placeholder:** [PRICE]

Before publishing, confirm Gumroad fees, payout minimum, supported payout country and refund terms.

## MCP Registry future copy, only after a real MCP version exists

**Description (100 chars max):** Clean WhatsApp and Telegram exports into structured, anonymized data for agents.

Do not use this until ChatClean has a tested MCP server and a public endpoint/package.

## Show HN fact sheet — do not paste as-is

Current guidance found in research says Show HN text should be written by the person posting, without generated text. Use these facts only to write a personal, plain post on the day:

- What it is: API/demo that cleans WhatsApp/Telegram exports.
- Why built: exports are inconsistent and leak identifiers.
- What to try: fake-data demo, no signup if possible.
- Honest status: MVP, pre-revenue, looking for technical feedback.
- Never ask for upvotes or comments.
