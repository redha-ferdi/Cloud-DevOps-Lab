"""A minimal HTTP service for container and Kubernetes demonstrations."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import os
from urllib.parse import urlsplit

VERSION = "1.0.0"

def response(path, ready=True):
    if path == "/healthz":
        return 200, {"status": "ok"}
    if path == "/readyz":
        return (200 if ready else 503), {"status": "ready" if ready else "not_ready"}
    if path in ("/", "/version"):
        return 200, {"service": "cloud-devops-lab", "version": VERSION}
    return 404, {"error": "not found"}

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        status, body = response(urlsplit(self.path).path, os.getenv("APP_READY", "true").lower() == "true")
        data = json.dumps(body).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type","application/json")
        self.send_header("Content-Length",str(len(data)))
        self.send_header("Cache-Control","no-store")
        self.end_headers()
        self.wfile.write(data)

def main():
    host=os.getenv("APP_HOST","127.0.0.1")
    port=int(os.getenv("APP_PORT","8080"))
    if not 1<=port<=65535: raise ValueError("Invalid port")
    server=ThreadingHTTPServer((host,port),Handler)
    print(f"cloud-devops-lab {VERSION} listening on {host}:{port}",flush=True)
    try: server.serve_forever()
    except KeyboardInterrupt: pass
    finally: server.server_close()

if __name__=="__main__": main()
