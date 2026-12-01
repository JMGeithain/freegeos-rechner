#!/usr/bin/env python3
"""Programmsymbol des Rechners nach dem Vorbild des iPhone-Rechner-Icons:
hellgraue Kachel, schwarzer Rechner, helle Anzeige, 3 x 3 runde Tasten,
rechte Spalte orange. Gezeichnet Punkt für Punkt in den 16 GEOS-Farben.

Erzeugt quelle-utf8/ricon.goh (groß 64x40, normal 48x30, klein 32x20,
Werkzeug 15x15 - alle 4 Bit mit Maske), icon/rechner-64x40.pcx zum
Nachbearbeiten im Icon-Editor und icon/vorschau.png.
Aufruf:  python3 make_icon.py"""
import os
from PIL import Image

here = os.path.dirname(os.path.abspath(__file__))
GEOS = [(0,0,0),(0,0,170),(0,170,0),(0,170,170),(170,0,0),(170,0,170),(170,85,0),
        (170,170,170),(85,85,85),(85,85,255),(85,255,85),(85,255,255),(255,85,85),
        (255,85,85),(255,255,85),(255,255,255)]
GEOS[13] = (255, 85, 255)
T = -1                       # durchsichtig
BLACK, BROWN, LGRAY, DGRAY, LRED, YELLOW, WHITE = 0, 6, 7, 8, 12, 14, 15
ORANGE = LRED                # 16 Farben haben kein Orange: Hellrot wirkt am ehesten so

CIRCLES = {
    5: ['.###.', '#####', '#####', '#####', '.###.'],
    4: ['.##.', '####', '####', '.##.'],
    3: ['###', '###', '###'],
    2: ['##', '##'],
}


def rrect(img, x0, y0, w, h, r, c):
    """gefülltes Rechteck mit runden Ecken (Radius r in Punkten)"""
    for y in range(h):
        for x in range(w):
            dx = max(r - x - 1, x - (w - r), 0)
            dy = max(r - y - 1, y - (h - r), 0)
            if dx * dx + dy * dy <= r * r - r // 2:
                img[y0 + y][x0 + x] = c


def blob(img, x0, y0, d, c):
    for y, row in enumerate(CIRCLES[d]):
        for x, ch in enumerate(row):
            if ch == '#':
                img[y0 + y][x0 + x] = c


def icon(W, H, tile, tr, body, br, disp, btn, gap, top, dgap, tool=False):
    """W x H Bild; Kachel tile x tile mittig; Rechner body=(b, h) in der Kachel"""
    img = [[T] * W for _ in range(H)]
    tx, ty = (W - tile) // 2, (H - tile) // 2
    if not tool:
        rrect(img, tx, ty, tile, tile, tr, LGRAY)
    # Rechnergröße aus Tasten, Rand m und Anzeige
    m, bottom = body
    bw = 3 * btn + 2 * gap + 2 * m
    bh = top + disp + dgap + 3 * btn + 2 * gap + bottom
    bx, by = (W - bw) // 2, (H - bh) // 2
    rrect(img, bx, by, bw, bh, br, BLACK)
    # Anzeige
    dx0, dy0 = bx + m, by + top
    for y in range(disp):
        for x in range(bw - 2 * m):
            img[dy0 + y][dx0 + x] = LGRAY
    # Tasten 3 x 3
    y = dy0 + disp + dgap
    for r in range(3):
        for c in range(3):
            blob(img, dx0 + c * (btn + gap), y + r * (btn + gap), btn,
                 ORANGE if c == 2 else DGRAY)
    return img


