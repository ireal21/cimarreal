# Cómo preparamos y publicamos cada ruta en @cimarreal

Proceso afinado con la primera publicación (Piquinho, 1-dic-2026). Iván revisa y da el visto bueno antes de publicar.

## 1. Elegir la ruta
- Seguir el plan del proyecto (doc `claude/instagram-cimarreal.md`). Eje de la cuenta: el reto de techos provinciales. Alternar rutas duras y fáciles, y Galicia con fuera.
- Datos de la ruta: `data/rutas.json` del repo `ireal21/mis-rutas` (id de Wikiloc `i`, nombre `n`, km `d`, desnivel `e`, dificultad `f`, fecha `t`, perfil de altitud `h`).
- Descripción, tiempos y fotos de Wikiloc: abrir la ruta en el Chrome de Iván, porque Wikiloc no se puede leer con una descarga web simple. Enlace corto del track: botón «Comparte» → `https://loc.wiki/t/<id>` (sin el `?wa=sc`).

## 2. Fotos originales
- Están en `E:\COPIA DE TODO\Iván\Fotos\Rutas\<año>\<ruta>\` (Pixel de 50 MP y algunas de WhatsApp). Pedir acceso solo a la carpeta de esa ruta (Claude de escritorio conectado).
- Traerlas en tandas de hasta 50 archivos y 500 MB, y hacer hojas de contactos numeradas con la hora de cada foto.
- Elegir 6-8 fotos que cuenten la ruta en orden: portada → salida → subida → paisaje → cima → bajada o vistas.
  - Portada: Iván en el paisaje, con cielo arriba para el título.
  - Privacidad: que no se reconozca a quien le acompaña, salvo que Iván diga lo contrario. No decir dónde vive.

## 3. Generar el carrusel
- Crear `posts/<id>.json` (ver `posts/piquinho.json`) y ejecutar:
  `python3 tools/carrusel.py posts/<id>.json --fotos "<carpeta>" --rutas <mis-rutas>/data/rutas.json --salida <carpeta>`
- Sale: portada, fotos con rótulo y ficha técnica (datos, perfil de altitud, «Antes de ir», enlace corto y QR del track).
- Revisar cada imagen. Si un rótulo tapa algo importante, usar `"pos": "tl"` (arriba). Comprobar que el QR se lee y abre la ruta.

## 4. Texto
```
<emoji> <gancho con el dato fuerte>

<2-3 frases contando la ruta>

📏 <km> · ⛰️ +<desnivel> · <🟢/🟡/🔴> <dificultad>
⏱️ <tiempo>
📍 Salida: <lugar>

💡 Antes de ir
• <consejos prácticos>

🗺️ Track en Wikiloc: loc.wiki/t/<id>
👉 Enlace directo en el perfil, en «Tracks»

<pregunta para comentar> 👇

<máximo 5 hashtags>
```
Instagram solo admite 5 hashtags por publicación. Los enlaces del texto no se pueden pulsar (para eso hace falta Meta One Advanced, de pago).

## 5. Publicar (instagram.com en el Chrome de Iván)
1. Comprobar que la cuenta activa es @cimarreal.
2. Crear → Publicación. Subir todas las imágenes en una sola subida, en orden. Si pasan de 3,8 MB en total, recomprimirlas a calidad 86.
3. Recorte **4:5**. Siguiente, Siguiente.
4. Pegar el texto y elegir la ubicación de la lista. Dejar desactivado compartir en Facebook.
5. Compartir y comprobar en el perfil.

Desde el navegador no se puede: añadir música, cambiar los enlaces de la bio ni quitar fotos de un carrusel ya publicado (no se guarda). Eso lo hace Iván desde la app.

## 6. Página «Tracks» (este repo)
1. Portada a 720×900 en `img/<id>.jpg`.
2. Nueva entrada **al principio** de `rutas.json`, con el enlace corto del track y el de la publicación.
3. Ejecutar `python3 build.py`, hacer commit y push.
4. Comprobar en https://ireal21.github.io/cimarreal/ que el botón abre el track.

## 7. Cerrar
Actualizar el doc del proyecto (`claude/instagram-cimarreal.md`) con la publicación hecha y la siguiente del plan.
