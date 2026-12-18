"""server.py — local-only HTTP server on 127.0.0.1 (stdlib)."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from . import core
from .web import page


def health():
    return {"ok": True, "agente": core.AGENT, "porta": core.PORT}


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def _json(self, code, value):
        body = json.dumps(value, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        path = self.path.split("?")[0]
        if path == "/":
            body = page().encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        elif path == "/api/health":
            self._json(200, health())
        elif path == "/api/demo":
            self._json(200, {"input": core.DEMO, "plan": core.demo_plan()})
        else:
            self._json(404, {"error": "not found"})

    def do_POST(self):
        if self.path.split("?")[0] != "/api/plan":
            self._json(404, {"error": "not found"})
            return
        length = int(self.headers.get("Content-Length") or 0)
        try:
            data = json.loads(self.rfile.read(length) or b"{}")
            self._json(200, core.plan(data))
        except Exception as exc:  # honest 400 with the reason
            self._json(400, {"error": str(exc)})


def serve():
    server = ThreadingHTTPServer(("127.0.0.1", core.PORT), Handler)
    print("ARA %d %s — http://127.0.0.1:%d" % (core.NUM, core.NAME, core.PORT))
    server.serve_forever()
