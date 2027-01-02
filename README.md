# Rechner für FreeGEOS – Version 1.2.5

**Hilfe neu gesetzt (2. Januar 2027):** Die Hilfe ist jetzt in sieben Themen gegliedert, mit blauen Pfeilen im Inhaltsverzeichnis und einem Absatz je Punkt. Zeichen, die es in GEOS nicht gibt, standen vorher als Fragezeichen da und sind ersetzt. Am Programm ändert sich nichts, es genügt, `fertig/RECHNH.000` auszutauschen.

**Version 1.2.5 (2. Januar 2027):** F1 öffnet die Hilfeseite zur sichtbaren Ansicht (Standard, Wissenschaftlich oder Umrechnen). Dafür trägt das Programm das Thema kurz vorher an der Ansicht ein (`ATTR_GEN_HELP_CONTEXT`) und benutzt denselben Weg wie das Fragezeichen, statt `HelpSendHelpNotification()` zu rufen.

> **Version 1.2.4** (28. Dezember 2026): Info-Fenster um die Zeile „Programmiert mit Hilfe von KI (Muse, ChatGPT und Claude)“ ergänzt; sonst unverändert.

Taschenrechner für FreeGEOS (PC/GEOS 2.x und neuer) nach dem Vorbild des
iPhone-Rechners: runde Tasten, große Anzeige, orange Rechenzeichen – mit den
Ansichten **Standard**, **Wissenschaftlich** und **Umrechnen**.

