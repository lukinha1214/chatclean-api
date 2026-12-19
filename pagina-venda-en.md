# ChatClean API — sales page draft

> Draft only. Not published. Pricing and claims must be checked again before launch.

## Headline

Turn messy WhatsApp and Telegram exports into clean data your automation can use.

## Subheadline

One API call returns structured messages, participant counts, timestamps, links, media markers, top words, and optional anonymization. Built for automation builders, support teams, researchers, and AI agents that need chat data without manual cleanup.

## The problem

Chat exports are painful to work with. Dates change by country. Messages break across lines. Names, emails, and phone numbers leak into datasets. Every automation project ends up rebuilding the same parser.

ChatClean does that boring job once, behind one endpoint.

## What you get

- WhatsApp text export parsing, Brazilian and US date formats
- Telegram JSON export parsing
- Multi-line message joining
- JSON output for software and agents
- CSV output for spreadsheets and audits
- Message, participant, link, and media counts
- First/last timestamp and top-word summary
- Optional anonymization of names, emails, phone numbers, and Brazilian CPF numbers
- Simple health endpoint for monitoring

## Example

Request:

```json
{
  "source": "whatsapp",
  "anonymize": true,
  "content": "31/12/2026, 21:41 - Maria: hello"
}
```

Response:

```json
{
  "ok": true,
  "source": "whatsapp",
  "anonymized": true,
  "summary": {
    "message_count": 1,
    "participant_count": 1
  },
  "messages": [
    {
      "timestamp": "2026-12-31T21:41:00",
      "sender": "Person 1 (73ba96)",
      "text": "hello",
      "kind": "text"
    }
  ]
}
```

## Suggested launch pricing to test

- Starter: US$19/month — 1,000 cleanups/month
- Builder: US$49/month — 10,000 cleanups/month
- Team: US$149/month — 100,000 cleanups/month
- One-time credit packs for buyers who dislike subscriptions

These are test prices, not a revenue promise. The January goal is to learn whether strangers pay, not to assume they will.

## Privacy promise to design around

Only process exports you have the right to use. Anonymize by default when sharing data with agents or teammates. The hosted version should avoid storing raw chat content unless the customer explicitly enables storage.

## FAQ

**Does it read my WhatsApp account?**
No. It processes an export file the customer provides.

**Does it work with AI agents?**
Yes. The JSON response is designed for software, automation tools, and agents.

**Can I export to a spreadsheet?**
Yes. Add `?format=csv` to the cleanup endpoint.

**Is this live today?**
This page is a draft for a local MVP. Launch requires hosting, billing, API keys, privacy review, and owner approval.
