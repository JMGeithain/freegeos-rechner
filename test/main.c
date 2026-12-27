/* Tastenfolgen aus der Kommandozeile/stdin: je Zeile "modus|folge" -> Anzeige
 * Wird von mkharness.py an das aus rechner.goc gezogene Rechenwerk und die
 * Rechenlogik angehaengt (harness_gen.c) und unter Linux uebersetzt. */
static const char *names[] = {"0","1","2","3","4","5","6","7","8","9",",","+","-","*","/","=","AC","NEG","%",
 "(",")","mc","m+","m-","mr","2nd","x2","x3","xy","ex","10x","inv","sqrt","cbrt","yroot","ln","log","fact",
 "sin","cos","tan","e","EE","rad","sinh","cosh","tanh","pi","rand","bs","catp","catn","fromp","fromn","top",
 "ton","swap",0};
static int lookup(const char *t) { int i; for (i = 0; names[i]; i++) if (!strcmp(names[i], t)) return i; return -1; }
static void reset(void) {
    ClearAll(); historyCount = 0; secondFunctionActive = 0; degreesActive = 1; FloatNumberSetZero(&memoryValue); currentCategory = 0; fromUnitIndex = 2; toUnitIndex = 5; }
int main(void) {
    char line[512];
    InitCalc();
    while (fgets(line, sizeof line, stdin)) {
        char *p = strchr(line, '|'), *t; int mode;
        if (!p) continue;
        if (line[0] == 'F') {
            /* F|fn|x|y: Funktion direkt, 16 Stellen */
            char *fn = strtok(p + 1, "|"), *xs = strtok(0, "|"), *ys = strtok(0, "|\n");
            FloatNumber x, y, r; char b[64];
            calculationError = FALSE; degreesActive = 0;
            FloatNumberParseText(&x, xs, strlen(xs)); if (ys) FloatNumberParseText(&y, ys, strlen(ys)); else FloatNumberSetZero(&y);
            if (!strcmp(fn, "add")) FloatNumberAdd(&r, &x, &y); else if (!strcmp(fn, "sub")) FloatNumberSubtract(&r, &x, &y);
            else if (!strcmp(fn, "mul")) FloatNumberMultiply(&r, &x, &y); else if (!strcmp(fn, "div")) FloatNumberDivide(&r, &x, &y);
            else if (!strcmp(fn, "pow")) FloatNumberPower(&r, &x, &y); else if (!strcmp(fn, "root")) FloatNumberRoot(&r, &x, &y);
            else if (!strcmp(fn, "sind")) { degreesActive = 1; FloatNumberSin(&r, &x); }
            else { int u = atoi(fn); ApplyUnaryFunction((byte) u, &r, &x); }
            if (calculationError) printf("ERR\n");
            else if (FloatNumberIsZero(&r)) printf("0\n");
            else { FloatNumber t; FloatNumberAbsolute(&t, &r); Digits(&t, 18); printf("%s0.%se%d\n", FloatNumberIsNegative(&r) ? "-" : "", digitText, decimalExponent + 1); }
            continue;
        }
        line[strcspn(line, "\n")] = 0;
        mode = atoi(line); reset(); currentMode = (byte) mode;
        for (t = strtok(p + 1, " "); t; t = strtok(0, " ")) {
            int k = lookup(t);
            if (k >= 0) DoKey((byte) k);
            else { char *c; for (c = t; *c; c++) { char b[2] = {*c, 0}; DoKey((byte) lookup(b)); } }
        }
        MakeDisplay();
        if (floatStackCount) printf("STACK %d\n", floatStackCount);
        if (currentMode == MODE_CONVERSION) { char b[64]; CalculateConversion(); FloatNumberToText(&conversionResult, 10, b); printf("%s|%s\n", displayText, b); }
        else printf("%s\n", displayText);
    }
    return 0;
}
