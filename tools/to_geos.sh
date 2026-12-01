#!/bin/sh
# UTF-8-Quellen aus quelle-utf8/ in den GEOS-Zeichensatz (Mac Roman) nach
# Rechner/ wandeln. Aufruf aus dem Ordner tools/.
set -e
cd "$(dirname "$0")/.."
for f in rechner.goc rechner.gp rdata.goh rstrings.goh rcats.goh ricon.goh rlogo.goh; do
    iconv -f UTF-8 -t MACINTOSH "quelle-utf8/$f" > "Rechner/$f"
done
echo "Rechner/ aktualisiert"
