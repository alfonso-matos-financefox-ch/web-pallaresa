"""Mapa de páginas equivalentes en los 9 idiomas (rutas desde la raíz del sitio).
Orden de columnas = IDIOMAS. x-default = catalán."""
import re, pathlib
DOM = "https://www.granjaixocolaterialapallaresa.com"
IDIOMAS = ["ca", "es", "en", "fr", "de", "it", "ja", "ko", "zh-Hans"]
NOMBRE = {"ca": "Català", "es": "Español", "en": "English", "fr": "Français", "de": "Deutsch",
          "it": "Italiano", "ja": "日本語", "ko": "한국어", "zh-Hans": "简体中文"}
CORTO = {"ca": "CA", "es": "ES", "en": "EN", "fr": "FR", "de": "DE", "it": "IT", "ja": "日本語", "ko": "한국어", "zh-Hans": "中文"}
SUF = {"fr": "fr", "de": "de", "it": "it", "ja": "ja", "ko": "ko", "zh-Hans": "zh"}
# Slugs por fila: ca, es, en, fr, de, it, y base inglesa para ja/ko/zh (sufijo -ja/-ko/-zh).
_BASE = [
 ("/", "/es.html", "/en.html", "", "", "", ""),
 ("/historia.html", "/historia-es.html", "/history-en.html", "histoire", "geschichte", "storia", "history"),
 ("/petritxol.html", "/petritxol-es.html", "/petritxol-street-en.html", "rue-petritxol", "petritxol-strasse", "via-petritxol", "petritxol-street"),
 ("/80-anys.html", "/80-anys-es.html", "/80-years-en.html", "80-ans", "80-jahre", "80-anni", "80-years"),
 ("/xocolata-xurros.html", "/chocolate-churros-es.html", "/hot-chocolate-churros-en.html", "chocolat-chaud-churros", "heisse-schokolade-churros", "cioccolata-calda-churros", "hot-chocolate-churros"),
 ("/suis-nata.html", "/chocolate-suizo-nata-es.html", "/suis-hot-chocolate-cream-en.html", "suis-chocolat-chantilly", "suis-schokolade-sahne", "suis-cioccolata-panna", "suis-hot-chocolate-cream"),
 ("/crema-catalana.html", "/crema-catalana-es.html", "/crema-catalana-en.html", "creme-catalane", "crema-catalana", "crema-catalana", "crema-catalana"),
 ("/ensaimades.html", "/ensaimadas-es.html", "/ensaimada-en.html", "ensaimada", "ensaimada", "ensaimada", "ensaimada"),
 ("/flam.html", "/flan-casero-es.html", "/homemade-flan-en.html", "flan-maison", "flan-hausgemacht", "flan-fatto-in-casa", "homemade-flan"),
 ("/mato-de-montserrat.html", "/mato-montserrat-es.html", "/mato-montserrat-en.html", "mato-montserrat", "mato-montserrat", "mato-montserrat", "mato-montserrat"),
 ("/mato-pedralbes.html", "/mato-pedralbes-es.html", "/mato-pedralbes-en.html", "mato-pedralbes", "mato-pedralbes", "mato-pedralbes", "mato-pedralbes"),
 ("/melindros.html", "/melindros-es.html", "/melindros-en.html", "melindros", "melindros", "melindros", "melindros"),
 ("/menjar-blanc.html", "/menjar-blanc-es.html", "/menjar-blanc-en.html", "menjar-blanc", "menjar-blanc", "menjar-blanc", "menjar-blanc"),
 ("/arros-amb-llet.html", "/arroz-con-leche-es.html", "/rice-pudding-en.html", "riz-au-lait", "milchreis", "riso-al-latte", "rice-pudding"),
 ("/blog/", "/blog/es/", "/blog/en/", "/", "/", "/", "/"),
 ("/blog/2026/04/magi-roser.html", "/blog/es/2026/04/magi-roser.html", "/blog/en/2026/04/magi-roser.html", "2026/04/magi-roser", "2026/04/magi-roser", "2026/04/magi-roser", "2026/04/magi-roser"),
 ("/blog/2026/04/mato-pedralbes.html", "/blog/es/2026/04/mato-pedralbes.html", "/blog/en/2026/04/mato-pedralbes.html", "2026/04/mato-pedralbes", "2026/04/mato-pedralbes", "2026/04/mato-pedralbes", "2026/04/mato-pedralbes"),
 ("/blog/2026/04/petritxol-1292.html", "/blog/es/2026/04/petritxol-1292.html", "/blog/en/2026/04/petritxol-1292.html", "2026/04/petritxol-1292", "2026/04/petritxol-1292", "2026/04/petritxol-1292", "2026/04/petritxol-1292"),
 ("/blog/2026/05/lleteria.html", "/blog/es/2026/05/lecheria.html", "/blog/en/2026/05/dairy-bar.html", "2026/05/cremerie", "2026/05/milchbar", "2026/05/latteria", "2026/05/dairy-bar"),
 ("/blog/2026/05/paviment-2005.html", "/blog/es/2026/05/pavimento-2005.html", "/blog/en/2026/05/pavement-2005.html", "2026/05/pave-2005", "2026/05/pflaster-2005", "2026/05/pavimento-2005", "2026/05/pavement-2005"),
]
def _url(lang, slug, blog):
    s = SUF[lang]
    if blog: return f"/blog/{s}/" if slug == "/" else f"/blog/{s}/{slug}.html"
    return f"/{s}.html" if slug == "" else f"/{slug}-{s}.html"
FILAS = []
for ca, es, en, fr, de, it, asia in _BASE:
    blog = ca.startswith("/blog/")
    f = {"ca": ca, "es": es, "en": en, "fr": _url("fr", fr, blog), "de": _url("de", de, blog), "it": _url("it", it, blog)}
    for l in ("ja", "ko", "zh-Hans"): f[l] = _url(l, asia, blog)
    FILAS.append(f)
TRIOS = [(f["ca"], f["es"], f["en"]) for f in FILAS]  # compatibilidad
# Páginas que de momento solo existen en catalán (el selector lleva al índice del diario de cada idioma).
SOLO_CA = [f"/blog/2027/01/{s}.html" for s in ("una-breu-historia", "els-cambrers", "parets", "del-japo-a-tiktok", "el-suis", "el-nom-del-carrer")]
FILA_BLOG = next(f for f in FILAS if f["ca"] == "/blog/")
def fichero(url):
    p = url.lstrip("/")
    return (p + "index.html") if (p == "" or p.endswith("/")) else p
if __name__ == "__main__":
    for f in FILAS: print(" | ".join(f[l] for l in IDIOMAS))
