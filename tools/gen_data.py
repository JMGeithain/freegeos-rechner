#!/usr/bin/env python3
"""Erzeugt Rechner/rdata.goh (Konstanten, Einheiten, Tastenlage) und
Rechner/rstrings.goh (Kategorie- und Einheitennamen als Chunks fuer den
ResEdit). Uebernommen aus tools/gen_consts.py des GeoWorks-1-Rechners.
Benoetigt mpmath."""
import os, sys
from mpmath import mp, mpf, pi, e, log, sqrt, floor
mp.prec = 200
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here)
from units import CATEGORIES

out_dir = os.path.join(here, '..', 'Rechner')


def geos(t):
    """Text als C-String im GEOS-Zeichensatz, nur ASCII: Umlaute als \\xHH
    (bei folgender Hex-Ziffer wird der String geteilt: \"Fl\\x8a\" \"che\")."""
    out = ''
    for i, c in enumerate(t):
        if ord(c) < 128:
            out += c
            continue
        out += '\\x%02x' % c.encode('mac_roman')[0]
        if i + 1 < len(t) and t[i + 1] in '0123456789abcdefABCDEF':
            out += '" "'
    return '"' + out + '"'



def dec(x, n=22):
    """Zahl als Dezimaltext mit n signifikanten Stellen (Punkt, e)."""
    return mp.nstr(mpf(x), n, min_fixed=-4, max_fixed=20).replace('E', 'e')


L = ['/* Erzeugt von tools/gen_data.py - nicht von Hand aendern */', '']

# ---------------------------------------------------------------- Konstanten
pio2 = pi / 2
M = int(floor(pio2 * 2 ** 31))          # pi/2 mit 32 Bit (exakt darstellbar)
hi = mpf(M) / 2 ** 31
LN2M = int(floor(log(2) * 2 ** 40))     # ln 2 mit 40 Bit (exakt darstellbar)
ln2hi = mpf(LN2M) / 2 ** 40
C = [
    ('C_PI', pi), ('C_E', e), ('C_PIO2LO', pio2 - hi), ('C_TWOOPI', 2 / pi),
    ('C_PI180', pi / 180), ('C_D180PI', 180 / pi), ('C_INVLN10', 1 / log(10)),
    ('C_INVLN2', 1 / log(2)), ('C_HLN2PI', log(2 * pi) / 2),
    ('C_273', mpf('273.15')), ('C_1P8', mpf('1.8')), ('C_459', mpf('459.67')),
    ('C_ST1', mpf(1) / 12), ('C_ST3', mpf(-1) / 360), ('C_ST5', mpf(1) / 1260),
    ('C_ST7', mpf(-1) / 1680), ('C_ST9', mpf(1) / 1188),
    ('C_LN2LO', log(2) - ln2hi), ('C_SQRT2', sqrt(2)), ('C_TAN15', mp.tan(pi / 12)),
    ('C_SQRT3', sqrt(3)), ('C_PI6', pi / 6), ('C_PIO2', pi / 2),
]
for i, (n, v) in enumerate(C):
    L.append('#define %-10s %d' % (n, i))
L.append('#define CONSTANT_COUNT %d' % len(C))
L.append('/* pi/2 = PIO2HI_M / 2^31 + C_PIO2LO */')
L.append('#define PIO2HI_M 0x%08lXUL' % M)
L.append('/* ln 2 = LN2HI_W / 2^40 + C_LN2LO (LN2HI_W: 3 Woerter, niedrigstes zuerst) */')
L.append('#define LN2HI_W0 0x%04X' % (LN2M & 0xffff))
L.append('#define LN2HI_W1 0x%04X' % ((LN2M >> 16) & 0xffff))
L.append('#define LN2HI_W2 0x%04X' % (LN2M >> 32))
L.append('static const char * const constantTexts[CONSTANT_COUNT] = {')
for n, v in C:
    L.append('    "%s",' % dec(v))
L.append('};')
L.append('')

# ---------------------------------------------------------------- Einheiten
units = [u for c in CATEGORIES for u in c['units']]
L.append('#define CATEGORY_COUNT %d' % len(CATEGORIES))
L.append('#define UNIT_COUNT %d' % len(units))
L.append('/* erste Einheit, Anzahl, Temperatur? */')
L.append('static const byte categoryTable[CATEGORY_COUNT][3] = {')
gi = 0
for c in CATEGORIES:
    L.append('    { %d, %d, %d },   /* %s */' % (gi, len(c['units']), 1 if c['id'] == 'temp' else 0, c['id']))
    gi += len(c['units'])
L.append('};')
L.append('/* Faktor zur Basiseinheit: Wert * Faktor = Basis */')
L.append('static const char * const unitFactors[UNIT_COUNT] = {')
for c in CATEGORIES:
    for u in c['units']:
        L.append('    "%s",   /* %s %s */' % (dec(mpf(u['f'])), c['id'], u['id']))
L.append('};')
L.append('')

