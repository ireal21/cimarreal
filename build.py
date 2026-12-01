#!/usr/bin/env python3
"""Genera index.html a partir de rutas.json.

Para añadir una ruta: pon su portada en img/<id>.jpg (720x900), añade su entrada
al principio de rutas.json y ejecuta `python3 build.py`.
"""
import html
import json
from pathlib import Path

BASE = Path(__file__).parent
SITE = "https://ireal21.github.io/cimarreal/"
rutas = json.loads((BASE / "rutas.json").read_text(encoding="utf-8"))
e = html.escape


def tarjeta(r):
    return f"""
    <article class="ruta" id="{e(r['id'])}">
      <img src="{e(r['imagen'])}" alt="{e(r['alt'])}" width="720" height="900" loading="lazy">
      <h2>{e(r['nombre'])}</h2>
      <p class="lema">{e(r['lema'])}</p>
      <p class="lugar">{e(r['lugar'])}. {e(r['fecha_ruta'])}.</p>
      <dl class="datos">
        <div><dt>Distancia</dt><dd>{e(r['km'])}</dd></div>
        <div><dt>Desnivel</dt><dd>{e(r['desnivel'])}</dd></div>
        <div><dt>Dificultad</dt><dd>{e(r['dificultad'])}</dd></div>
      </dl>
      <a class="track" href="{e(r['track'])}" rel="noopener">
        <span class="marca" aria-hidden="true"></span>Abrir track en Wikiloc
      </a>
      <a class="post" href="{e(r['instagram'])}" rel="noopener">Ver la publicación en Instagram</a>
    </article>"""


portada = rutas[0]["imagen"] if rutas else ""
favicon = (
    "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E"
    "%3Crect width='32' height='16' fill='%23F2B705'/%3E%3Crect y='16' width='32' height='16' fill='%23D6262F'/%3E%3C/svg%3E"
)

page = f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Tracks de @cimarreal</title>
<meta name="description" content="Las rutas publicadas en Instagram @cimarreal, cada una con su track de Wikiloc.">
<meta property="og:title" content="Tracks de @cimarreal">
<meta property="og:description" content="Cada ruta publicada en Instagram, con su track de Wikiloc.">
<meta property="og:image" content="{SITE}{portada}">
<meta property="og:url" content="{SITE}">
<meta name="theme-color" content="#EAF0F6">
<link rel="icon" href="{favicon}">
<style>
@font-face {{ font-family: "Anton"; src: url(fonts/anton.woff2) format("woff2"); font-display: swap; }}
@font-face {{ font-family: "Inter"; src: url(fonts/inter-400.woff2) format("woff2"); font-weight: 400; font-display: swap; }}
@font-face {{ font-family: "Inter"; src: url(fonts/inter-600.woff2) format("woff2"); font-weight: 600; font-display: swap; }}
@font-face {{ font-family: "Inter"; src: url(fonts/inter-700.woff2) format("woff2"); font-weight: 700; font-display: swap; }}

:root {{
  --cielo: #EAF0F6;
  --basalto: #1E2833;
  --ceniza: #586574;
  --amarillo: #F2B705;
  --rojo: #D6262F;
  --nube: #FFFFFF;
}}
* {{ box-sizing: border-box; }}
html {{ -webkit-text-size-adjust: 100%; }}
body {{
  margin: 0;
  background: var(--cielo);
  color: var(--basalto);
  font: 400 1.0625rem/1.55 "Inter", system-ui, sans-serif;
}}
a {{ color: inherit; }}
a:focus-visible {{ outline: 3px solid var(--amarillo); outline-offset: 3px; }}

.pagina {{ max-width: 70rem; margin: 0 auto; padding: 1.25rem 1.25rem 3rem; }}

.barra {{ display: flex; justify-content: space-between; align-items: center; gap: 1rem; font-weight: 600; font-size: .95rem; }}
.barra nav {{ display: flex; gap: 1.1rem; }}
.barra a {{ text-decoration: none; }}
.barra a:hover {{ text-decoration: underline; text-underline-offset: 3px; }}

