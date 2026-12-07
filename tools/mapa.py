"""Diapositiva «El recorrido»: mapa topográfico con el track y puntos numerados.

Uso:
  python3 tools/mapa.py posts/<id>.json --base mapa.jpg --salida carpeta/NN_mapa.jpg [--sin-puntos]

La base es un recorte 4:5 de teselas OpenTopoMap (zoom z) con el track ya dibujado,
generado en el navegador. Su esquina superior izquierda está en el píxel mundial
(x0, y0) a ese zoom; con eso se colocan los puntos.
"""
import argparse, json, math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

FONTS = Path(__file__).parent / "fonts"
W, H = 1080, 1350
AMARILLO = (255, 210, 63)
OSCURO = (30, 40, 51)


def anton(s): return ImageFont.truetype(str(FONTS / "Anton-Regular.ttf"), s)
def inter(w, s): return ImageFont.truetype(str(FONTS / f"Inter-{w}.otf"), s)


def px(lat, lon, z):
    n = 256 * 2 ** z
    s = math.sin(math.radians(lat))
    return (lon + 180) / 360 * n, (0.5 - math.log((1 + s) / (1 - s)) / (4 * math.pi)) * n


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("config"); ap.add_argument("--base", required=True); ap.add_argument("--salida", required=True)
    ap.add_argument("--sin-puntos", action="store_true", help="la base ya trae los puntos dibujados")
    ap.add_argument("--wikiloc", action="store_true",
                    help="la base es una captura 1080x1350 del mapa de Wikiloc con track y waypoints")
    a = ap.parse_args()
    cfg = json.loads(Path(a.config).read_text(encoding="utf-8"))["mapa"]
    if a.wikiloc:
        return wikiloc(cfg, a)

    base = Image.open(a.base).convert("RGB")
    k = W / base.width
    im = base.resize((W, H), Image.LANCZOS).convert("RGBA")

    # Bandas oscuras arriba y abajo para el texto
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    top, bot = cfg.get("banda_sup", 230), cfg.get("banda_inf", 330)
    if not a.sin_puntos:
        d.rectangle((0, 0, W, top), fill=(8, 16, 28, 175))
        d.rectangle((0, H - bot, W, H), fill=(8, 16, 28, 175))
    im.alpha_composite(ov); d = ImageDraw.Draw(im)

    M = 64
    d.text((M, 40), "EL RECORRIDO", font=anton(92), fill=(255, 255, 255))
    d.text((M, 160), cfg["subtitulo"], font=inter("Medium", 32), fill=(255, 255, 255, 230))

    # Puntos numerados sobre el mapa
    if not a.sin_puntos:
        z, x0, y0 = cfg["z"], cfg["x0"], cfg["y0"]
        r = 24
        for p in cfg["puntos"]:
            x, y = px(p["lat"], p["lon"], z)
            x, y = (x - x0) * k, (y - y0) * k
            d.ellipse((x - r, y - r, x + r, y + r), fill=AMARILLO, outline=OSCURO, width=4)
            f = inter("Bold", 26); t = p["n"]
            d.text((x - d.textlength(t, font=f) / 2, y - 16), t, font=f, fill=OSCURO)

    # Leyenda en dos columnas
    y0l = H - bot + 34; colw = (W - 2 * M) / 2
    for i, p in enumerate(cfg["puntos"]):
        x = M + (i % 2) * colw; y = y0l + (i // 2) * 62
        d.ellipse((x, y, x + 40, y + 40), fill=AMARILLO)
        f = inter("Bold", 22); t = p["n"]
        d.text((x + 20 - d.textlength(t, font=f) / 2, y + 7), t, font=f, fill=OSCURO)
        d.text((x + 56, y + 3), p["texto"], font=inter("SemiBold", 28), fill=(255, 255, 255))
    f = inter("Medium", 20)
    t = "Mapa: © OpenStreetMap · OpenTopoMap (CC-BY-SA)"
    d.text((W - M - d.textlength(t, font=f), H - 40), t, font=f, fill=(255, 255, 255, 180))
    im.convert("RGB").save(a.salida, quality=90, subsampling=0, optimize=True)
    print("Mapa en", a.salida)


def wikiloc(cfg, a):
    """Captura del mapa de Wikiloc (satélite, track y waypoints) con cabecera y lista de puntos de paso."""
    im = Image.open(a.base).convert("RGB").resize((W, H), Image.LANCZOS).convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    top, bot = cfg.get("banda_sup", 240), cfg.get("banda_inf", 330)
    for y in range(top + 60):  # degradado arriba
        al = 200 if y < top else int(200 * (1 - (y - top) / 60))
        d.line([(0, y), (W, y)], fill=(8, 16, 28, al))
    for y in range(H - bot - 60, H):  # degradado abajo
        al = 200 if y >= H - bot else int(200 * (y - (H - bot - 60)) / 60)
        d.line([(0, y), (W, y)], fill=(8, 16, 28, al))
    im.alpha_composite(ov); d = ImageDraw.Draw(im)
    M = 64
    d.text((M, 40), "EL RECORRIDO", font=anton(92), fill=(255, 255, 255))
    d.text((M, 160), cfg["subtitulo"], font=inter("Medium", 32), fill=(255, 255, 255, 230))
    # Puntos de paso (waypoints de Wikiloc), en orden y en dos columnas
    y0 = H - bot + 22
    d.text((M, y0), "PUNTOS DE PASO", font=inter("SemiBold", 23), fill=AMARILLO)
    pts = cfg["puntos_paso"]; filas = (len(pts) + 1) // 2; colw = (W - 2 * M) / 2
    for i, t in enumerate(pts):
        x = M + (i // filas) * colw; y = y0 + 40 + (i % filas) * 52
        d.ellipse((x + 4, y + 12, x + 20, y + 28), fill=AMARILLO)
        d.text((x + 34, y + 2), t, font=inter("SemiBold", 26), fill=(255, 255, 255))
    f = inter("Medium", 19); t = cfg.get("credito", "Mapa: Wikiloc · Apple Maps")
    d.text((W - 100 - d.textlength(t, font=f), H - 36), t, font=f, fill=(255, 255, 255, 200))
    im.convert("RGB").save(a.salida, quality=90, subsampling=0, optimize=True)
    print("Mapa (Wikiloc) en", a.salida)


if __name__ == "__main__":
    main()
