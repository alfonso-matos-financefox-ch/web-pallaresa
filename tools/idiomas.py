"""Mapa de páginas equivalentes ca | es | en (rutas desde la raíz del sitio)."""
import re, pathlib
DOM = "https://www.granjaixocolaterialapallaresa.com"
SPEC = pathlib.Path(__file__).resolve().parent.parent / ".revision-en/spec.md"
TRIOS = [
 ("/", "/es.html", "/en.html"),
 ("/historia.html", "/historia-es.html", "/history-en.html"),
 ("/petritxol.html", "/petritxol-es.html", "/petritxol-street-en.html"),
 ("/80-anys.html", "/80-anys-es.html", "/80-years-en.html"),
 ("/xocolata-xurros.html", "/chocolate-churros-es.html", "/hot-chocolate-churros-en.html"),
 ("/suis-nata.html", "/chocolate-suizo-nata-es.html", "/suis-hot-chocolate-cream-en.html"),
 ("/crema-catalana.html", "/crema-catalana-es.html", "/crema-catalana-en.html"),
 ("/ensaimades.html", "/ensaimadas-es.html", "/ensaimada-en.html"),
 ("/flam.html", "/flan-casero-es.html", "/homemade-flan-en.html"),
 ("/mato-de-montserrat.html", "/mato-montserrat-es.html", "/mato-montserrat-en.html"),
 ("/mato-pedralbes.html", "/mato-pedralbes-es.html", "/mato-pedralbes-en.html"),
 ("/melindros.html", "/melindros-es.html", "/melindros-en.html"),
 ("/menjar-blanc.html", "/menjar-blanc-es.html", "/menjar-blanc-en.html"),
 ("/arros-amb-llet.html", "/arroz-con-leche-es.html", "/rice-pudding-en.html"),
 ("/blog/", "/blog/es/", "/blog/en/"),
 ("/blog/2026/04/magi-roser.html", "/blog/es/2026/04/magi-roser.html", "/blog/en/2026/04/magi-roser.html"),
 ("/blog/2026/04/mato-pedralbes.html", "/blog/es/2026/04/mato-pedralbes.html", "/blog/en/2026/04/mato-pedralbes.html"),
 ("/blog/2026/04/petritxol-1292.html", "/blog/es/2026/04/petritxol-1292.html", "/blog/en/2026/04/petritxol-1292.html"),
 ("/blog/2026/05/lleteria.html", "/blog/es/2026/05/lecheria.html", "/blog/en/2026/05/dairy-bar.html"),
 ("/blog/2026/05/paviment-2005.html", "/blog/es/2026/05/pavimento-2005.html", "/blog/en/2026/05/pavement-2005.html"),
]
def fichero(url):
    p = url.lstrip("/")
    return (p + "index.html") if (p == "" or p.endswith("/")) else p