Es ist die FreeGEOS-Ausgabe des [Rechner für GeoWorks 1.2](https://github.com/JMGeithain/geoworks-1-rechner)
(RECHNER.GEO), geschrieben in GOC/C für das FreeGEOS-SDK.

## Neu in 1.2.3

- **Beschriftungen und Anzeige wachsen jetzt wirklich mit:**
  Berkeley liegt nur als Bitmap-Schrift bis 18 Punkt vor, darum
  standen die Beschriftungen in 1.2.2 maximiert klein oben in
  den großen Tasten und die Anzeige blieb winzig. Jetzt gilt:
  Berkeley als Systemschrift, solange die wirksame Größe
  höchstens 18 Punkt ist, darüber die skalierbare
  Umriss-Schrift URW Sans wie im ursprünglichen Entwurf.
  Tastenbeschriftungen sitzen mittig, die Anzeige groß und
  rechtsbündig, auch Umrechnen skaliert – klein wie maximiert.

## Neu in 1.2.2

- **Vergrößern wirkt jetzt wirklich:** Die Nachrichten-Parameter
  `viewWidth/viewHeight` verdeckten die gleichnamigen globalen
  Variablen, die Zuweisung war wirkungslos und das Feld blieb bei
  der Startskalierung 1,2. Globale heißen jetzt
  `currentViewWidth/currentViewHeight`, Größe wird auch beim
  Öffnen übernommen.

## Neu in 1.2.1

- **Sprechende Namen:** kryptische Variablen-, Typ- und
  Funktionsnamen verständlich umbenannt (Muster wie Ti84
  1.9.3, Glossar in `ARCHITEKTUR.md`), Verhalten unverändert.

## Neu in 1.2

- **Vergrößerbar bis Vollbild:** Fenster ziehen oder maximieren, das
  Rechnerfeld wird auf die Fenstergröße skaliert (Seitenverhältnis bleibt,
  das Feld steht mittig). Mausklicks werden passend zurückgerechnet.

![Rechner maximiert (FreeGEOS, 640 x 480)](bilder/04-vollbild.png)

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
- Das Fenster startet mit 504 x 336 Bildpunkten (Faktor 1,2) und lässt sich
  frei vergrößern und maximieren. Tasten, Anzeige und Schrift wachsen mit;
  das Rechnerfeld bleibt unverzerrt und steht mittig, übriger Platz wird
  grau aufgefüllt. Kleinste Größe ist 420 x 280.
- Bei 16 Farben (z. B. VGA) wird gleich „16 Farben“ gewählt, Echtfarben
  würden dort nur gerastert.
- „Info über Rechner“ steht im Menü Datei, aufgebaut wie bei GeoMoorhuhn
  lite (mit Möllerjaner-Logo). Die Hilfe ist eine eigene FreeGEOS-Hilfe
  „Rechner Hilfe“ („?“ in der Titelleiste, F1 je Ansicht), fertig als `fertig/RECHNH.000` (nach `USERDATA\HELP` kopieren),
  Quelle `hilfe/rechner.txt`, gebaut mit
  `python3 tools/hilfe.py hilfe/rechner.txt "Rechner Hilfe" fertig/RECHNH.000`.
- Neues Programmsymbol nach dem iPhone-Rechner: schwarzer
  Rechner auf durchsichtigem Grund, 3 x 3 Tasten mit hellroter rechter Spalte (16 Farben haben kein
  Orange). Gezeichnet von `tools/make_icon.py`, das große Symbol liegt als
  `icon/rechner-64x40.pcx` für den Icon-Editor bereit.
- Alle sichtbaren Texte (auch die Einheitennamen) liegen in der Ressource
  `StringsUI` und lassen sich im ResEdit übersetzen.

## Bauen

Mit dem FreeGEOS-SDK aus [bluewaysw/pcgeos](https://github.com/bluewaysw/pcgeos).

### Windows 11 / PowerShell 5.1

Der Build wurde unter Windows 11 mit PowerShell 5.1, dem FreeGEOS-Verzeichnis
`C:\Geos\pcgeos`, Open Watcom unter `C:\WATCOM-V2` und den
Buildwerkzeugen aus `C:\GlobalPC.SDK\gpc\bin` erfolgreich durchgeführt.

Wichtig: Der GOC-Compiler aus dem FreeGEOS-Verzeichnis muss vor einem eventuell
vorhandenen älteren GOC aus einem anderen SDK im `PATH` stehen. Andernfalls
kann `pmake depend` mit der Meldung `-c requires the name of a compiler`
abbrechen.

In einer PowerShell-Sitzung die Umgebungsvariablen setzen (Pfade bei Bedarf
an die eigene Installation anpassen):

```powershell
$env:ROOT_DIR = "C:\Geos\pcgeos"
$env:LOCAL_ROOT = "$env:ROOT_DIR\Local"
$env:WATCOM = "C:\WATCOM-V2"
$env:PATH = "$env:ROOT_DIR\bin;$env:PATH"
```

Danach aus dem geklonten Repository den Quellordner in den lokalen Build-Bereich
kopieren und dorthin wechseln:

```powershell
New-Item -ItemType Directory -Path "$env:LOCAL_ROOT\Appl\Rechner" -Force
Copy-Item ".\Rechner\*" "$env:LOCAL_ROOT\Appl\Rechner" -Recurse -Force
Set-Location "$env:LOCAL_ROOT\Appl\Rechner"
```

Build-Reihenfolge:

```powershell
mkmf
pmake depend
pmake
pmake Rechner.geo
```

`mkmf` erzeugt das Makefile und startet seinerseits bereits `pmake depend`.
Der explizite Aufruf von `pmake depend` danach ist eine zusätzliche
Abhängigkeitsprüfung. Entscheidend ist, dass `$env:ROOT_DIR\bin` im
`PATH` vor dem Verzeichnis eines älteren GOC-Compilers steht.

- `pmake` baut die Fehlerprüf-Version `Rechnerec.geo`.
- `pmake Rechner.geo` baut die normale Version. **Das große R ist wichtig:**
  Der Aufruf `pmake rechner.geo` übergab in der getesteten Windows-Umgebung
  keine GP-Projektdatei an Glue und endete mit
  `Error Missing glue parameter file (.gp file)`. Mit `Rechner.geo` wurde
  korrekt `Rechner.gp` verwendet und der Link erfolgreich abgeschlossen.

Die erfolgreiche Windows-Kompilierung verwendete Open Watcom 2.0 (16-Bit
x86-Compiler). Beide C-Übersetzungen endeten mit 0 Warnungen und 0 Fehlern.
Glue meldete bei beiden Builds lediglich den Hinweis, dass der feste Speicher
durch verschiebbare Ressourcen reduziert werden sollte; das verhinderte den
Link nicht.

Die erzeugten Dateien liegen anschließend in
`%LOCAL_ROOT%\Appl\Rechner`. Für die Ablage im Repository können sie
nach `fertig` kopiert und dort einheitlich kleingeschrieben abgelegt werden:

```powershell
$source = "$env:LOCAL_ROOT\Appl\Rechner"
$target = "$HOME\freegeos-rechner\fertig"
New-Item -ItemType Directory -Path $target -Force
Copy-Item "$source\Rechnerec.geo" "$target\rechnerec.geo" -Force
Copy-Item "$source\Rechner.geo" "$target\rechner.geo" -Force
```

### Andere Build-Umgebungen

Im FreeGEOS-Buildbereich:

```
copy Rechner %LOCAL_ROOT%\Appl\Rechner
cd %LOCAL_ROOT%\Appl\Rechner
mkmf
pmake depend
pmake                (rechnerec.geo)
pmake rechner.geo    (normale Version; Zielschreibweise ggf. plattformspezifisch)
```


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
| `fertig/` | fertige rechner.geo, rechnerec.geo und RECHNH.000 (Hilfe, nach `USERDATA\HELP`) |
| `hilfe/` | Quelltext der Hilfedatei „Rechner Hilfe“ |
| `icon/` | rechner-64x40.pcx (neues Symbol), vorschau.png, rechner.pcx (Symbol der GeoWorks-1-Ausgabe) |
| `tools/` | gen_data.py, units.py, make_icon.py |
| `test/` | Prüfung von Rechenwerk und Rechenlogik unter Linux |
| `bilder/` | Aufnahmen aus FreeGEOS |

## Kennung

Token `RECH`, Hersteller-ID 16506, Geode-Name `rechner`.

## Lizenz

2026 (c) Johannes Möller, Syhra. Apache-Lizenz 2.0 ([LICENSE](LICENSE)).
