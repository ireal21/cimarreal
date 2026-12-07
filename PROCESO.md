# Cómo preparamos y publicamos cada ruta en @cimarreal

Proceso afinado con las publicaciones del Piquinho (1-dic-2026), las Tres Cimas (3-dic-2026) y el Rio Mouro (7-dic-2026). Iván revisa y da el visto bueno antes de publicar.

## 1. Elegir la ruta
- Seguir el plan del proyecto (doc `claude/instagram-cimarreal.md`). Desde dic-2026: **dos rutas por semana, alternando una nueva y una antigua**. Eje de la cuenta: el reto de techos provinciales.
- Datos de la ruta: `data/rutas.json` del repo `ireal21/mis-rutas` (id de Wikiloc `i`, km `d`, desnivel `e`, dificultad `f`, fecha `t`, perfil de altitud `h`). Si la ruta es muy reciente y aún no está, sacar los datos de la página de Wikiloc (variable `mapData`, campo `geom`) y crear un rutas.json temporal con esa entrada.
- Abrir la ruta en el Chrome de Iván (Wikiloc no se lee con una descarga web simple). Enlace corto: `https://loc.wiki/t/<id>`.
- **Waypoints de Wikiloc:** leerlos de la página (`"waypoints":[…]`). Sus nombres sirven para los rótulos y la lista del mapa (p. ej. «Capela da Senhora da Vista»), y el primero suele ser la salida real.
- Nombre oficial de la ruta: buscar el folleto o la web oficial (p. ej. «PR 11 MLG Rio Mouro» de la Câmara de Melgaço).

## 2. Fotos
- **Movistar Cloud** (micloud.movistar.es, sesión abierta en el Chrome de Iván). Con la API `/sapi/media/picture?action=get&limit=2000&offset=N` se recorre todo (unas 74.000 fotos, no vienen ordenadas por fecha) y se filtra por fecha (`creationdate`, EXIF o nombre `PXL_AAAAMMDD`). Comprobar con el GPS de cada foto qué es de la ruta y qué no (el Rio Mouro tenía 34 fotos de Monção, de después).
- Iván se refiere a las fotos por los **3 últimos dígitos del id de Movistar**: ponerlos en las hojas de contactos.
- Las fotos en las que sale Iván suelen estar en el móvil de su pareja: si no aparecen en Movistar, pedirle que las pase por el chat.
- Originales también en `E:\COPIA DE TODO\Iván\Fotos\Rutas\<año>\<ruta>\` (el disco E: a veces no responde).
- **Descargas:** pedir permiso antes de cada una (nombre, origen y tamaño). Chrome bloquea varias descargas seguidas: hacer un solo .zip en el navegador (fotos reducidas a 1440×1920) y traerlo de Descargas con device_stage_files.

## 3. Selección y orden
- Enseñar primero una propuesta rápida (miniaturas 4:5 numeradas con los 3 dígitos) y ajustar con Iván.
- **Portada:** el **nombre oficial de la ruta en grande** (p. ej. «PR11 · RIO MOURO»), lugar arriba en versalitas («MELGAÇO · PORTUGAL») y debajo «Circular desde <salida> · <km>». Foto con cielo arriba para el título.
- **Alternar fotos sin nadie con fotos en las que salen ellos** (Iván o su pareja), empezando por una sin nadie después de la portada. Si no cuadra, quitar la foto más floja o dudosa.
- Privacidad: a la pareja solo de espaldas o sin que se le vea la cara. No decir dónde vive Iván.
- Rótulos cortos y comprobados (ubicación GPS de la foto, waypoints, folleto oficial). Si no es seguro qué es algo, preguntar.

## 4. Generar el carrusel
- `posts/<id>.json` (ver `posts/trilho-mouro.json`) y:
  `python3 tools/carrusel.py posts/<id>.json --fotos <carpeta> --rutas <rutas.json> --salida <carpeta>`
- **Mapa «El recorrido»** en una imagen propia, justo antes de la ficha (la ficha ya va llena): captura del mapa de Wikiloc de la ruta (satélite, track y waypoints) con la lista «PUNTOS DE PASO» y el crédito «Mapa: Wikiloc · Apple Maps».
  1. En la página de la ruta, el mapa es MapLibre: la instancia está en `document.querySelector('.wklmap').__vue__.$children[0].map`.
  2. Poner `.wklmap` fijo en 0,0 a 1080×1350, ocultar el perfil (`.--v2`) y los controles, `map.resize()` y `map.fitBounds(track, {padding: 330 arriba/abajo, 70 lados})`.
  3. Apartar el ratón y hacer dos capturas con `zoom` (salen a 1080×911): una con el mapa en top 0 y otra en top −439 px. Unirlas (filas 0-911 de la primera + 472-911 de la segunda).
  4. `python3 tools/mapa.py posts/<id>.json --wikiloc --base <captura.png> --salida <carpeta>/11_mapa.jpg` y renombrar la ficha para que vaya la última.
- El fondo de la ficha sale muy desenfocado: solo aporta color.
- Revisar cada imagen y comprobar que el QR se lee.

## 5. Texto
```
<emoji> <gancho con el dato fuerte>

<2-3 frases contando la ruta>

📏 <km> · ⛰️ +<desnivel> · <🟢/🟡/🔴> <dificultad>
⏱️ <tiempo>
📍 Salida: <salida real del track>, <lugar>

💡 Antes de ir
• <solo consejos prácticos importantes>

🗺️ Track en Wikiloc: loc.wiki/t/<id>
👉 Enlace directo en el perfil, en «Tracks»

<pregunta para comentar> 👇

<máximo 5 hashtags>
```
Comprobar con fuentes los datos actuales (tasas, reservas, longitud oficial): Iván pregunta de dónde salen.

## 6. Publicar o programar
- **instagram.com** (Chrome de Iván): admite hasta 20 imágenes, pero **no deja programar**.
  1. Cuenta activa @cimarreal → Crear → Publicación.
  2. `file_upload` admite 3,8 MB por llamada: subir las imágenes en dos tandas (la segunda por el botón de la galería del carrusel) a calidad 86.
  3. Recorte 4:5, Siguiente ×2, texto, lugar (elegir la sugerencia por su ref), etiqueta de IA y Facebook desactivados, Compartir.
- **Meta Business Suite** (business.facebook.com, entrada con «Continuar con Instagram»): **sí deja programar, pero como máximo 10 imágenes** por carrusel.
- Si hay que programar más de 10 imágenes, Iván prefirió mantenerlas y que lo publique Claude a la hora con un aviso programado en el chat (su ordenador y Chrome tienen que estar encendidos).
- Desde el navegador no se puede añadir música, cambiar la bio ni quitar fotos de un carrusel ya publicado.

## 7. Página «Tracks» (este repo)
1. Portada a 720×900 en `img/<id>.jpg`.
2. Nueva entrada **al principio** de `rutas.json`, con el enlace corto del track y el de la publicación.
3. `python3 build.py`, commit y push.
4. Comprobar en https://ireal21.github.io/cimarreal/ que el botón abre el track.

## 8. Cerrar
Guardar `posts/<id>.json` en el repo y actualizar el doc del proyecto (`claude/instagram-cimarreal.md`) con la publicación hecha y la siguiente del plan.
