#!/usr/bin/env python3
"""Detector de idiomas y enlaces. Uso: python3 tools/comprobar_idiomas.py  (desde la raíz; rc!=0 si falla).
Comprueba: (1) toda página real (no redirección) está en tools/idiomas.py; (2) cada página de los 9 idiomas existe y declara hreflang
de todos + x-default (recíproco), canonical propio, lang correcto, selector de idioma completo y enlaces al juego con utm;
(3) cada <loc> del sitemap existe; (4) ningún enlace interno da 404 (servidor local http.server)."""
import sys, re, pathlib, subprocess, time, urllib.request, urllib.error, urllib.parse, socket
RAIZ = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "tools")); from idiomas import FILAS, IDIOMAS, DOM, SOLO_CA, fichero
import os
# IDIOMAS_PARCIAL=1: solo se exigen los idiomas con todas sus páginas (para ramas a medias).
ACT = [l for l in IDIOMAS if not os.environ.get("IDIOMAS_PARCIAL") or all((RAIZ / fichero(f[l])).exists() for f in FILAS)]
err = []
paginas = [p for p in RAIZ.rglob("*.html") if ".git" not in p.parts and not any(x.startswith(".") for x in p.relative_to(RAIZ).parts)]
def es_redir(t): return 'http-equiv="refresh"' in t
mapeadas = {fichero(f[l]) for f in FILAS for l in IDIOMAS} | {fichero(u) for u in SOLO_CA}
for p in paginas:
    r = p.relative_to(RAIZ).as_posix(); t = p.read_text(encoding="utf-8")
    if es_redir(t): continue
    if r not in mapeadas: err.append(f"página sin fila en tools/idiomas.py: {r}")
for fila in FILAS:
    for lang in ACT:
        u = fila[lang]; f = RAIZ / fichero(u)
        if not f.exists(): err.append(f"falta la página {lang}: {u}"); continue
        t = f.read_text(encoding="utf-8")
        if not re.search(r'<html lang="%s"' % lang, t): err.append(f"{u}: lang distinto de {lang}")
        can = re.search(r'rel="canonical" href="([^"]+)"', t)
        if not can or can.group(1) != DOM + u: err.append(f"{u}: canonical {can and can.group(1)}")
        hl = dict((h, v) for h, v in re.findall(r'<link rel="alternate" hreflang="([^"]+)" href="([^"]+)"', t))
        quiere = {l: DOM + fila[l] for l in ACT}; quiere["x-default"] = DOM + fila["ca"]
        if hl != quiere: err.append(f"{u}: hreflang no recíproco: {sorted(set(hl.items()) ^ set(quiere.items()))}")
        sel = re.search(r'<!--sel-idioma-->(.*?)<!--/sel-idioma-->', t, re.S)
        if not sel: err.append(f"{u}: sin selector de idioma")
        else:
            ls = re.findall(r'<a href="([^"]+)" lang="([^"]+)"', sel.group(1))
            if dict((b, a) for a, b in ls) != {l: fila[l] for l in ACT}: err.append(f"{u}: selector de idioma incompleto")
        if "flotante.js" not in t: err.append(f"{u}: falta la tarjeta flotante (flotante.js)")
        if "utm_campaign=menu" not in t: err.append(f"{u}: falta el enlace al juego del menú (utm_campaign=menu)")
        if fila["ca"] == "/" and "utm_campaign=portada" not in t: err.append(f"{u}: falta la tarjeta del juego en portada")
        if lang != "en":
            for pat in ('aria-label="Home"', 'hl=en&', 'hl=en"', 'aria-hidden="true">New<', '>80 years<'):
                if pat in t: err.append(f"{u}: resto en inglés: {pat}")
        if lang not in ("ca", "es") and "laresistenciachurrera.com/" in t and "laresistenciachurrera.com/en/" not in t: err.append(f"{u}: enlace al juego no apunta a /en/")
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
print(f"{len(paginas)} páginas, {len(FILAS)} filas, idiomas {ACT}, {len(err)} errores")
import subprocess, pathlib
if subprocess.run([sys.executable, '-I', str(pathlib.Path(__file__).with_name('comprobar_camarero.py'))]).returncode: err = 1
sys.exit(1 if err else 0)
