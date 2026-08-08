"""Servidor local mínimo para una sala de mensajería."""
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from urllib.parse import urlparse
import json
import os
import time

ROOT = Path(__file__).parent
messages = []


class ChatHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def _json(self, payload, status=200):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if urlparse(self.path).path == "/api/messages":
            self._json(messages[-100:])
            return
        super().do_GET()

    def do_POST(self):
        if urlparse(self.path).path != "/api/messages":
            self.send_error(404)
            return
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


if __name__ == "__main__":
    # 0.0.0.0 permite que otros dispositivos conectados a la misma red accedan.
    # Usa PORT si una plataforma de hosting asigna un puerto automáticamente.
    address = ("0.0.0.0", int(os.environ.get("PORT", "8000")))
    print(f"Chat disponible en http://localhost:{address[1]}")
    print("Para la red local, usa la dirección IPv4 de este equipo y el mismo puerto.")
    ThreadingHTTPServer(address, ChatHandler).serve_forever()
