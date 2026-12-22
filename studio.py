"""Local studio: run `python3 studio.py`, edit in the browser, then git push."""
import json, os, webbrowser
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PORT = 8000
HOSTS = {f"localhost:{PORT}", f"127.0.0.1:{PORT}"}

def read(name):
    path = ROOT / name
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else []

def write(name, rows):
    tmp = ROOT / (name + ".tmp")
    tmp.write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    os.replace(tmp, ROOT / name)

class Handler(SimpleHTTPRequestHandler):
    def reply(self, code, data=None):
        body = json.dumps(data).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.headers.get("Host") not in HOSTS:
            return self.reply(403)
        if self.path == "/api/songs":
            return self.reply(200, read("songs.json") + read("drafts.json"))
        super().do_GET()

    def do_PUT(self):
        if (self.headers.get("Host") not in HOSTS or self.path != "/api/songs"
                or self.headers.get("Content-Type") != "application/json"):
            return self.reply(403)
        rows = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        write("drafts.json", [r for r in rows if not r.get("published")])
        write("songs.json", [r for r in rows if r.get("published")])
        self.reply(200, {"ok": True})

if __name__ == "__main__":
    server = ThreadingHTTPServer(("127.0.0.1", PORT), partial(Handler, directory=str(ROOT)))
    print(f"Studio: http://localhost:{PORT}  (Ctrl+C to stop)")
    webbrowser.open(f"http://localhost:{PORT}")
    server.serve_forever()
