
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from .core import DEMO, analyze
from .web import PAGE

PORT = 17740


def handle(method, path, body=b""):
    if method == "GET" and path == "/":
        return 200, "text/html; charset=utf-8", PAGE.encode()
    if method == "GET" and path == "/api/health":
        return 200, "application/json", json.dumps({"ok": True, "agente": "ara1774", "porta": PORT}).encode()
    if method == "GET" and path == "/api/demo":
        return 200, "application/json", json.dumps(analyze(DEMO)).encode()
    if method == "POST" and path == "/api/weigh":
        try:
            data = json.loads(body or b"{}")
        except Exception as exc:
            return 400, "application/json", json.dumps({"ok": False, "error": str(exc)}).encode()
        return 200, "application/json", json.dumps(analyze(data)).encode()
    return 404, "application/json", b'{"ok":false,"error":"not found"}'


class Handler(BaseHTTPRequestHandler):
    def _reply(self, method):
        length = int(self.headers.get("content-length") or 0)
        body = self.rfile.read(length) if length else b""
        status, ctype, payload = handle(method, self.path.split("?")[0], body)
        self.send_response(status)
        self.send_header("content-type", ctype)
        self.send_header("content-length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)

    def do_GET(self):
        self._reply("GET")

    def do_POST(self):
        self._reply("POST")

    def log_message(self, *args):
        pass


def serve():
    print(f"ARA 1774 Fishing Tournament Notebook at http://127.0.0.1:{PORT}")
    HTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
