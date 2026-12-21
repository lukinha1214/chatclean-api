#!/usr/bin/env python3
"""ChatClean API — local MVP.

Turns exported WhatsApp text or Telegram JSON into clean, structured data
that automation tools and AI agents can use. Standard library only.
No data leaves the machine in this local version.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import os
from pathlib import Path
import re
import sys
from collections import Counter
from dataclasses import asdict, dataclass
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any
from urllib.parse import parse_qs, urlparse

VERSION = "0.2.0"
MAX_BODY = 5 * 1024 * 1024  # 5 MB local safety limit

# WhatsApp exports commonly look like one of these:
# 12/31/26, 9:41 PM - Maria: hello
# 31/12/2026, 21:41 - Maria: hello
# [31/12/2026, 21:41:05] Maria: hello
WHATSAPP_PATTERNS = [
    re.compile(
        r"^\[?(?P<date>\d{1,2}/\d{1,2}/\d{2,4}),\s*"
        r"(?P<time>\d{1,2}:\d{2}(?::\d{2})?\s*(?:AM|PM|am|pm)?)\]?\s*-\s*"
        r"(?P<sender>[^:\n]{1,120}):\s?(?P<text>.*)$"
    ),
    re.compile(
        r"^\[(?P<date>\d{1,2}/\d{1,2}/\d{2,4}),\s*"
        r"(?P<time>\d{1,2}:\d{2}(?::\d{2})?\s*(?:AM|PM|am|pm)?)\]\s*"
        r"(?P<sender>[^:\n]{1,120}):\s?(?P<text>.*)$"
    ),
]

EMAIL_RE = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")
PHONE_RE = re.compile(r"(?<!\d)(?:\+?\d[\d\s().-]{7,}\d)(?!\d)")
URL_RE = re.compile(r"https?://[^\s]+", re.IGNORECASE)
CPF_RE = re.compile(r"\b\d{3}\.?\d{3}\.?\d{3}-?\d{2}\b")


@dataclass
class Message:
    timestamp: str | None
    sender: str
    text: str
    kind: str = "text"


def _parse_timestamp(date: str, time: str) -> str | None:
    raw = f"{date} {time.strip().upper()}"
    formats = [
        "%d/%m/%Y %H:%M:%S", "%d/%m/%Y %H:%M",
        "%d/%m/%y %H:%M:%S", "%d/%m/%y %H:%M",
        "%m/%d/%Y %I:%M:%S %p", "%m/%d/%Y %I:%M %p",
        "%m/%d/%y %I:%M:%S %p", "%m/%d/%y %I:%M %p",
        "%d/%m/%Y %I:%M:%S %p", "%d/%m/%Y %I:%M %p",
    ]
    for fmt in formats:
        try:
            return datetime.strptime(raw, fmt).isoformat()
        except ValueError:
            continue
    return None


def _kind(text: str) -> str:
    low = text.strip().lower()
    if low in {"<media omitted>", "mídia omitida", "midia omitida", "image omitted", "imagem omitida"}:
        return "media"
    if URL_RE.search(text):
        return "link"
    return "text"


def parse_whatsapp(text: str) -> list[Message]:
    messages: list[Message] = []
    for line in text.replace("\r\n", "\n").replace("\r", "\n").split("\n"):
        matched = None
        for pattern in WHATSAPP_PATTERNS:
            matched = pattern.match(line)
            if matched:
                break
        if matched:
            body = matched.group("text").strip()
            messages.append(Message(
                timestamp=_parse_timestamp(matched.group("date"), matched.group("time")),
                sender=matched.group("sender").strip(),
                text=body,
                kind=_kind(body),
            ))
        elif messages and line.strip():
            # Continuation of a multi-line message.
            messages[-1].text = (messages[-1].text + "\n" + line).strip()
            messages[-1].kind = _kind(messages[-1].text)
    return messages


def _telegram_text(value: Any) -> str:
    if isinstance(value, str):
        return value
    if isinstance(value, list):
        parts: list[str] = []
        for item in value:
            if isinstance(item, str):
                parts.append(item)
            elif isinstance(item, dict):
                parts.append(str(item.get("text", "")))
        return "".join(parts)
    return ""


def parse_telegram(payload: dict[str, Any]) -> list[Message]:
    raw_messages = payload.get("messages", [])
    if not isinstance(raw_messages, list):
        raise ValueError("Telegram JSON must contain a 'messages' list")
    out: list[Message] = []
    for item in raw_messages:
        if not isinstance(item, dict) or item.get("type") not in (None, "message"):
            continue
        body = _telegram_text(item.get("text", "")).strip()
        if not body and not item.get("photo") and not item.get("file"):
            continue
        if not body:
            body = "<media omitted>"
        out.append(Message(
            timestamp=str(item.get("date")) if item.get("date") else None,
            sender=str(item.get("from") or item.get("actor") or "Unknown"),
            text=body,
            kind=_kind(body),
        ))
    return out


def anonymize(messages: list[Message]) -> list[Message]:
    """Replace names and common personal identifiers with stable labels."""
    labels: dict[str, str] = {}

    def label(name: str) -> str:
        if name not in labels:
            digest = hashlib.sha256(name.encode("utf-8")).hexdigest()[:6]
            labels[name] = f"Person {len(labels) + 1} ({digest})"
        return labels[name]

    # Pre-collect every sender so a name mentioned before that person speaks
    # is anonymized too, not only names already seen.
    for msg in messages:
        label(msg.sender)
    cleaned: list[Message] = []
    for msg in messages:
        text = EMAIL_RE.sub("[email]", msg.text)
        text = CPF_RE.sub("[document]", text)
        text = PHONE_RE.sub("[phone]", text)
        for original in sorted(labels, key=len, reverse=True):
            text = text.replace(original, labels[original])
        cleaned.append(Message(msg.timestamp, labels[msg.sender], text, msg.kind))
    return cleaned


def summarize(messages: list[Message]) -> dict[str, Any]:
    senders = Counter(m.sender for m in messages)
    kinds = Counter(m.kind for m in messages)
    words = Counter()
    for msg in messages:
        for word in re.findall(r"[A-Za-zÀ-ÿ]{4,}", msg.text.lower()):
            words[word] += 1
    timestamps = sorted(m.timestamp for m in messages if m.timestamp)
    return {
        "message_count": len(messages),
        "participant_count": len(senders),
        "messages_by_sender": dict(senders.most_common()),
        "messages_by_kind": dict(kinds),
        "first_message_at": timestamps[0] if timestamps else None,
        "last_message_at": timestamps[-1] if timestamps else None,
        "top_words": [{"word": w, "count": c} for w, c in words.most_common(20)],
    }


def clean_chat(content: str, source: str = "auto", anonymize_data: bool = False) -> dict[str, Any]:
    content = content.strip()
    if not content:
        raise ValueError("content is empty")
    detected = source
    if source == "auto":
        detected = "telegram" if content.startswith("{") else "whatsapp"
    if detected == "telegram":
        try:
            payload = json.loads(content)
        except json.JSONDecodeError as exc:
            raise ValueError(f"invalid Telegram JSON: {exc.msg}") from exc
        if not isinstance(payload, dict):
            raise ValueError("Telegram JSON must be an object")
        messages = parse_telegram(payload)
    elif detected == "whatsapp":
        messages = parse_whatsapp(content)
    else:
        raise ValueError("source must be auto, whatsapp, or telegram")
    if not messages:
        raise ValueError("no messages found; check the export format")
    if anonymize_data:
        messages = anonymize(messages)
    return {
        "ok": True,
        "version": VERSION,
        "source": detected,
        "anonymized": anonymize_data,
        "summary": summarize(messages),
        "messages": [asdict(m) for m in messages],
    }


def to_csv(result: dict[str, Any]) -> str:
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=["timestamp", "sender", "kind", "text"])
    writer.writeheader()
    writer.writerows(result["messages"])
    return buffer.getvalue()


class Handler(BaseHTTPRequestHandler):
    server_version = f"ChatClean/{VERSION}"

    def log_message(self, fmt: str, *args: Any) -> None:
        sys.stderr.write("%s - %s\n" % (self.address_string(), fmt % args))

    def _send(self, status: int, body: bytes, content_type: str) -> None:
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def _json(self, status: int, payload: dict[str, Any]) -> None:
        self._send(status, json.dumps(payload, ensure_ascii=False).encode(), "application/json; charset=utf-8")

    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        if parsed.path == "/health":
            self._json(200, {"ok": True, "service": "chatclean", "version": VERSION})
        elif parsed.path == "/openapi.json":
            page = Path(__file__).with_name("openapi.json")
            if page.exists():
                self._send(200, page.read_bytes(), "application/json; charset=utf-8")
            else:
                self._json(404, {"ok": False, "error": "not found"})
        elif parsed.path in {"/llms.txt", "/robots.txt", "/sitemap.xml"}:
            filename = parsed.path.lstrip("/")
            content_types = {
                "llms.txt": "text/plain; charset=utf-8",
                "robots.txt": "text/plain; charset=utf-8",
                "sitemap.xml": "application/xml; charset=utf-8",
            }
            page = Path(__file__).with_name(filename)
            if page.exists():
                self._send(200, page.read_bytes(), content_types[filename])
            else:
                self._json(404, {"ok": False, "error": "not found"})
        elif parsed.path in {"/", "/terms", "/privacy"}:
            filename = {"/": "index.html", "/terms": "terms.html", "/privacy": "privacy.html"}[parsed.path]
            page = Path(__file__).with_name(filename)
            if page.exists():
                self._send(200, page.read_bytes(), "text/html; charset=utf-8")
            else:
                self._json(200, {
                    "service": "ChatClean API",
                    "version": VERSION,
                    "endpoints": ["GET /health", "POST /clean", "POST /clean?format=csv"],
                    "example": {"source": "whatsapp", "anonymize": True, "content": "31/12/2026, 21:41 - Maria: hello"},
                })
        else:
            self._json(404, {"ok": False, "error": "not found"})

    def do_POST(self) -> None:
        parsed = urlparse(self.path)
        if parsed.path != "/clean":
            self._json(404, {"ok": False, "error": "not found"})
            return
        expected_key = os.environ.get("CHATCLEAN_API_KEY", "")
        if expected_key and self.headers.get("X-API-Key", "") != expected_key:
            self._json(401, {"ok": False, "error": "missing or invalid API key"})
            return
        length = int(self.headers.get("Content-Length", "0") or 0)
        if length <= 0 or length > MAX_BODY:
            self._json(413, {"ok": False, "error": "body must be between 1 byte and 5 MB"})
            return
        raw = self.rfile.read(length)
        try:
            payload = json.loads(raw.decode("utf-8"))
            result = clean_chat(
                str(payload.get("content", "")),
                str(payload.get("source", "auto")),
                bool(payload.get("anonymize", False)),
            )
        except (UnicodeDecodeError, json.JSONDecodeError, ValueError) as exc:
            self._json(400, {"ok": False, "error": str(exc)})
            return
        output_format = parse_qs(parsed.query).get("format", ["json"])[0].lower()
        if output_format == "csv":
            self._send(200, to_csv(result).encode(), "text/csv; charset=utf-8")
        elif output_format == "json":
            self._json(200, result)
        else:
            self._json(400, {"ok": False, "error": "format must be json or csv"})


def main() -> int:
    parser = argparse.ArgumentParser(description="ChatClean API local MVP")
    sub = parser.add_subparsers(dest="command", required=True)

    serve = sub.add_parser("serve", help="run the local API")
    serve.add_argument("--host", default=os.environ.get("HOST", "127.0.0.1"))
    serve.add_argument("--port", type=int, default=int(os.environ.get("PORT", "8765")))

    clean = sub.add_parser("clean", help="clean a chat export file")
    clean.add_argument("file")
    clean.add_argument("--source", choices=["auto", "whatsapp", "telegram"], default="auto")
    clean.add_argument("--anonymize", action="store_true")
    clean.add_argument("--format", choices=["json", "csv"], default="json")

    args = parser.parse_args()
    if args.command == "serve":
        server = ThreadingHTTPServer((args.host, args.port), Handler)
        print(f"ChatClean {VERSION} listening on http://{args.host}:{args.port}")
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            return 0
    else:
        with open(args.file, encoding="utf-8") as handle:
            result = clean_chat(handle.read(), args.source, args.anonymize)
        print(to_csv(result) if args.format == "csv" else json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
