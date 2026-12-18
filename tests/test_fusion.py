
import json,os,sys,threading,unittest,urllib.request
sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","src"))
from fusion_notebook.core import DEMO,demo,evaluate,grafico_svg
from fusion_notebook.web import I18N,pagina
from fusion_notebook.server import H
from http.server import ThreadingHTTPServer
ROOT=os.path.join(os.path.dirname(__file__),"..")
class T(unittest.TestCase):
    def test_triple_product(self): self.assertAlmostEqual(evaluate(DEMO)["tripleProduct"],38.79,places=1)
    def test_q_positive(self): self.assertGreater(evaluate(DEMO)["toyQ"],1)
    def test_better_confinement_raises_q(self):
        self.assertGreater(evaluate({**DEMO,"confinementS":6})["toyQ"],evaluate(DEMO)["toyQ"])
    def test_unknown_material(self):
        with self.assertRaises(ValueError): evaluate({**DEMO,"material":"unobtanium"})
    def test_invalid_temp(self):
        with self.assertRaises(ValueError): evaluate({**DEMO,"tempMK":0})
    def test_demo_deterministic(self): self.assertEqual(demo(),demo())
    def test_grafico(self): self.assertIn("#f472b6",grafico_svg())
    def test_i18n_parity(self):
        k=sorted(I18N["en"]); self.assertEqual(sorted(I18N["pt"]),k); self.assertEqual(sorted(I18N["es"]),k)
    def test_page_selector_localstorage_en_default(self):
        h=pagina(); self.assertIn('data-l="pt"',h); self.assertIn("localStorage",h); self.assertIn('||"en"',h)
    def test_readmes(self):
        for f in ("README.md","README.pt-BR.md","README.es.md"):
            t=open(os.path.join(ROOT,f),encoding="utf-8").read()
            self.assertIn("README.pt-BR.md",t); self.assertIn("README.es.md",t)
    def test_api(self):
        s=ThreadingHTTPServer(("127.0.0.1",0),H); threading.Thread(target=s.serve_forever,daemon=True).start()
        base=f"http://127.0.0.1:{s.server_address[1]}"
        try:
            h=json.load(urllib.request.urlopen(base+"/api/health")); self.assertEqual(h["agente"],"ara2078")
            d=json.load(urllib.request.urlopen(base+"/api/demo")); self.assertGreater(d["result"]["toyQ"],0)
            req=urllib.request.Request(base+"/api/evaluate",data=json.dumps(DEMO).encode(),headers={"content-type":"application/json"})
            self.assertGreater(json.load(urllib.request.urlopen(req))["netElectricMW"],-1000)
            self.assertIn("ara2078-lang",urllib.request.urlopen(base+"/").read().decode())
        finally: s.shutdown()
if __name__=="__main__": unittest.main()
