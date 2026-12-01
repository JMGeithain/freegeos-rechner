#!/usr/bin/env python3
"""icon/rechner.pcx (64x40, Schwarz = durchsichtig) -> GEOS-Moniker.
Erzeugt quelle-utf8/ricon.goh: groß 64x40, normal 48x30, klein 32x20 und
Werkzeug 15x15 (alle 4 Bit mit Maske).
Aufruf:  python3 pcx2goc.py ../icon/rechner.pcx ../quelle-utf8/ricon.goh"""
import sys
from PIL import Image

GEOS = [(0,0,0),(0,0,170),(0,170,0),(0,170,170),(170,0,0),(170,0,170),(170,85,0),
        (170,170,170),(85,85,85),(85,85,255),(85,255,85),(85,255,255),(255,85,85),
        (255,85,255),(255,255,85),(255,255,255)]


def near(c):
    return min(range(16), key=lambda i: sum((a - b) ** 2 for a, b in zip(c, GEOS[i])))


def scaled(src, w, h):
    """Bild und Maske (Schwarz = durchsichtig) auf w x h verkleinern."""
    rgb = src.convert('RGB')
    mask = Image.new('L', rgb.size)
    mask.putdata([0 if p == (0, 0, 0) else 255 for p in rgb.getdata()])
    if (w, h) != rgb.size:
        # Farbe nur aus sichtbaren Punkten mitteln
        rgba = rgb.copy()
        rgba.putalpha(mask)
        rgba = rgba.resize((w, h), Image.BOX)
        mask = mask.resize((w, h), Image.BOX)
        rgb = Image.new('RGB', (w, h))
        for y in range(h):
            for x in range(w):
                r, g, b, a = rgba.getpixel((x, y))
                rgb.putpixel((x, y), (r, g, b) if a == 0 else
                             tuple(min(255, int(c * 255 / a)) for c in (r, g, b)))
    return rgb, mask


def bitmap(rgb, mask):
    """4 Bit + Maske, unkomprimiert: je Zeile Maske, dann Punkte"""
    w, h = rgb.size
    out = []
    for y in range(h):
        vis = [mask.getpixel((x, y)) >= 128 for x in range(w)]
        idx = [near(rgb.getpixel((x, y))) if vis[x] else 0 for x in range(w)]
        for x in range(0, w, 8):
            b = 0
            for k in range(8):
                if x + k < w and vis[x + k]:
                    b |= 0x80 >> k
            out.append(b)
        for x in range(0, w, 2):
            a = idx[x]
            b = idx[x + 1] if x + 1 < w else 0
            out.append((a << 4) | b)
    return out


def fmt(d, ind='\t\t'):
    return ',\n'.join(ind + ', '.join('0x%02x' % v for v in d[i:i + 16])
                      for i in range(0, len(d), 16))


def moniker(name, size, style, w, h, d):
    return ('@visMoniker %s = {\n    size = %s;\n    style = %s;\n    aspectRatio = normal;\n'
            '    color = color4;\n    cachedSize = %d, %d;\n    gstring {\n'
            '\tGSDrawBitmapAtCP(%d),\n\tBitmap(%d, %d, BMC_UNCOMPACTED, (BMF_4BIT | BMT_MASK)),\n'
            '%s,\n\tGSEndString()\n    }\n}\n\n') % (name, size, style, w, h, len(d) + 6, w, h, fmt(d))


src, dst = sys.argv[1], sys.argv[2]
im = Image.open(src)
parts = ['/* Erzeugt von tools/pcx2goc.py aus icon/rechner.pcx */\n\n']
for name, size, style, w, h in (('RLargeIconMoniker', 'large', 'icon', 64, 40),
                                ('RSmallIconMoniker', 'standard', 'icon', 48, 30),
                                ('RTinyIconMoniker', 'tiny', 'icon', 32, 20)):
    parts.append(moniker(name, size, style, w, h, bitmap(*scaled(im, w, h))))
# Werkzeug 15x15: Rechner aus der Mitte des Bildes
tool = im.convert('RGB').crop((12, 0, 52, 40))
parts.append('/* Werkzeug-Icon 15x15 - aus dem PCX verkleinert; im Icon-Editor\n'
             ' * nachbessern und diesen Moniker ersetzen. */\n')
parts.append(moniker('RMiniIconMoniker', 'tiny', 'tool', 15, 15, bitmap(*scaled(tool, 15, 15))))
open(dst, 'w').write(''.join(parts))
print('Icons geschrieben:', dst)
