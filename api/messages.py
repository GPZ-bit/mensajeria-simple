"""API de mensajes para Vercel.

Nota: la memoria de una función serverless es temporal. Para un chat de producción,
usa una base de datos (por ejemplo Vercel Postgres, Neon o Supabase).
"""
from http.server import BaseHTTPRequestHandler
import json
import time

messages = []


class handler(BaseHTTPRequestHandler):
    def _json(self, payload, status=200):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        self._json(messages[-100:])

    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        try:
            data = json.loads(self.rfile.read(length) or b"{}")
            name = str(data.get("name", "Anónimo")).strip()[:30] or "Anónimo"
            text = str(data.get("text", "")).strip()[:500]
        except (json.JSONDecodeError, UnicodeDecodeError):
            self._json({"error": "Solicitud inválida"}, 400)
            return
        if not text:
            self._json({"error": "Escribe un mensaje"}, 400)
            return
        messages.append({"name": name, "text": text, "time": time.strftime("%H:%M")})
        self._json({"ok": True}, 201)
