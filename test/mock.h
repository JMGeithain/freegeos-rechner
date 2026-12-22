/* Ersatz fuer die GEOS-Kopfdateien beim Test unter Linux: Typen (word,
 * dword ...) und die wenigen GEOS-Funktionen, die Rechenwerk und Logik
 * benutzen, als einfache C-Funktionen. */
#include <stdint.h>
#include <string.h>
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef uint16_t word; typedef int16_t sword; typedef uint32_t dword; typedef int32_t sdword;
typedef uint8_t byte; typedef int Boolean;
#define TRUE 1
#define FALSE 0
typedef struct { word m[4]; word ex; } FloatNum;
static long double fst[64]; static int fsp;
static word FloatPushNumber(FloatNum *n) { long double v = 0; memcpy(&v, n, 10); fst[fsp++] = v; return 0; }
static word FloatPopNumber(FloatNum *n) { long double v = fst[--fsp]; memcpy(n, &v, 10); return 0; }
#define BIN(name, expr) static void name(void) { long double b = fst[--fsp], a = fst[--fsp]; fst[fsp++] = (expr); }
BIN(FloatAdd, a + b) BIN(FloatSub, a - b) BIN(FloatMultiply, a * b) BIN(FloatDivide, a / b)
#define UN(name, f) static void name(void) { fst[fsp - 1] = f(fst[fsp - 1]); }
UN(FloatSqrt, sqrtl) UN(FloatExp, expl) UN(FloatLn, logl) UN(FloatSin, sinl) UN(FloatCos, cosl)
UN(FloatArcTan, atanl) UN(FloatArcSin, asinl) UN(FloatArcCos, acosl)
static void FloatRandom(void) { fst[fsp++] = (long double) rand() / ((long double) RAND_MAX + 1); }
#define RGIF_GENERATE_SEED 0x40
static void FloatRandomize(int f, dword s) { (void) f; srand(s); }
static dword TimerGetCount(void) { return 12345; }
