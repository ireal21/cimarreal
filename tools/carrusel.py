#!/usr/bin/env python3
"""Genera el carrusel de Instagram de una ruta (4:5, 1080x1350) con el estilo de @cimarreal.

Uso:
  python3 tools/carrusel.py posts/<id>.json --fotos "<carpeta con las fotos originales>" \
      --rutas <ruta a mis-rutas/data/rutas.json> --salida <carpeta de salida>

Crea: 01_portada.jpg, 02..NN_foto.jpg y la ficha técnica final (con perfil de altitud,
«Antes de ir», enlace corto del track y QR). Ver posts/piquinho.json como ejemplo.
"""
import argparse, json, os
from pathlib import Path
from PIL import Image, ImageOps, ImageDraw, ImageFont, ImageFilter
import qrcode

W, H = 1080, 1350
FONTS = Path(__file__).parent / "fonts"
AMARILLO = (255, 196, 0)


def anton(s): return ImageFont.truetype(str(FONTS / "Anton-Regular.ttf"), s)
def inter(w, s): return ImageFont.truetype(str(FONTS / f"Inter-{w}.otf"), s)


def load(src, name, top=0.5, left=0.5):
    """Abre la foto, corrige la orientación y recorta a 4:5. top/left: qué parte conservar (0..1)."""
    im = Image.open(os.path.join(src, name)); im.draft("RGB", (2200, 2200))
    im = ImageOps.exif_transpose(im).convert("RGB")
    w, h = im.size
    if w / h > W / H:
        nw = int(h * W / H); x = int((w - nw) * left); im = im.crop((x, 0, x + nw, h))
    else:
        nh = int(w * H / W); y = int((h - nh) * top); im = im.crop((0, y, w, y + nh))
    return im.resize((W, H), Image.LANCZOS)


def spaced(d, xy, text, font, fill, spacing=0, center=False):
    widths = [d.textlength(c, font=font) for c in text]
    total = sum(widths) + spacing * (len(text) - 1)
    x, y = xy
    if center: x -= total / 2
    for c, cw in zip(text, widths):
        d.text((x, y), c, font=font, fill=fill); x += cw + spacing
    return total


def shadow_text(base, xy, text, font, fill=(255, 255, 255), spacing=0, center=False, blur=8, alpha=150):
    sh = Image.new("RGBA", base.size, (0, 0, 0, 0))
    spaced(ImageDraw.Draw(sh), (xy[0] + 2, xy[1] + 3), text, font, (0, 0, 0, alpha), spacing, center)
    base.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur)))
    spaced(ImageDraw.Draw(base), xy, text, font, fill, spacing, center)