.cabecera {{ padding: 2.25rem 0 2.5rem; }}
.cabecera h1 {{
  margin: 0;
  font: 400 clamp(5.5rem, 30vw, 12.5rem)/.82 "Anton", Impact, sans-serif;
  text-transform: uppercase;
  letter-spacing: .005em;
}}
/* La marca de sendero: franja amarilla sobre franja roja, como los hitos del Pico */
.franjas {{ display: block; width: 6.5rem; height: 1.5rem; margin: 1.1rem 0 1.25rem;
  background: linear-gradient(var(--amarillo) 0 50%, var(--rojo) 50% 100%); }}
.cabecera p {{ margin: 0; max-width: 34ch; font-size: 1.15rem; }}

.rutas {{ display: grid; gap: 3rem 2rem; grid-template-columns: 1fr; }}
@media (min-width: 46rem) {{ .rutas {{ grid-template-columns: repeat(2, 1fr); }} }}
@media (min-width: 70rem) {{ .rutas {{ grid-template-columns: repeat(3, 1fr); }} }}

.ruta {{ scroll-margin-top: 1rem; }}
.ruta img {{ display: block; width: 100%; height: auto; aspect-ratio: 4 / 5; object-fit: cover; background: #cfd9e3; }}
.ruta:target img {{ box-shadow: 0 0 0 4px var(--amarillo); }}
.ruta h2 {{ margin: 1rem 0 0; font: 400 2.6rem/1 "Anton", Impact, sans-serif; text-transform: uppercase; }}
.lema {{ margin: .35rem 0 0; font-weight: 700; }}
.lugar {{ margin: .15rem 0 0; color: var(--ceniza); }}

.datos {{ display: grid; grid-template-columns: repeat(3, auto); justify-content: start; gap: 1.5rem; margin: 1rem 0 1.25rem; }}
.datos dt {{ font-size: .85rem; color: var(--ceniza); }}
.datos dd {{ margin: 0; font-weight: 700; font-size: 1.15rem; }}

.track {{
  display: flex; align-items: center; gap: .8rem;
  min-height: 3.4rem; padding: 0 1.1rem;
  background: var(--basalto); color: var(--nube);
  font-weight: 700; font-size: 1.05rem; text-decoration: none;
}}
.track:hover {{ background: #2C3A49; }}
.marca {{ flex: none; width: 1.1rem; height: 1.3rem; background: linear-gradient(var(--amarillo) 0 50%, var(--rojo) 50% 100%); }}
.post {{ display: inline-block; margin-top: .8rem; color: var(--ceniza); font-size: .95rem; text-underline-offset: 3px; }}

.pie {{ margin-top: 4rem; padding-top: 1.5rem; border-top: 2px solid var(--basalto); max-width: 40rem; }}
.pie p {{ margin: 0 0 .5rem; }}
</style>
</head>
<body>
<div class="pagina">
  <header>
    <div class="barra">
      <a href="https://www.instagram.com/cimarreal/" rel="noopener">@cimarreal</a>
      <nav aria-label="Mis perfiles">
        <a href="https://www.instagram.com/cimarreal/" rel="noopener">Instagram</a>
        <a href="https://loc.wiki/u/1157434" rel="noopener">Wikiloc</a>
      </nav>
    </div>
    <div class="cabecera">
      <h1>Tracks</h1>
      <span class="franjas" aria-hidden="true"></span>
      <p>Las rutas que publico en Instagram, cada una con su track de Wikiloc. Toca «Abrir track en Wikiloc» y tendrás el recorrido en el móvil.</p>
    </div>
  </header>

  <main class="rutas">{''.join(tarjeta(r) for r in rutas)}
  </main>

  <footer class="pie">
    <p>¿Buscas otra ruta? Tengo todas en <a href="https://loc.wiki/u/1157434" rel="noopener">mi perfil de Wikiloc</a>.</p>
    <p>Fotos y rutas de Iván Real, <a href="https://www.instagram.com/cimarreal/" rel="noopener">@cimarreal</a> en Instagram.</p>
  </footer>
</div>
</body>
</html>
"""
(BASE / "index.html").write_text(page, encoding="utf-8")
print(f"index.html generado con {len(rutas)} ruta(s)")
