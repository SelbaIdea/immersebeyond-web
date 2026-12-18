#!/usr/bin/env python3
"""Vista previa local de la web, con URLs limpias (/espana -> espana.html).

Uso (desde la carpeta del proyecto):
    python3 tools/serve.py
y abre http://localhost:8000 en el navegador. Ctrl+C para parar.
"""
import http.server
import os
import socketserver
import sys
import webbrowser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8000


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=str(ROOT), **kw)

    def send_head(self):
        path = self.path.split("?", 1)[0].split("#", 1)[0]
        local = ROOT / path.lstrip("/")
        if path != "/" and not local.exists() and (ROOT / (path.strip("/") + ".html")).exists():
            self.path = "/" + path.strip("/") + ".html"
        elif path != "/" and not local.exists():
            self.path = "/404.html"
            f = super().send_head()
            return f
        return super().send_head()


os.chdir(ROOT)
socketserver.TCPServer.allow_reuse_address = True
with socketserver.TCPServer(("127.0.0.1", PORT), Handler) as httpd:
    url = f"http://localhost:{PORT}"
    print(f"Vista previa en {url}  (Ctrl+C para parar)")
    try:
        webbrowser.open(url)
    except Exception:
        pass
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nServidor parado.")
