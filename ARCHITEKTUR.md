# Architektur – Rechner für FreeGEOS

Ein Modul `Rechner/rechner.goc` mit der Oberfläche
(`@object`-Ressourcen), dem globalen Zustand, dem eigenen
Gleitkomma-Rechenwerk, der Rechenlogik (Tastencodes,
Punkt vor Strich, Klammern, Verlauf, Umrechnen) und dem
Zeichnen in einem festen 420×280-Feld, das der GState auf
die Fenstergröße skaliert. Erzeugte Tabellen (Konstanten,
Tastenlayouts, Einheiten, Kategorien, Texte) stehen in den
`.goh`-Dateien und werden von `tools/gen_data.py` erzeugt –
nicht von Hand ändern. Code liegt in vier verschiebbaren
Ressourcen (`CalcCode`, `FuncCode`, `LogicCode`,
`DrawCode`), darum keine Funktionszeiger auf diese
Funktionen.

## Muster-Glossar sprechende Namen 1.2.1

Regel wie beim Ti84-Muster 1.9.3 (Johannes, 26.12.2026:
kryptische Namen umbenennen, Verhalten unverändert):

1. **Typen sagen, was sie sind, Felder sagen, was sie
   enthalten.**
2. **Lokale Namen sagen ihre Rolle in dieser Funktion.**
   Kurzes `i`/`j`/`x`/`y` in engen Schleifen/Formeln darf
   bleiben, wo es klar ist.
3. **Nicht anfassen:** Ressourcen-/Token-Namen (`RECH`,
   16506), UI-Objektnamen, sichtbare Texte außer der
   Versionsnummer. String-Literale bleiben bytegleich.
4. **Kommentare mit umbenennen**, wo sie alte Namen nennen.
5. **Kollisions-Prüfung je Funktion** (Schatten-Kollisionen
   wie `res`/`r` → beide `resultValue` fängt der Compiler
   nur teilweise).
6. **Beweis:** Host-Tests grün, NC/EC 0 Compiler-Warnungen,
   Basebox Grundrechenarten/Info/ESC, Johannes-Retest vor
   Upload.

Umbenennungen (Auswahl, alt → neu; rund 2.000 Stellen in
`rechner.goc`, `rdata.goh`, `rcats.goh`, `test/main.c`,
`test/mock.h`, `tools/gen_data.py`, `test/mkharness.py`):

| Bereich | alt → neu |
|---|---|
| Zahltyp | `FN{m,ex}` → `FloatNumber{mantissaWords,exponentAndSign}`, `WN{w,e,s}` → `WideNumber{mantissaWords,exponent,signFlag}` |
| Taste | `KeyDef{x,y,w,h,code,style}` → `KeyDefinition{left,top,width,height,keyCode,keyStyle}` |
| Zustand | `sMode/sEnt/sAop/sEst/s2nd` → `currentMode/enteringNumber/afterOperator/errorShown/secondFunctionActive`, `sRgb/sDeg/sPend/sLop` → `trueColorActive/degreesActive/pendingKeyCode/lastOperator`, `sCat/sUf/sUt/sHn/sPress` → `currentCategory/fromUnitIndex/toUnitIndex/historyCount/pressedKeyCode` |
| Werte/Stapel | `X/MEM/LASTB/CONVR` → `currentValue/memoryValue/lastRightValue/conversionResult`, `ib/ibl` → `inputText/inputLength`, `ns/nsp/ops/osp/hist` → `numberStack/numberStackCount/operatorStack/operatorStackCount/historyValues`, `dstr/dlen` → `displayText/displayLength`, `dg/fE` → `digitText/decimalExponent` |
| Rechenwerk | `FAdd/FSub/FMul/FDiv/…` → `FloatNumberAdd/FloatNumberSubtract/FloatNumberMultiply/FloatNumberDivide/…` (bewusst nicht `FloatAdd` – so heißt die GEOS-Float-Bibliothek), `WNorm/WShr/Pack/Unpack` → `WideNormalize/WideShiftRight/WidePack/WideUnpack`, `U64…` → `Unsigned64…` |
| Logik | `IbAdd/IbFind/…` → `InputAppendChar/InputFindChar/…`, `KDigit/KEq/KLp/…` → `KeyDigit/KeyEquals/KeyLeftParenthesis/…`, `PushX/PopX/Prec` → `PushCurrentValue/PopCurrentValue/OperatorPrecedence`, `ConvCalc` → `CalculateConversion` |
| Zeichnen | `curGs/orgX/orgY/sScale` → `currentGState/fieldOriginX/fieldOriginY/viewScale`, `gT/lcx/lcy/lsz/rsz` → `strokeThickness/labelCenterX/labelCenterY/labelSize/raisedSize`, `kd/buf/gn` → `keyDefinition/textBuffer/glyphHalfSize`, `colTab/lblTab` → `colorTable/keyLabels` |
| Konstanten | `CANVAS_W/H` → `CANVAS_WIDTH/HEIGHT`, `MODE_STD/SCI/CONV` → `MODE_STANDARD/SCIENTIFIC/CONVERSION`, `ST_…/CL_…` → `KEY_STYLE_…/COLOR_…`, `HIST_MAX/NS_MAX/OPS_MAX/IB_MAX` → `HISTORY_MAX/NUMBER_STACK_MAX/OPERATOR_STACK_MAX/INPUT_MAX_LENGTH`, `NUM_CONSTS/CATS/UNITS` → `CONSTANT_COUNT/CATEGORY_COUNT/UNIT_COUNT` |
| Parameter/Lokale | `r/a/b` → `resultValue/firstValue/secondValue`, `t/u/x/y` → `temporaryValue/auxiliaryValue/workingValue/auxiliaryValue`, `k/n/c/s` je Rolle (`stepIndex/itemCount/currentChar/textPointer` …) |

