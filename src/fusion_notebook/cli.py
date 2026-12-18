
import json,sys
from .core import demo,evaluate,grafico_svg
from .server import serve
def main(argv=None):
    a=list(sys.argv[1:] if argv is None else argv)
    if a and a[0] in ("--version","version"): print("ara2078 1.0.0"); return 0
    if a and a[0]=="demo": print(json.dumps(demo(),indent=2,ensure_ascii=False)); return 0
    if a and a[0]=="evaluate":
        if len(a)<2: print("usage: ara2078 evaluate exemplo/cenario.json",file=sys.stderr); return 2
        print(json.dumps(evaluate(json.load(open(a[1],encoding="utf-8"))),indent=2,ensure_ascii=False)); return 0
    if a and a[0]=="grafico":
        out=a[1] if len(a)>1 else "assets/grafico.svg"; open(out,"w",encoding="utf-8").write(grafico_svg()); return 0
    if a and a[0]=="serve": serve(); return 0
    print("ARA 2078 Fusion Energy Futures Notebook\nusage: demo | evaluate <cenario.json> | grafico [path] | serve | --version")
    return 2 if a else 0
