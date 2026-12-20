#!/usr/bin/env python3
"""ER 圖速寫：只用 Python 標準函式庫的靜態網站伺服器，只提供 public/ 目錄。

用法：HOST=0.0.0.0 PORT=18437 python3 scripts/serve.py [根目錄]
"""
import http.server
import os
import sys
from functools import partial
from pathlib import Path

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "public").resolve()
HOST = os.environ.get("HOST", "0.0.0.0")
PORT = int(os.environ.get("PORT", "18437"))


class Handler(http.server.SimpleHTTPRequestHandler):
    server_version = "ERSketch"
    sys_version = ""
    extensions_map = {
        **http.server.SimpleHTTPRequestHandler.extensions_map,
        ".html": "text/html; charset=utf-8",
        ".js": "text/javascript; charset=utf-8",
        ".mjs": "text/javascript; charset=utf-8",
        ".css": "text/css; charset=utf-8",
        ".json": "application/json; charset=utf-8",
        ".txt": "text/plain; charset=utf-8",
        ".svg": "image/svg+xml",
        ".webmanifest": "application/manifest+json",
    }

    def end_headers(self):
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "no-referrer")
        path = self.path.split("?", 1)[0]
        is_html = path.endswith("/") or path.endswith(".html")
        self.send_header("Cache-Control", "no-cache" if is_html else "public, max-age=3600")
        super().end_headers()

    def list_directory(self, path):
        # 不提供目錄清單
        self.send_error(404, "Not found")
        return None

    def _method_not_allowed(self):
        self.send_response(405)
        self.send_header("Allow", "GET, HEAD")
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", "18")
        self.end_headers()
        self.wfile.write(b"Method Not Allowed")

    do_POST = do_PUT = do_DELETE = do_PATCH = do_OPTIONS = _method_not_allowed


def main():
    if not (ROOT / "index.html").is_file():
        sys.exit(f"找不到 {ROOT / 'index.html'}")
    handler = partial(Handler, directory=str(ROOT))
    with http.server.ThreadingHTTPServer((HOST, PORT), handler) as httpd:
        print(f"ER 圖速寫：http://{HOST}:{PORT}/ （根目錄 {ROOT}）", flush=True)
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
