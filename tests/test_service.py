import http.client
from http.server import ThreadingHTTPServer
import json
import os
import threading
import unittest
from unittest.mock import patch
from app.server import Handler, response, VERSION

class TestService(unittest.TestCase):
    def test_health(self): self.assertEqual(response("/healthz"),(200,{"status":"ok"}))
    def test_ready(self): self.assertEqual(response("/readyz"),(200,{"status":"ready"}))
    def test_unready(self): self.assertEqual(response("/readyz",False),(503,{"status":"not_ready"}))
    def test_health_independent_of_readiness(self): self.assertEqual(response("/healthz",False)[0],200)
    def test_version(self): self.assertEqual(response("/version")[1]["version"],VERSION)
    def test_missing(self): self.assertEqual(response("/missing")[0],404)
    def test_http(self):
        server=ThreadingHTTPServer(("127.0.0.1",0),Handler)
        thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
        try:
            with patch.dict(os.environ,{"APP_READY":"false"}):
                con=http.client.HTTPConnection("127.0.0.1",server.server_port,timeout=3)
                con.request("GET","/readyz")
                r=con.getresponse()
                self.assertEqual(r.status,503)
                self.assertEqual(json.loads(r.read())["status"],"not_ready")
                con.close()
        finally:
            server.shutdown();server.server_close();thread.join()

if __name__=="__main__": unittest.main()
