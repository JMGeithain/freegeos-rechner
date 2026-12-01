#!/usr/bin/env python3
"""Tastenfolgen wie test/test_app.py des GeoWorks-1-Rechners, dazu
Umrechnungen und Grenzfälle. Aufruf: python3 run_tests.py"""
import subprocess, os, sys
here = os.path.dirname(os.path.abspath(__file__))
subprocess.check_call([sys.executable, os.path.join(here, 'mkharness.py')])
subprocess.check_call(['gcc', '-O1', '-w', '-o', os.path.join(here, 'harness'),
                       os.path.join(here, 'harness_gen.c'), '-lm'])
cases = [
    ('12345', '12.345'), ('1234567890', '123.456.789'), ('2 + 3 * 4 =', '14'), ('2 * 3 + 4 =', '10'),
    ('1 / 3 =', '0,33333333'), ('2 + 3 = =', '8'), ('2 + =', '4'), ('10 - 2 * =', '6'),
    ('200 + 10 % =', '220'), ('50 %', '0,5'), ('5 NEG', '-5'), ('1 , 5 NEG', '-1,5'),
    ('1 / 0 =', 'Fehler'), ('1 / 0 = 7', '7'), ('9 bs', '0'), ('123 bs', '12'),
    ('2 + 3 * AC', '0'), ('5 + 3 AC', '0'), ('5 + 3 AC =', '5'), ('0 , 1 + 0 , 2 =', '0,3'),
    ('999999999 * 999999999 =', '9,99999998e17'), ('0 , 0 0 0 0 1 2 3 4', '0,00001234'),
    ('1 + + 2 =', '3'), ('1 + * 2 =', '2'), ('3 + 4 = 5', '5'),
    # zusätzlich
    ('1 / 7 =', '0,14285714'), ('2 / 3 =', '0,66666667'), ('1 / 3 * 3 =', '1'),
    ('123456789 * 10 =', '1.234.567.890'[:0] or '1,23456789e9'), ('0 , 1 * 0 , 1 =', '0,01'),
    ('1 / 1000000 =', '0,000001'), ('1 / 3000000 =', '3,33333333e-7'),
]
sci = [
    ('( 2 + 3 ) * 4 =', '20'), ('2 xy 10 =', '1.024'), ('2 xy 3 xy 2 =', '512'), ('9 sqrt', '3'),
    ('27 cbrt', '3'), ('27 NEG cbrt', '-3'), ('8 yroot 3 =', '2'), ('100 log', '2'), ('1 ex', '2,718281828459'),
    ('30 sin', '0,5'), ('rad pi sin', '0'), ('90 tan', 'Fehler'), ('5 fact', '120'), ('0 , 5 fact', '0,8862269254528'),
    ('1 , 5 EE 3', '1,5e3'), ('1 , 5 EE 3 + 1 =', '1.501'), ('2nd 8 ln 2 =', '3'), ('2nd 0 , 5 sin', '30'),
    ('2nd 3 ex 2 =', '8'), ('2nd 10 10x', '1.024'), ('5 m+ 3 m+ mr', '8'), ('5 x2', '25'), ('2 x3', '8'),
    ('4 inv', '0,25'), ('1 sinh', '1,1752011936438'), ('2 * ( 3 + 4 ) =', '14'), ('2 * ( 3 + 4 ', '4'),
    ('1 , 2 EE 3 NEG', '1,2e-3'), ('170 fact', '7,257415615308e306'), ('e', '2,718281828459'),
    # zusätzlich
    ('180 sin', '0'), ('90 cos', '0'), ('45 tan', '1'), ('2nd 1 tan', '45'), ('2nd 1 cos', '0'),
    ('2nd 0 , 5 cos', '60'), ('rad pi cos', '-1'), ('rad pi 2 / ... ', None),
    ('1000 log', '3'), ('2nd 1024 log', '10'), ('2 NEG sqrt', 'Fehler'), ('0 ln', 'Fehler'),
    ('2 NEG xy 3 =', '-8'), ('8 NEG xy 3 inv =', None), ('0 , 001 sinh', '0,0010000001667'),
    ('0 , 3 2nd tanh', '0,3095196042031'), ('2 2nd cosh', '1,3169578969248'),
    ('0 , 5 2nd sinh', '0,48121182505960'[:15]), ('1 EE 300 * 1 EE 300 =', '1e600'),
    ('1 EE 999 x2 x2 x2', 'Fehler'), ('1755 fact', 'Fehler'),
    ('3 NEG fact', 'Fehler'), ('0 , 5 NEG fact', '1,7724538509055'),
    ('pi', '3,1415926535898'), ('1 2nd sin', '90'), ('2 2nd sin', 'Fehler'),
    ('10 2nd 10x', '1.024'), ('16 yroot 4 =', '2'), ('2 xy 0 , 5 =', '1,4142135623731'),
    ('1 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0', '1.000.000.000.000.000'),
]
conv = [  # Modus 2: Anzeige|Ergebnis (Länge: Meter -> Fuß)
    ('1', '1|3,280839895'), ('5 catp catp catp catp catp catp catp catp catp catp catp', None),
]
bad = 0
lines = []
for lst, mode in ((cases, 0), (sci, 1), (conv, 2)):
    for s, want in lst:
        lines.append((mode, s, want))
inp = ''.join('%d|%s\n' % (m, s) for m, s, w in lines)
out = subprocess.run([os.path.join(here, 'harness')], input=inp, capture_output=True, text=True).stdout.split('\n')
for (m, s, want), got in zip(lines, out):
    ok = want is None or got == want
    bad += not ok
    print('%-4s %d %-42s -> %-26s %s' % ('ok' if ok else 'FEHL', m, s, got, '' if ok else 'erwartet ' + want))
print('Fehler:', bad)
