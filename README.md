# cimarreal

Página «Tracks» de la cuenta de Instagram [@cimarreal](https://www.instagram.com/cimarreal/): cada ruta publicada, con su track de Wikiloc.

Web: https://ireal21.github.io/cimarreal/

## Añadir una ruta
1. Guarda la portada de la publicación en `img/<id>.jpg` (720×900).
2. Añade la ruta al principio de `rutas.json` (enlace corto del track `https://loc.wiki/t/<id>` y enlace de la publicación).
3. Ejecuta `python3 build.py` y sube los cambios.

## Publicaciones de Instagram
- `PROCESO.md`: cómo se prepara y publica cada ruta, paso a paso.
- `tools/carrusel.py`: genera el carrusel (portada, fotos con rótulo y ficha técnica con perfil y QR) a partir de `posts/<id>.json`.
- `tools/fonts/`: Anton e Inter (licencia OFL, ver los archivos de licencia).
