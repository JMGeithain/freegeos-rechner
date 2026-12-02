# Rechner für FreeGEOS

Taschenrechner für FreeGEOS (PC/GEOS 2.x und neuer) nach dem Vorbild des
iPhone-Rechners: runde Tasten, große Anzeige, orange Rechenzeichen – mit den
Ansichten **Standard**, **Wissenschaftlich** und **Umrechnen**.

Es ist die FreeGEOS-Ausgabe des [Rechner für GeoWorks 1.2](https://github.com/JMGeithain/geoworks-1-rechner)
(RECHNER.GEO), geschrieben in GOC/C für das FreeGEOS-SDK.

## Installation

`fertig/rechner.geo` (oder die Fehlerprüf-Version `rechnerec.geo`) in den
Ordner `WORLD` der FreeGEOS-Installation kopieren und im GeoManager
**Rechner** öffnen. Gebaut gegen FreeGEOS CI-latest (Dez. 2026).

## Ansichten (Menü Ansicht)

- **Standard:** AC/C, ±, %, ÷, ×, −, +, =, Komma. Links der **Verlauf** der
  letzten sieben Ergebnisse; ein Klick holt ein Ergebnis zurück.
- **Wissenschaftlich:** zehn Spalten wie das iPhone im Querformat:
  `( ) mc m+ m- mr`, `2nd x² x³ xʸ eˣ 10ˣ`, `1/x ²√x ³√x ʸ√x ln log₁₀`,
  `x! sin cos tan e EE`, `Rad sinh cosh tanh π Rand`.
  **2nd** schaltet auf `yˣ 2ˣ log_y log₂` und die Umkehrfunktionen.
  **Rad/Grad** wechselt das Winkelmaß; „Rad“ in der Anzeige heißt Bogenmaß.
  „M“ zeigt einen belegten Speicher.
- **Umrechnen:** Standard-Tastenfeld rechts, links Kategorie, Ausgangs- und
  Zieleinheit (je mit `<` `>`), das Ergebnis orange, **Tauschen** vertauscht.
  Kategorien: Länge, Fläche, Volumen, Gewicht, Temperatur, Tempo, Zeit,
  Daten, Energie, Druck, Winkel (73 Einheiten).
- **Echtfarben (RGB) / 16 Farben:** voreingestellt sind Echtfarben.

Rechenregeln, Anzeige und Tastatur sind dieselben wie beim GeoWorks-1-Rechner
(Punkt vor Strich, Klammern, wiederholtes =, `200 + 10 % = 220`, deutsche
Schreibweise `1.234.567,89`, 9 bzw. 14 Stellen, `Fehler` bei ungültigen
Rechnungen).

## Tastatur

`0`–`9`, `,` oder `.`, `+ - * /` (auch `x`, `:`), Enter oder `=`, Esc oder
Entf = AC, Rücktaste = letzte Ziffer, Ziffernblock (mit und ohne NumLock).
Außerdem `^` xʸ, `!` x!, `%`, `( )`, `e` EE, `n` ±, `p` π, `s c t` sin cos
tan, `l` ln, `g` log, `w` √, `q` x², `r` 1/x, `z` Zufall, **F1** Hilfe zur
Ansicht, **Strg+C** Kopieren.

## Unterschiede zur GeoWorks-1-Ausgabe

- Das Rechenwerk (`fmath.inc`) ist nach C übertragen: 64-Bit-Mantisse,
  Zahlen bis etwa 10^±4800, kein Koprozessor nötig. Die Math-Bibliothek von
  FreeGEOS wird bewusst nicht benutzt: Sie gibt die Arbeit an den
  Koprozessor ab, und den bilden DOSBox und BaseBox nur mit 64-Bit-Doubles
  nach – über 10^308 kämen dort falsche Ergebnisse heraus.
- Gezeichnet wird mit echten GEOS-Funktionen (`GrFillRoundRect`,
  `GrTextWidth`) statt mit selbst gerechneten Tastenformen und
  Schriftbreiten.
- Tasten und Schrift sind um den Faktor 1,2 größer gezeichnet (Fenster
  504 x 336); das passt auch auf VGA 640 x 480.
- Bei 16 Farben (z. B. VGA) wird gleich „16 Farben“ gewählt, Echtfarben
  würden dort nur gerastert.
- „Info über Rechner“ steht im Menü Datei, aufgebaut wie bei GeoMoorhuhn
  lite (mit Möllerjaner-Logo). Die Hilfe ist eine eigene FreeGEOS-Hilfe
  „Rechner Hilfe“ („?“ in der Titelleiste, F1 je Ansicht), Vorschlag in
  `hilfe/HILFE-VORSCHLAG.TXT`.
- Neues Programmsymbol nach dem iPhone-Rechner: schwarzer
  Rechner auf durchsichtigem Grund, 3 x 3 Tasten mit hellroter rechter Spalte (16 Farben haben kein
  Orange). Gezeichnet von `tools/make_icon.py`, das große Symbol liegt als
  `icon/rechner-64x40.pcx` für den Icon-Editor bereit.
- Alle sichtbaren Texte (auch die Einheitennamen) liegen in der Ressource
  `StringsUI` und lassen sich im ResEdit übersetzen.

## Bauen

Mit dem FreeGEOS-SDK aus [bluewaysw/pcgeos](https://github.com/bluewaysw/pcgeos):

```
copy Rechner %LOCAL_ROOT%\Appl\Rechner
cd %LOCAL_ROOT%\Appl\Rechner
mkmf
pmake depend
pmake                (rechnerec.geo)
pmake rechner.geo    (normale Version)
```

Es gibt nur eine Quelle: `Rechner/` in reinem ASCII, wie bei GEOS-Code
üblich. Zeichen des GEOS-Zeichensatzes stehen in den Strings als `\xHH`
(`"L\x8ange"` = „Länge“; folgt eine Hex-Ziffer, wird der C-String geteilt:
`"Fl\x8a" "che"`, in Monikern, die goc nicht verketten kann, oktal:
`"Info \237ber Rechner"`). In Kommentaren steht ae, oe, ue, ss.
`tools/gen_data.py` erzeugt
Konstanten, Einheiten und Tastenlage (`rdata.goh`, `rstrings.goh`,
`rcats.goh`, benötigt `mpmath`), `tools/make_icon.py` die Programmsymbole
(`ricon.goh`, benötigt `pillow`). `rlogo.goh` ist das Möllerjaner-Logo aus
GeoMoorhuhn lite.

## Geprüft

- `test/run_tests.py` übersetzt Rechenwerk und Rechenlogik aus
  `Rechner/rechner.goc` für Linux und spielt die 55 Tastenfolgen des
  GeoWorks-1-Rechners sowie weitere Grenzfälle durch (0 Fehler).
- `test/test_math.py` vergleicht das Rechenwerk mit `mpmath`: größter
  relativer Fehler etwa 4·10⁻¹⁸ (sin/cos/tan bei Werten bis 1000: 5·10⁻¹⁵).
- In einem selbst gebauten FreeGEOS (CI-Stand Dez. 2026, DOSBox, 64K
  Farben, außerdem VGA 640 x 480 mit 16 Farben) gestartet: alle drei
  Ansichten, Menüs, Info-Fenster, Programmsymbol, Tastatur und
  Ziffernblock, Maus, Echtfarben und 16 Farben, große Zahlen (1000! =
  4,0238726007709e2567). Bilder unter `bilder/`.

![Standard](bilder/01-standard.png)
![Wissenschaftlich](bilder/02-wissenschaftlich.png)
![Umrechnen](bilder/03-umrechnen.png)

## Ordner

| Ordner | Inhalt |
|---|---|
| `Rechner/` | Quelltext und Projekt für das SDK (rechner.goc, rechner.gp, erzeugte .goh) |
| `fertig/` | fertige rechner.geo und rechnerec.geo |
| `hilfe/` | Vorschlag für die Hilfedatei „Rechner Hilfe“ |
| `icon/` | rechner-64x40.pcx (neues Symbol), vorschau.png, rechner.pcx (Symbol der GeoWorks-1-Ausgabe) |
| `tools/` | gen_data.py, units.py, make_icon.py |
| `test/` | Prüfung von Rechenwerk und Rechenlogik unter Linux |
| `bilder/` | Aufnahmen aus FreeGEOS |

## Kennung

Token `RECH`, Hersteller-ID 16506, Geode-Name `rechner`.

## Lizenz

2026 (c) Johannes Möller, Syhra. Apache-Lizenz 2.0 ([LICENSE](LICENSE)).
