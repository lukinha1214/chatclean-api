# ChatClean API

Preview documentation. The hosted API, accounts and billing are not live yet.

## What it does

ChatClean turns a WhatsApp text export or Telegram JSON export into structured messages for automation tools, spreadsheets and AI agents.

It does **not** log into WhatsApp or Telegram. Customers submit an export they already have the right to process.

## Endpoints

### `GET /health`

Returns service status and version.

### `GET /openapi.json`

Returns the OpenAPI description.

### `POST /clean`

Request:

```json
{
  "source": "auto",
  "anonymize": true,
  "content": "31/12/2026, 21:41 - Maria: hello"
}
```

Fields:

- `source`: `auto`, `whatsapp` or `telegram`
- `anonymize`: when true, replaces sender names and common identifiers such as email, phone and Brazilian CPF
- `content`: raw export text, or Telegram JSON encoded as a string

Response includes `summary` and `messages[]` with `timestamp`, `sender`, `text` and `kind`.

### `POST /clean?format=csv`

Same request, CSV response with `timestamp,sender,kind,text`.

## Limits and safety

- Maximum request body: 5 MB
- Optional API key: set `CHATCLEAN_API_KEY`; clients send `X-API-Key`
- No database in this preview; processing happens in memory
- Use anonymization before sending chat data to agents or teammates
- Only process conversations you have the right to use

## Local run

```bash
python3 app.py serve --port 8765
curl http://127.0.0.1:8765/health
```
