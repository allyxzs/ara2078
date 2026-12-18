
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from .core import demo, evaluate
from .web import pagina
PORT=20780
class H(BaseHTTPRequestHandler):
    def log_message(self,*a): pass
    def send_json(self,code,obj):
        b=json.dumps(obj).encode(); self.send_response(code)
        self.send_header("content-type","application/json"); self.send_header("content-length",str(len(b))); self.end_headers(); self.wfile.write(b)
    def do_GET(self):
        if self.path=="/":
            b=pagina().encode(); self.send_response(200); self.send_header("content-type","text/html; charset=utf-8")
            self.send_header("content-length",str(len(b))); self.end_headers(); self.wfile.write(b)
        elif self.path=="/api/health": self.send_json(200,{"ok":True,"agente":"ara2078","porta":PORT})
        elif self.path=="/api/demo": self.send_json(200,demo())
        else: self.send_json(404,{"error":"not found"})
    def do_POST(self):
        if self.path!="/api/evaluate": return self.send_json(404,{"error":"not found"})
        try:
            body=json.loads(self.rfile.read(int(self.headers.get("content-length",0))))
            self.send_json(200,evaluate(body))
        except Exception as e: self.send_json(400,{"error":str(e)})
def serve():
    print(f"ARA 2078 at http://127.0.0.1:{PORT}")
    ThreadingHTTPServer(("127.0.0.1",PORT),H).serve_forever()
