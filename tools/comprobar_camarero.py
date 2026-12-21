#!/usr/bin/env python3 -I
"""Falla si «cíborg/cyborg/...» aparece a menos de 40 caracteres de «camarero/waiter/...».
Decisión del owner (2026-12-21): el camarero NO es un cíborg (los enemigos sí).
Uso: python3 -I tool/comprobar_camarero.py [rutas...]   (por defecto web-publica y los textos de tienda)
Un falso positivo (p. ej. «perros cíborg» junto a «camarero») se resuelve reescribiendo la frase."""
import re, sys, pathlib
CIB = r"c[ií]borg\w*|cyborg\w*|ciborg\w*|サイボーグ|사이보그|赛博格|賽博格|кибо\w+|киборг\w*"
CAM = (r"camarer\w*|cambrer\w*|waiter\w*|waitress\w*|serveu\w*|kellner\w*|cameriere|camerier\w*|garçon|"
       r"ウェイター|ウエイター|웨이터|服务员|服務員|侍者|официант\w*")
N = 40
rx_c, rx_w = re.compile(CIB, re.I), re.compile(CAM, re.I)
EXT = {".html", ".md", ".py", ".js", ".txt", ".json", ".dart", ".arb", ".xml"}
RAIZ = pathlib.Path(__file__).resolve().parent.parent
defecto = ["."]
def ficheros(args):
    for a in args:
        p = pathlib.Path(a)
        if not p.is_absolute(): p = RAIZ / p
        it = [p] if p.is_file() else p.rglob("*")
        for f in it:
            if f.is_file() and f.resolve() != pathlib.Path(__file__).resolve() and f.suffix in EXT and not any(x in f.parts for x in (".revision", ".rev-app", ".git", "node_modules", "__pycache__")):
                yield f
bad = 0
for f in ficheros(sys.argv[1:] or defecto):
    t = f.read_text(errors="ignore").replace("\\n", " ")
    t = re.sub(r"\s+", " ", t)
    for m in rx_c.finditer(t):
        ctx = t[max(0, m.start() - N - 12): m.end() + N + 12]
        for w in rx_w.finditer(ctx):
            d = min(abs(w.start() - (m.start() - max(0, m.start() - N - 12))), abs(w.end() - (m.end() - max(0, m.start() - N - 12)) ))
            gap = (w.start() - (m.end() - max(0, m.start() - N - 12))) if w.start() >= m.end() - max(0, m.start() - N - 12) else ((m.start() - max(0, m.start() - N - 12)) - w.end())
            if gap < N:
                print(f"FALLO {f.relative_to(RAIZ) if RAIZ in f.parents else f}: …{ctx.strip()}…"); bad += 1; break
print("OK: ningún cíborg junto a camarero" if not bad else f"{bad} coincidencias"); sys.exit(1 if bad else 0)