SIZES = [
    # name, groesse, stil, W, H, Kachel, Radius, Rechner, Radius, Anzeige, Taste, Abstand, oben, Abstand Anzeige
    # name, groesse, stil, W, H, Kachel, Radius, (Rand, unten), Radius, Anzeige, Taste, Abstand, oben, Abstand Anzeige
    ('RLargeIconMoniker', 'large', 'icon', 64, 40, 40, 9, (3, 3), 3, 6, 5, 1, 3, 3),
    ('RSmallIconMoniker', 'standard', 'icon', 48, 30, 30, 7, (2, 2), 2, 4, 4, 1, 2, 2),
    ('RTinyIconMoniker', 'tiny', 'icon', 32, 20, 20, 5, (2, 2), 2, 3, 2, 1, 2, 1),
    ('RMiniIconMoniker', 'tiny', 'tool', 15, 15, 15, 0, (2, 1), 2, 2, 2, 1, 1, 1),
]


def bitmap(img):
    W, H = len(img[0]), len(img)
    out = []
    for row in img:
        for x in range(0, W, 8):
            b = 0
            for k in range(8):
                if x + k < W and row[x + k] != T:
                    b |= 0x80 >> k
            out.append(b)
        for x in range(0, W, 2):
            a = max(row[x], 0)
            b = max(row[x + 1], 0) if x + 1 < W else 0
            out.append((a << 4) | b)
    return out


def fmt(d):
    return ',\n'.join('\t\t' + ', '.join('0x%02x' % v for v in d[i:i + 16])
                      for i in range(0, len(d), 16))


def to_image(img, bg=(255, 255, 255)):
    W, H = len(img[0]), len(img)
    im = Image.new('RGB', (W, H), bg)
    for y in range(H):
        for x in range(W):
            if img[y][x] != T:
                im.putpixel((x, y), GEOS[img[y][x]])
    return im


parts = ['/* Erzeugt von tools/make_icon.py - Rechner-Symbol nach dem iPhone-Icon */\n\n']
imgs = []
for name, size, style, W, H, *p in SIZES:
    img = icon(W, H, *p, tool=(style == 'tool'))
    imgs.append(img)
    d = bitmap(img)
    parts.append('@visMoniker %s = {\n    size = %s;\n    style = %s;\n    aspectRatio = normal;\n'
                 '    color = color4;\n    cachedSize = %d, %d;\n    gstring {\n'
                 '\tGSDrawBitmapAtCP(%d),\n\tBitmap(%d, %d, BMC_UNCOMPACTED, (BMF_4BIT | BMT_MASK)),\n'
                 '%s,\n\tGSEndString()\n    }\n}\n\n' % (name, size, style, W, H, len(d) + 6, W, H, fmt(d)))
open(os.path.join(here, '..', 'quelle-utf8', 'ricon.goh'), 'w').write(''.join(parts))

# PCX des großen Symbols (Schwarz = durchsichtig wie beim GeoWorks-1-Icon nicht
# möglich, da der Rechner schwarz ist: durchsichtig = Weiß)
pal = Image.new('P', (64, 40))
flat = []
for c in GEOS:
    flat += list(c)
pal.putpalette(flat + [0] * (768 - len(flat)))
pal.putdata([15 if v == T else v for row in imgs[0] for v in row])
pal.save(os.path.join(here, '..', 'icon', 'rechner-64x40.pcx'))

# Vorschau: alle Größen, 4fach, auf Weiß und auf Grau
row = []
for bg in ((255, 255, 255), (170, 170, 170)):
    ims = [to_image(i, bg).resize((len(i[0]) * 4, len(i) * 4), Image.NEAREST) for i in imgs]
    w = sum(i.width for i in ims) + 20 * len(ims)
    canvas = Image.new('RGB', (w, 170), bg)
    x = 10
    for i in ims:
        canvas.paste(i, (x, 5))
        x += i.width + 20
    row.append(canvas)
prev = Image.new('RGB', (row[0].width, 340))
prev.paste(row[0], (0, 0))
prev.paste(row[1], (0, 170))
prev.save(os.path.join(here, '..', 'icon', 'vorschau.png'))
print('ricon.goh, rechner-64x40.pcx und vorschau.png geschrieben')
