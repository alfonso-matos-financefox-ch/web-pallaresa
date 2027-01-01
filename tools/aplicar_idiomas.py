#!/usr/bin/env python3
"""Normaliza, en todas las páginas del mapa (tools/idiomas.py), el bloque hreflang, el selector de idioma
de la cabecera y regenera sitemap.xml. Solo cuenta los idiomas con TODAS sus páginas creadas. Idempotente.
Uso: python3 tools/aplicar_idiomas.py"""
import re, sys, pathlib
RAIZ = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "tools")); from idiomas import FILAS, IDIOMAS, NOMBRE, CORTO, DOM, SOLO_CA, FILA_BLOG, fichero
activos = [l for l in IDIOMAS if all((RAIZ / fichero(f[l])).exists() for f in FILAS)]
def bloque_hreflang(f):
    ls = [f'<link rel="alternate" hreflang="{l}" href="{DOM}{f[l]}">' for l in activos]
    return "\n".join(ls + [f'<link rel="alternate" hreflang="x-default" href="{DOM}{f["ca"]}">'])
ETIQ = {"ca": "Idioma", "es": "Idioma", "en": "Language", "fr": "Langue", "de": "Sprache", "it": "Lingua", "ja": "言語", "ko": "언어", "zh-Hans": "语言"}
def selector(f, actual):
    items = "".join(
        f'<li><a href="{f[l]}" lang="{l}" hreflang="{l}"' + (' aria-current="true"' if l == actual else "") + f'>{NOMBRE[l]}</a></li>'
        for l in activos)
    return (f'<!--sel-idioma--><details class="lang-sel"><summary><span class="sr-only">{ETIQ[actual]}: </span>'
            f'{CORTO[actual]}</summary><ul>{items}</ul></details><!--/sel-idioma-->')
n = 0
for f in FILAS:
    for l in activos:
        p = RAIZ / fichero(f[l]); t = p.read_text(encoding="utf-8"); o = t
        t = re.sub(r'[ \t]*<link rel="alternate" hreflang="[^"]+" href="[^"]+">\n?', "", t)
        t = re.sub(r'(<link rel="canonical" href="[^"]+">)\n?', lambda m: m.group(1) + "\n" + bloque_hreflang(f) + "\n", t, count=1)
        sel = selector(f, l)
        if "<!--sel-idioma-->" in t:
            t = re.sub(r'<!--sel-idioma-->.*?<!--/sel-idioma-->', lambda m: sel, t, flags=re.S)
        else:
            t, k = re.subn(r'<span>(?:<a href="[^"]*">CA</a>|<span class="active">CA</span>) · .*?</span>(?=\s*</div>)', lambda m: sel, t, count=1, flags=re.S)
            if not k: print("sin barra de idiomas:", p); continue
        if t != o: p.write_text(t, encoding="utf-8"); n += 1
for u_ca in SOLO_CA:
    p = RAIZ / fichero(u_ca); o = p.read_text(encoding="utf-8"); sel = selector({**FILA_BLOG, "ca": u_ca}, "ca")
    t = re.sub(r'<!--sel-idioma-->.*?<!--/sel-idioma-->', lambda m: sel, o, flags=re.S)
    if t != o: p.write_text(t, encoding="utf-8"); n += 1
# sitemap
u = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"', '        xmlns:xhtml="http://www.w3.org/1999/xhtml">']
for f in FILAS:
    for l in activos:
        u.append("  <url>"); u.append(f"    <loc>{DOM}{f[l]}</loc>")
        for m in activos: u.append(f'    <xhtml:link rel="alternate" hreflang="{m}" href="{DOM}{f[m]}"/>')
        u.append(f'    <xhtml:link rel="alternate" hreflang="x-default" href="{DOM}{f["ca"]}"/>')
        u.append(f"    <priority>{'1.0' if f['ca'] == '/' else '0.8'}</priority>"); u.append("  </url>")
for u_ca in SOLO_CA: u.append(f"  <url>\n    <loc>{DOM}{u_ca}</loc>\n    <priority>0.8</priority>\n  </url>")
u.append("</urlset>")
(RAIZ / "sitemap.xml").write_text("\n".join(u) + "\n", encoding="utf-8")
print(f"idiomas activos: {activos}; páginas tocadas: {n}")
