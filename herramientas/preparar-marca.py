# -*- coding: utf-8 -*-
"""
Trae al sitio las piezas de la marca STICK INDUSTRIES v1.1 (2026-12-18).

La fuente de verdad de la marca es la carpeta madre `99. MARCA` (este repo vive
dentro de ella): de alli salen, ya dibujadas, el logo limpio, el isotipo y los
iconos. Aqui solo se copian y se adaptan al sitio; no se redibuja nada.

  assets/marca/stick-industries.svg   logo maestro (ids logo-flecha, logo-stick,
                                      logo-industries) en currentColor
  assets/marca/isotipo.svg            la flecha sola, en currentColor
  assets/marca/isotipo-claro.svg      la flecha sola, en blanco
  assets/marca/favicon.svg            la flecha en blanco sobre loseta grafito
  assets/marca/favicon-32/180/512.png los mismos iconos en PNG
  index.html                          el logo incrustado de la entrada (#logo-vivo)

Despues: `python herramientas/preparar-og.py` para la imagen de enlaces.
"""
from pathlib import Path
import json
import re
import shutil

RAIZ = Path(__file__).resolve().parent.parent
MARCA = RAIZ.parent                       # 99. MARCA
SALIDA = RAIZ / "assets" / "marca"
LOGO = json.loads((MARCA / "07. FUENTE" / "logo-limpio.json").read_text(encoding="utf-8"))
SVG = MARCA / "01. LOGOS" / "03. FLECHA" / "02. SVG"
ICONOS = MARCA / "04. ICONOS"

# 1. logo maestro
maestro = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{LOGO["viewBox"]}" fill="currentColor">\n'
    f'  <path id="logo-flecha" fill-rule="evenodd" d="{LOGO["flecha"]}"/>\n'
    f'  <path id="logo-stick" fill-rule="evenodd" d="{LOGO["stick"]}"/>\n'
    f'  <path id="logo-industries" fill-rule="evenodd" d="{LOGO["industries"]}"/>\n'
    "</svg>\n")
(SALIDA / "stick-industries.svg").write_text(maestro, encoding="utf-8")

# 2. isotipo (la flecha sola) en currentColor y en blanco
# (con width/height: sin tamano propio, un <img> lo toma como 0 x 0)
# La flecha viene en lienzo cuadrado: aqui se recorta al rectangulo del trazo (viewBox).
def con_tamano(t):
    t, n = re.subn(r'viewBox="[^"]*"', 'viewBox="0 -40 1600 660"', t, count=1)
    assert n == 1
    return t.replace('<svg xmlns="http://www.w3.org/2000/svg"',
                     '<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="660"', 1)
iso = (SVG / "03. FLECHA GRAFITO.svg").read_text(encoding="utf-8")
(SALIDA / "isotipo.svg").write_text(con_tamano(iso.replace("#1E1F1F", "currentColor")), encoding="utf-8")
claro = (SVG / "03. FLECHA BLANCO.svg").read_text(encoding="utf-8")
(SALIDA / "isotipo-claro.svg").write_text(con_tamano(claro), encoding="utf-8")

# 3. favicons
shutil.copyfile(ICONOS / "favicon.svg", SALIDA / "favicon.svg")
for n in (32, 180, 512):
    shutil.copyfile(ICONOS / f"icono-redondeado-{n}.png", SALIDA / f"favicon-{n}.png")

# 4. logo incrustado en la entrada del sitio
html = RAIZ / "index.html"
t = html.read_text(encoding="utf-8")
for clase, clave in (("f-flecha", "flecha"), ("f-stick", "stick"), ("f-industries", "industries")):
    patron = re.compile(r'(<path class="' + clase + r'"\s+fill-rule="evenodd" d=")[^"]*(")')
    t, n = patron.subn(lambda m: m.group(1) + LOGO[clave] + m.group(2), t)
    assert n == 1, f"{clase}: {n} coincidencias"
html.write_text(t, encoding="utf-8")
print("marca v1.1 lista en", SALIDA)