# ---------------------------------------------------------------- Tasten
K = {str(i): i for i in range(10)}
K.update({',': 10, '+': 11, '-': 12, '*': 13, '/': 14, '=': 15, 'AC': 16, 'NEG': 17, '%': 18,
          '(': 19, ')': 20, 'mc': 21, 'm+': 22, 'm-': 23, 'mr': 24, '2nd': 25, 'x2': 26, 'x3': 27,
          'xy': 28, 'ex': 29, '10x': 30, 'inv': 31, 'sqrt': 32, 'cbrt': 33, 'yroot': 34, 'ln': 35,
          'log': 36, 'fact': 37, 'sin': 38, 'cos': 39, 'tan': 40, 'e': 41, 'EE': 42, 'rad': 43,
          'sinh': 44, 'cosh': 45, 'tanh': 46, 'pi': 47, 'rand': 48, 'bs': 49,
          'catp': 50, 'catn': 51, 'fromp': 52, 'fromn': 53, 'top': 54, 'ton': 55, 'swap': 56})
KEY_STYLE_NUMBER, KEY_STYLE_FUNCTION, KEY_STYLE_OPERATOR, KEY_STYLE_SCIENTIFIC, KEY_STYLE_SMALL = 0, 1, 2, 3, 4


def style(k):
    if k in ('AC', 'NEG', '%'): return KEY_STYLE_FUNCTION
    if k in ('/', '*', '-', '+', '='): return KEY_STYLE_OPERATOR
    if k in K and K[k] <= 10: return KEY_STYLE_NUMBER
    return KEY_STYLE_SCIENTIFIC


std_rows = [['AC', 'NEG', '%', '/'], ['7', '8', '9', '*'], ['4', '5', '6', '-'],
            ['1', '2', '3', '+'], ['0', None, ',', '=']]
std = []
for ri, row in enumerate(std_rows):
    for ci, k in enumerate(row):
        if k is None: continue
        x, y = 232 + 46 * ci, 58 + 44 * ri
        std.append((x, y, 84 if k == '0' else 38, 38, k, style(k)))
sci_rows = [['(', ')', 'mc', 'm+', 'm-', 'mr', 'AC', 'NEG', '%', '/'],
            ['2nd', 'x2', 'x3', 'xy', 'ex', '10x', '7', '8', '9', '*'],
            ['inv', 'sqrt', 'cbrt', 'yroot', 'ln', 'log', '4', '5', '6', '-'],
            ['fact', 'sin', 'cos', 'tan', 'e', 'EE', '1', '2', '3', '+'],
            ['rad', 'sinh', 'cosh', 'tanh', 'pi', 'rand', '0', None, ',', '=']]
sci = []
for ri, row in enumerate(sci_rows):
    for ci, k in enumerate(row):
        if k is None: continue
        x, y = 12 + 40 * ci, 106 + 34 * ri
        sci.append((x, y, 76 if k == '0' else 36, 30, k, style(k)))
conv = list(std) + [
    (8, 74, 24, 24, 'catp', KEY_STYLE_SMALL), (194, 74, 24, 24, 'catn', KEY_STYLE_SMALL),
    (8, 120, 24, 24, 'fromp', KEY_STYLE_SMALL), (194, 120, 24, 24, 'fromn', KEY_STYLE_SMALL),
    (8, 188, 24, 24, 'top', KEY_STYLE_SMALL), (194, 188, 24, 24, 'ton', KEY_STYLE_SMALL),
    (63, 250, 100, 24, 'swap', KEY_STYLE_FUNCTION)]


def emit(name, entries):
    L.append('#define %s_COUNT %d' % (name.upper(), len(entries)))
    L.append('static const KeyDefinition %s[%d] = {' % (name, len(entries)))
    for x, y, w, h, k, st in entries:
        L.append('    { %d, %d, %d, %d, %d, %d },' % (x, y, w, h, K[k], st))
    L.append('};')


emit('layoutStandard', std)
emit('layoutScientific', sci)
emit('layoutConversion', conv)
open(os.path.join(out_dir, 'rdata.goh'), 'w', encoding='ascii').write('\n'.join(L) + '\n')

# ---------------------------------------------------------------- Namen
S = ['/* Erzeugt von tools/gen_data.py - nicht von Hand aendern.',
     ' * Je Kategorie ein Chunk: "Kategorie|Einheit|Einheit|...".',
     ' * In Einheitennamen steht ^ fuer Hochstellung (m^2). */']
for c in CATEGORIES:
    names = [c['name']] + [u['name'] for u in c['units']]
    S.append('@chunk char StrCat_%s[] = %s;' % (c['id'], geos('|'.join(names))))
open(os.path.join(out_dir, 'rstrings.goh'), 'w', encoding='ascii').write('\n'.join(S) + '\n')
L2 = ['/* Erzeugt von tools/gen_data.py */', 'static void', 'InitCatChunks(void)', '{']
for i, c in enumerate(CATEGORIES):
    L2.append('    categoryTextChunks[%d] = @StrCat_%s;' % (i, c['id']))
L2.append('}')
open(os.path.join(out_dir, 'rcats.goh'), 'w', encoding='ascii').write('\n'.join(L2) + '\n')
print('rdata.goh: %d Konstanten, %d Kategorien, %d Einheiten, Tasten %d/%d/%d'
      % (len(C), len(CATEGORIES), len(units), len(std), len(sci), len(conv)))