Bewusst geblieben: `i`/`j`/`x`/`y` in engen Schleifen,
`K_…`-Tastencodes, `OP_…`-Rechenarten, `C_…`-Konstanten-
Kennungen aus dem Generator, Systemfelder (`GI_…`).

## Bewiesen 1.2.1 (26. Dezember 2026, nur Basebox)

- Host: `test/run_tests.py` 0 Fehler, `test/test_math.py`
  0 Fehler (gleiche Fälle wie 1.2).
- Bau NC/EC: 0 Compiler-Warnungen. Größen
  `rechner.geo` 38.420 Byte, `rechnerec.geo` 49.928 Byte
  (1.2: 38.436/49.944 – die Differenz ist die längere
  Versionsangabe in der Ressource).
- Basebox: siehe Testbericht im Paket; Johannes-Retest
  und Upload stehen aus, nichts hochgeladen.

## Bewiesen 1.2.2 (27. Dezember 2026, nur Basebox)

- Ursache Vergrößern: Parameter `viewWidth/viewHeight` von
  `MSG_META_CONTENT_VIEW_SIZE_CHANGED` verdeckten die globalen
  Variablen gleichen Namens (`viewWidth = viewWidth` wirkungslos).
  Globale jetzt `currentViewWidth/currentViewHeight`, dazu
  `MSG_META_CONTENT_VIEW_WIN_OPENED`. Schrift Berkeley
  (`FID_BERKELEY`) statt URW Sans. Zeichnen bleibt direkt mit
  Teil-Neuzeichnen (Anzeige/Tasten/Panel), Vollbild einmal
  `PaintAll` – kein HugeBitmap-Cache nötig, kein Löschen der
  ganzen Szene je Taste.
- Host: `run_tests.py`/`test_math.py` 0 Fehler
  (Umrechnen 1|3,280839895). Bau NC/EC 0 Warnungen,
  `rechner.geo` 38.496, `rechnerec.geo` 50.036 Byte.
- Basebox (bilder122/): klein, Ecke gezogen groß (Feld füllt
  Fenster), Umrechnen 1 m = 3,280839895 ft groß, Info 1.2.2,
  ESC schließt. Johannes-Retest und Upload ausstehend.

## Bewiesen 1.2.3 (27. Dezember 2026, nur Basebox)

- Ursache kleine Beschriftungen maximiert (Johannes' Screenshot):
  Berkeley ist eine Bitmap-Schrift mit festen Größen bis
  18 Punkt; größere Punktgrößen werden gedeckelt, die
  GState-Skalierung vergrößert Bitmap-Schrift nicht. Anzeige
  36 Punkt war darum auch klein schon winzig.
- Lösung `SetCanvasFont`: Berkeley, solange Feldgröße mal
  `viewScale` höchstens 18 Punkt ist, darüber URW Sans
  (Umriss-Schrift, skaliert mit der GState-Transformation).
  Punktgröße bleibt die Feldgröße – Multiplizieren mit
  `viewScale` skalierte doppelt (Beschriftungen liefen aus
  den Tasten, in Basebox gesehen und verworfen).
  `CanvasTextWidth`: Bei URW liefert `GrTextWidth` schon
  Feld-Einheiten; Teilen durch `viewScale` ließ
  888.888.888 rechts aus dem Fenster laufen. Nur bei
  Berkeley (Bildpunkte) wird zurückgerechnet.
- Host: `run_tests.py`/`test_math.py` 0 Fehler. Bau NC/EC
  0 Compiler-Warnungen, `rechner.geo` 38.500,
  `rechnerec.geo` 50.120 Byte.
- Basebox selbst angesehen (`bilder123/`): klein und
  maximiert 888.888.888 groß rechtsbündig, Beschriftungen
  mittig und mitgewachsen, Wissenschaftlich und Umrechnen
  maximiert (1 m = 3,280839895 ft, Länge/Fuß korrekt),
  Info 1.2.3, ESC schließt, zurück klein. Johannes-Retest
  und Upload ausstehend, nichts hochgeladen.
