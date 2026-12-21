#!/usr/bin/env python3
"""Detector de idiomas y enlaces. Uso: python3 tools/comprobar_idiomas.py  (desde la raíz; rc!=0 si falla).
Comprueba: (1) toda página ca/es real (no redirección) tiene par en inglés en tools/idiomas.py y existe;
(2) cada página del mapa declara hreflang ca/es/en/x-default con el trío exacto (recíproco), canonical propio y lang correcto;
(3) cada <loc> del sitemap existe; (4) ningún enlace interno da 404 (servidor local http.server)."""
import sys, re, pathlib, subprocess, time, urllib.request, urllib.error, urllib.parse, socket
RAIZ = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "tools")); from idiomas import TRIOS, DOM, fichero
err = []
paginas = [p for p in RAIZ.rglob("*.html") if ".git" not in p.parts and not any(x.startswith(".") for x in p.relative_to(RAIZ).parts)]
def es_redir(t): return 'http-equiv="refresh"' in t
mapeadas = {fichero(u) for t in TRIOS for u in t}
for p in paginas:
    r = p.relative_to(RAIZ).as_posix(); t = p.read_text(encoding="utf-8")
    if es_redir(t): continue
    if r not in mapeadas: err.append(f"página sin trío ca/es/en en tools/idiomas.py: {r}")
for trio in TRIOS:
    for u, lang in zip(trio, ("ca", "es", "en")):
        f = RAIZ / fichero(u)
        if not f.exists(): err.append(f"falta la página {lang}: {u}"); continue
        t = f.read_text(encoding="utf-8")
        if not re.search(r'<html lang="%s"' % lang, t): err.append(f"{u}: lang distinto de {lang}")
        can = re.search(r'rel="canonical" href="([^"]+)"', t)
        if not can or can.group(1) != DOM + u: err.append(f"{u}: canonical {can and can.group(1)}")
        hl = dict((h, v) for h, v in re.findall(r'hreflang="([^"]+)" href="([^"]+)"', t))
        quiere = {"ca": DOM + trio[0], "es": DOM + trio[1], "en": DOM + trio[2], "x-default": DOM + trio[0]}
        if hl != quiere: err.append(f"{u}: hreflang no recíproco: {hl}")
sm = (RAIZ / "sitemap.xml").read_text()
for loc in re.findall(r"<loc>([^<]+)</loc>", sm):
    if not (RAIZ / fichero(loc[len(DOM):])).exists(): err.append(f"sitemap: no existe {loc}")
# enlaces internos contra servidor local
s = socket.socket(); s.bind(("127.0.0.1", 0)); port = s.getsockname()[1]; s.close()
srv = subprocess.Popen([sys.executable, "-m", "http.server", str(port), "--bind", "127.0.0.1"], cwd=RAIZ, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
try:
    time.sleep(1); vistos = {}
    for p in paginas:
        r = p.relative_to(RAIZ).as_posix(); t = p.read_text(encoding="utf-8")
        base = f"http://127.0.0.1:{port}/{r}"
        for h in re.findall(r'(?:href|src)="([^"#]+)', t):
            if h.startswith(("mailto:", "tel:", "javascript:", "data:")) or (h.startswith("http") and not h.startswith(DOM)): continue
            if h.startswith(DOM): h = h[len(DOM):] or "/"
            url = urllib.parse.urljoin(base, h)
            if url not in vistos:
                try: vistos[url] = urllib.request.urlopen(url, timeout=5).status
                except urllib.error.HTTPError as e: vistos[url] = e.code
            if vistos[url] >= 400: err.append(f"enlace roto {vistos[url]} en {r}: {h}")
finally:
    srv.terminate()
for e in err: print("ERROR", e)
print(f"{len(paginas)} páginas, {len(TRIOS)} tríos, {len(err)} errores")
sys.exit(1 if err else 0)
