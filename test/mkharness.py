#!/usr/bin/env python3
"""Zieht Rechenwerk und Rechenlogik aus quelle-utf8/rechner.goc und baut
daraus ein Linux-Programm (test/harness) fuer run_tests.py und test_math.py."""
import re, os
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, '..', 'quelle-utf8', 'rechner.goc'), encoding='utf-8').read()
consts = src[src.index('#define CANVAS_W'):src.index('@include "rdata.goh"')]
a = src.index(' *              Zustand')
b = src.index(' *              Zeichnen')
body = src[a:b]
body = body[:body.rindex("/*")]
body = body[body.index("*/") + 2:]
md = src[src.index('static void\nMakeDisplay(void)'):src.index('static void\nPaintDisplay(void)')]
body = '\n'.join(l for l in body.split('\n')
                 if 'optr' not in l and 'GStateHandle' not in l and '@include' not in l
                 and 'orgX' not in l and not l.startswith('#pragma'))
md = src[src.index('static word\nSLen('):src.index('/* ---------- dicke Linie')] + md
md = md.replace('STR(@StrFehler)', '"Fehler"')
rdata = open(os.path.join(here, '..', 'quelle-utf8', 'rdata.goh'), encoding='utf-8').read()
ic = src[src.index('static void\nInitCalc(void)'):src.index('@method RProcessClass, MSG_GEN_PROCESS_OPEN_APPLICATION')]
ic = ic.replace('    InitCatChunks();\n', '')
out = ['#include "mock.h"', consts.replace('@', ''), rdata, body, md, ic, open(os.path.join(here, 'main.c')).read()]
open(os.path.join(here, 'harness_gen.c'), 'w').write('\n'.join(out))
