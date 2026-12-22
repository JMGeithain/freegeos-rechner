/* Tastenfolgen aus der Kommandozeile/stdin: je Zeile "modus|folge" -> Anzeige
 * Wird von mkharness.py an das aus rechner.goc gezogene Rechenwerk und die
 * Rechenlogik angehaengt (harness_gen.c) und unter Linux uebersetzt. */
static const char *names[] = {"0","1","2","3","4","5","6","7","8","9",",","+","-","*","/","=","AC","NEG","%",
 "(",")","mc","m+","m-","mr","2nd","x2","x3","xy","ex","10x","inv","sqrt","cbrt","yroot","ln","log","fact",
 "sin","cos","tan","e","EE","rad","sinh","cosh","tanh","pi","rand","bs","catp","catn","fromp","fromn","top",
 "ton","swap",0};
static int lookup(const char *t) { int i; for (i = 0; names[i]; i++) if (!strcmp(names[i], t)) return i; return -1; }
static void reset(void) {
    ClearAll(); sHn = 0; s2nd = 0; sDeg = 1; FZero(&MEM); sCat = 0; sUf = 2; sUt = 5; }
int main(void) {
    char line[512];
    InitCalc();
    while (fgets(line, sizeof line, stdin)) {
        char *p = strchr(line, '|'), *t; int mode;
        if (!p) continue;
        if (line[0] == 'F') {
            /* F|fn|x|y: Funktion direkt, 16 Stellen */
            char *fn = strtok(p + 1, "|"), *xs = strtok(0, "|"), *ys = strtok(0, "|\n");
            FN x, y, r; char b[64];
            calcErr = FALSE; sDeg = 0;
            FParse(&x, xs, strlen(xs)); if (ys) FParse(&y, ys, strlen(ys)); else FZero(&y);
            if (!strcmp(fn, "add")) FAdd(&r, &x, &y); else if (!strcmp(fn, "sub")) FSub(&r, &x, &y);
            else if (!strcmp(fn, "mul")) FMul(&r, &x, &y); else if (!strcmp(fn, "div")) FDiv(&r, &x, &y);
            else if (!strcmp(fn, "pow")) FPow(&r, &x, &y); else if (!strcmp(fn, "root")) FRoot(&r, &x, &y);
            else if (!strcmp(fn, "sind")) { sDeg = 1; FSin(&r, &x); }
            else { int u = atoi(fn); UnApply((byte) u, &r, &x); }
            if (calcErr) printf("ERR\n");
            else if (FIsZero(&r)) printf("0\n");
            else { FN t; FAbs(&t, &r); Digits(&t, 18); printf("%s0.%se%d\n", FIsNeg(&r) ? "-" : "", dg, fE + 1); }
            continue;
        }
        line[strcspn(line, "\n")] = 0;
        mode = atoi(line); reset(); sMode = (byte) mode;
        for (t = strtok(p + 1, " "); t; t = strtok(0, " ")) {
            int k = lookup(t);
            if (k >= 0) DoKey((byte) k);
            else { char *c; for (c = t; *c; c++) { char b[2] = {*c, 0}; DoKey((byte) lookup(b)); } }
        }
        MakeDisplay();
        if (fsp) printf("STACK %d\n", fsp);
        if (sMode == MODE_CONV) { char b[64]; ConvCalc(); FToText(&CONVR, 10, b); printf("%s|%s\n", dstr, b); }
        else printf("%s\n", dstr);
    }
    return 0;
}