def gradient(base, y0, y1, a0, a1, color=(8, 18, 32)):
    g = Image.new("RGBA", base.size, (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    for y in range(y0, y1):
        t = (y - y0) / max(1, y1 - y0)
        d.line([(0, y), (W, y)], fill=color + (int(a0 + (a1 - a0) * t),))
    base.alpha_composite(g)


def pill(base, text, pos="bl"):
    f = inter("SemiBold", 36); d = ImageDraw.Draw(base)
    padx, pady = 28, 18; bh = 36 + 2 * pady; bw = d.textlength(text, font=f) + 2 * padx
    x = 48; y = 48 if pos == "tl" else H - 48 - bh
    ov = Image.new("RGBA", base.size, (0, 0, 0, 0))
    ImageDraw.Draw(ov).rounded_rectangle((x, y, x + bw, y + bh), radius=bh / 2, fill=(10, 16, 24, 165))
    base.alpha_composite(ov)
    ImageDraw.Draw(base).text((x + padx, y + pady - 6), text, font=f, fill=(255, 255, 255))


def decode1(s):
    i = 0; v = 0; o = []
    while i < len(s):
        sh = 0; res = 0
        while True:
            b = ord(s[i]) - 63; i += 1; res |= (b & 31) << sh; sh += 5
            if b < 32: break
        v += ~(res >> 1) if res & 1 else res >> 1; o.append(v)
    return o


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("config"); ap.add_argument("--fotos", required=True)
    ap.add_argument("--rutas", required=True, help="data/rutas.json del repo mis-rutas")
    ap.add_argument("--salida", required=True)
    a = ap.parse_args()
    cfg = json.loads(Path(a.config).read_text(encoding="utf-8"))
    os.makedirs(a.salida, exist_ok=True)
    out = lambda img, n: img.convert("RGB").save(os.path.join(a.salida, n), quality=90, subsampling=0, optimize=True)

    # 1. Portada
    p = cfg["portada"]
    im = load(a.fotos, p["foto"], top=p.get("top", 0.5), left=p.get("left", 0.5)).convert("RGBA")
    gradient(im, 0, 560, 150, 0); gradient(im, H - 220, H, 0, 120)
    shadow_text(im, (W / 2, 96), p["lugar"], inter("SemiBold", 32), spacing=6, center=True)
    shadow_text(im, (W / 2, 140), p["titulo"], anton(p.get("tam_titulo", 220)), spacing=4, center=True, blur=14, alpha=170)
    shadow_text(im, (W / 2, 420), p["subtitulo"], inter("Bold", 52), center=True)
    f = inter("SemiBold", 30)
    shadow_text(im, (W - 48 - ImageDraw.Draw(im).textlength("@cimarreal", font=f), H - 80), "@cimarreal", f)
    out(im, "01_portada.jpg")

    # 2..N. Fotos con rótulo
    n = 2
    for ph in cfg["fotos"]:
        im = load(a.fotos, ph["foto"], top=ph.get("top", 0.5), left=ph.get("left", 0.5)).convert("RGBA")
        pos = ph.get("pos", "bl")
        if pos == "tl": gradient(im, 0, 260, 90, 0)
        else: gradient(im, H - 260, H, 0, 90)
        pill(im, ph["rotulo"], pos)
        out(im, f"{n:02d}_foto.jpg"); n += 1

    # Ficha técnica
    fi = cfg["ficha"]
    bg = load(a.fotos, fi["fondo"]).filter(ImageFilter.GaussianBlur(28)).convert("RGBA")
    bg.alpha_composite(Image.new("RGBA", (W, H), (8, 16, 28, 170)))
    d = ImageDraw.Draw(bg); M = 80
    d.text((M, 64), "FICHA TÉCNICA", font=anton(100), fill=(255, 255, 255))
    d.text((M, 202), fi["subtitulo"], font=inter("Medium", 34), fill=(255, 255, 255, 220))
    d.line([(M, 266), (W - M, 266)], fill=(255, 255, 255, 90), width=2)
    colw = (W - 2 * M) / 2
    for i, (lab, val, sub) in enumerate(fi["datos"][:6]):
        x = M + (i % 2) * colw; y = 290 + (i // 2) * 136
        spaced(d, (x, y), lab, inter("SemiBold", 23), (255, 255, 255, 170), spacing=3)
        big = len(val) < 12
        d.text((x, y + 32), val, font=inter("Bold", 48 if big else 38), fill=(255, 255, 255))
        if sub: d.text((x, y + 32 + (58 if big else 48)), sub, font=inter("Regular", 25), fill=(255, 255, 255, 170))

    # Perfil de altitud (campo «h» de rutas.json)
    pf = fi["perfil"]
    ruta = next(r for r in json.load(open(a.rutas, encoding="utf-8"))["rutas"] if r["i"] == str(pf["wikiloc_id"]))
    h = decode1(ruta["h"])
    cx0, cx1, cy0, cy1 = M, W - M, 778, 900
    lo = min(h) - 0.08 * (max(h) - min(h)); hi = max(h) + 0.08 * (max(h) - min(h))
    pts = [(cx0 + (cx1 - cx0) * k / (len(h) - 1), cy1 - (cy1 - cy0) * (e - lo) / (hi - lo)) for k, e in enumerate(h)]
    spaced(d, (M, 712), "PERFIL", inter("SemiBold", 23), (255, 255, 255, 170), spacing=3)
    ov = Image.new("RGBA", bg.size, (0, 0, 0, 0))
    ImageDraw.Draw(ov).polygon(pts + [(cx1, cy1), (cx0, cy1)], fill=(255, 255, 255, 55))
    bg.alpha_composite(ov); d = ImageDraw.Draw(bg)
    d.line(pts, fill=(255, 255, 255), width=5, joint="curve")
    d.line([(cx0, cy1), (cx1, cy1)], fill=(255, 255, 255, 110), width=2)
    kmax = max(range(len(h)), key=lambda k: h[k]); px, py = pts[kmax]
    d.ellipse((px - 9, py - 9, px + 9, py + 9), fill=AMARILLO)
    f = inter("Bold", 26); lw = d.textlength(pf["etiqueta_cima"], font=f)
    d.text((min(max(px - lw / 2, M), W - M - lw), py - 44), pf["etiqueta_cima"], font=f, fill=(255, 255, 255))
    f = inter("Medium", 23)
    d.text((cx0, cy1 + 8), pf["inicio"], font=f, fill=(255, 255, 255, 170))
    d.text((cx1 - d.textlength(pf["fin"], font=f), cy1 + 8), pf["fin"], font=f, fill=(255, 255, 255, 170))

    # Antes de ir (máximo 2 líneas cortas)
    spaced(d, (M, 962), "ANTES DE IR", inter("SemiBold", 23), AMARILLO, spacing=3)
    for k, tip in enumerate(fi["antes_de_ir"][:2]):
        y = 996 + k * 42
        d.ellipse((M, y + 12, M + 9, y + 21), fill=(255, 255, 255))
        d.text((M + 22, y), tip, font=inter("Medium", 29), fill=(255, 255, 255))
    d.line([(M, 1098), (W - M, 1098)], fill=(255, 255, 255, 90), width=2)

    # Track: enlace corto + QR
    q = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, box_size=10, border=2)
    q.add_data(fi["track"]); q.make(fit=True)
    qr = q.make_image(fill_color=(30, 40, 51), back_color=(255, 255, 255)).convert("RGBA").resize((180, 180), Image.NEAREST)
    bg.alpha_composite(qr, (W - M - 180, 1124)); d = ImageDraw.Draw(bg)
    spaced(d, (M, 1130), "TRACK EN WIKILOC", inter("SemiBold", 23), AMARILLO, spacing=3)
    d.text((M, 1164), fi["track"].replace("https://", ""), font=inter("Bold", 40), fill=(255, 255, 255))
    d.text((M, 1222), "Escanea el QR o abre «Tracks»", font=inter("Medium", 27), fill=(255, 255, 255, 215))
    d.text((M, 1258), "en el perfil de @cimarreal", font=inter("Medium", 27), fill=(255, 255, 255, 215))
    out(bg, f"{n:02d}_ficha.jpg")
    print("Generadas", n, "imágenes en", a.salida)


if __name__ == "__main__":
    main()
