"""Localhost-only read-only demonstration. No credentials or cloud calls."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs,urlsplit
from .guard import compile_corpus
from .pipeline import run_case
from .retrieve import demo

def serve(root,audit_dir,manifest,port):
    class Handler(BaseHTTPRequestHandler):
        def send(self,data,status=200,html=False):
            b=data.encode("utf-8") if html else json.dumps(data,ensure_ascii=False).encode()
            self.send_response(status)
            self.send_header("Content-Type","text/html; charset=utf-8" if html else "application/json; charset=utf-8")
            self.send_header("Content-Length",str(len(b)))
            self.send_header("Cache-Control","no-store")
            self.send_header("X-Content-Type-Options","nosniff")
            self.send_header("Content-Security-Policy","default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; connect-src 'self'; base-uri 'none'; frame-ancestors 'none'")
            self.end_headers();self.wfile.write(b)
        def do_GET(self):
            u=urlsplit(self.path);p=parse_qs(u.query)
            try:
                if u.path=="/":
                    self.send((Path(__file__).parent/"dashboard.html").read_text(encoding="utf-8"),html=True)
                elif u.path=="/audit":
                    _,r=compile_corpus(root,audit_dir,manifest)
                    self.send({k:v for k,v in r.items() if k not in {"source_blocks","blocked_knowledge"}})
                elif u.path=="/demo": self.send(demo())
                elif u.path=="/case":
                    self.send(run_case(root,p.get("id",["P003"])[0],int(p.get("hour",["48"])[0]),
                                  p.get("mode",["C"])[0],"local",False,audit_dir,manifest))
                else: self.send({"error":"Not found"},404)
            except (ValueError,KeyError,FileNotFoundError) as e:
                self.send({"error":str(e)},400)
    address=("127.0.0.1",port)
    print(f"Research-only dashboard: http://127.0.0.1:{port}",flush=True)
    with ThreadingHTTPServer(address,Handler) as server: server.serve_forever()
