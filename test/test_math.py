#!/usr/bin/env python3
"""Rechenwerk gegen mpmath: Zufallswerte je Funktion, Ausgabe mit 16 Stellen."""
import random, subprocess, os, sys
from mpmath import mp, mpf
import mpmath as M
mp.prec = 120
here = os.path.dirname(os.path.abspath(__file__))
random.seed(1)
U = dict(sq=1, cube=2, inv=3, sqrt=4, cbrt=5, x10=6, x2=7, exp=8, ln=9, log10=10, log2=11, fact=12,
         sin=13, cos=14, tan=15, asin=16, acos=17, atan=18, sinh=19, cosh=20, tanh=21, asinh=22,
         acosh=23, atanh=24)
def s(x): return M.nstr(mpf(x), 25, min_fixed=-30, max_fixed=30).replace('e+', 'e')
def parse(t):
    if t == 'ERR': return None
    return mpf(t)
def rnd(lo, hi): return mpf(repr(random.uniform(lo, hi)))
jobs = []
for i in range(150):
    a = rnd(-1e6, 1e6) * mpf(10) ** random.randint(-20, 20)
    b = rnd(-1e6, 1e6) * mpf(10) ** random.randint(-20, 20)
    a, b = mpf(s(a)), mpf(s(b))
    for f, g in (('add', a + b), ('sub', a - b), ('mul', a * b), ('div', a / b)):
        jobs.append((f, a, b, g))
    x = abs(a)
    jobs.append(('sqrt', x, None, M.sqrt(x)))
    jobs.append(('ln', x, None, M.log(x)))
    jobs.append(('log10', x, None, M.log10(x)))
    t = mpf(s(rnd(-700, 700))); jobs.append(('exp', t, None, M.exp(t)))
    v = mpf(s(rnd(-1000, 1000)))
    for f, g in (('sin', M.sin(v)), ('cos', M.cos(v)), ('tan', M.tan(v))): jobs.append((f, v, None, g))
    jobs.append(('sind', v, None, M.sin(M.radians(v))))
    y = mpf(s(rnd(-50, 50))); jobs.append(('atan', y, None, M.atan(y)))
    z = mpf(s(rnd(-1, 1)))
    for f, g in (('asin', M.asin(z)), ('acos', M.acos(z)), ('atanh', M.atanh(z))): jobs.append((f, z, None, g))
    h = mpf(s(rnd(-30, 30)))
    for f, g in (('sinh', M.sinh(h)), ('cosh', M.cosh(h)), ('tanh', M.tanh(h)), ('asinh', M.asinh(h)),
                 ('acosh', M.acosh(abs(h) + 1))):
        jobs.append((f, abs(h) + 1 if f == 'acosh' else h, None, g))
    p = mpf(s(rnd(0.01, 100))); q = mpf(s(rnd(-20, 20))); jobs.append(('pow', p, q, p ** q))
    g = mpf(s(rnd(-10, 60))); jobs.append(('fact', g, None, M.gamma(g + 1)))
    small = mpf(s(rnd(-1, 1))) * mpf(10) ** random.randint(-12, -1)
    for f, gg in (('sinh', M.sinh(small)), ('asinh', M.asinh(small)), ('atanh', M.atanh(small)), ('tanh', M.tanh(small))):
        jobs.append((f, small, None, gg))
for x, y, w in ((2, 10, 1024), (-2, 3, -8), (-8, mpf(1)/3, -2), (10, -2, mpf('0.01'))):
    jobs.append(('pow', mpf(x), mpf(s(y)), mpf(w)))
jobs += [('root', mpf(-27), mpf(3), mpf(-3)), ('root', mpf(16), mpf(4), mpf(2)),
         ('fact', mpf(170), None, M.factorial(170)), ('fact', mpf(1000), None, M.factorial(1000)),
         ('mul', mpf('1e2000'), mpf('3e2000'), mpf('3e4000')), ('div', mpf('1e-3000'), mpf('7e1000'), mpf(1)/7*mpf(10)**-4000)]
inp = ''
for f, a, b, g in jobs:
    fn = f if f in ('add', 'sub', 'mul', 'div', 'pow', 'root', 'sind') else str(U[f])
    inp += 'F|%s|%s%s\n' % (fn, s(a), '|' + s(b) if b is not None else '')
out = subprocess.run([os.path.join(here, 'harness')], input=inp, capture_output=True, text=True).stdout.split('\n')
worst = {}; bad = 0
for (f, a, b, g), o in zip(jobs, out):
    v = parse(o)
    if v is None:
        print('ERR', f, a, b); bad += 1; continue
    r = abs(v - g) / abs(g) if g != 0 else abs(v)
    worst[f] = max(worst.get(f, 0), r)
    if r > mpf('1e-14'):
        bad += 1; print('FAIL', f, M.nstr(a, 12), b and M.nstr(b, 12), o, M.nstr(g, 17), M.nstr(r, 3))
for k in sorted(worst): print('%-6s %s' % (k, M.nstr(worst[k], 3)))
print('Fehler:', bad)
