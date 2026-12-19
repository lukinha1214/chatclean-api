import json
import threading
import unittest
import urllib.request
from http.server import ThreadingHTTPServer

from app import Handler, clean_chat, to_csv

WHATSAPP = """31/12/2026, 21:41 - Maria Silva: Oi, meu email é maria@example.com
31/12/2026, 21:42 - João: Veja https://example.com/oferta
segunda linha da mensagem
01/01/2027, 09:00 - Maria Silva: <Media omitted>
"""

TELEGRAM = json.dumps({"messages": [
    {"type": "service", "text": "joined"},
    {"type": "message", "date": "2027-01-01T10:00:00", "from": "Ana", "text": "Hello world"},
    {"type": "message", "date": "2027-01-01T10:01:00", "from": "Bruno",
     "text": [{"type": "bold", "text": "Clean"}, " data"]},
]})


class CleanChatTests(unittest.TestCase):
    def test_whatsapp_parse_multiline_and_summary(self):
        result = clean_chat(WHATSAPP)
        self.assertEqual(result["source"], "whatsapp")
        self.assertEqual(result["summary"]["message_count"], 3)
        self.assertEqual(result["summary"]["participant_count"], 2)
        self.assertIn("segunda linha", result["messages"][1]["text"])
        self.assertEqual(result["messages"][1]["kind"], "link")
        self.assertEqual(result["messages"][2]["kind"], "media")

    def test_anonymize_removes_name_email(self):
        result = clean_chat(WHATSAPP, anonymize_data=True)
        blob = json.dumps(result, ensure_ascii=False)
        self.assertNotIn("Maria Silva", blob)
        self.assertNotIn("maria@example.com", blob)
        self.assertIn("[email]", blob)

    def test_anonymize_name_mentioned_before_speaking(self):
        text = """31/12/2026, 21:41 - Ana: Maria Silva chega amanhã
31/12/2026, 21:42 - Maria Silva: Chego sim
"""
        blob = json.dumps(clean_chat(text, anonymize_data=True), ensure_ascii=False)
        self.assertNotIn("Maria Silva", blob)
        self.assertNotIn("Ana", blob)

    def test_telegram_parse(self):
        result = clean_chat(TELEGRAM)
        self.assertEqual(result["source"], "telegram")
        self.assertEqual(result["summary"]["message_count"], 2)
        self.assertEqual(result["messages"][1]["text"], "Clean data")

    def test_csv_output(self):
        csv_text = to_csv(clean_chat(WHATSAPP))
        self.assertTrue(csv_text.startswith("timestamp,sender,kind,text"))
        self.assertIn("Maria Silva", csv_text)

    def test_empty_content_rejected(self):
        with self.assertRaises(ValueError):
            clean_chat("   ")

    def test_http_health_and_clean(self):
        server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            base = f"http://127.0.0.1:{server.server_port}"
            with urllib.request.urlopen(base + "/health", timeout=5) as response:
                self.assertEqual(json.load(response)["ok"], True)
            request = urllib.request.Request(
                base + "/clean",
                data=json.dumps({"content": WHATSAPP, "anonymize": True}).encode(),
                headers={"Content-Type": "application/json"},
                method="POST",
            )
            with urllib.request.urlopen(request, timeout=5) as response:
                payload = json.load(response)
            self.assertEqual(payload["summary"]["message_count"], 3)
            self.assertTrue(payload["anonymized"])
        finally:
            server.shutdown()
            server.server_close()


if __name__ == "__main__":
    unittest.main()
