##############################################################################
#
#  PROJEKT:   Rechner 1.2.4 fuer FreeGEOS
#             FreeGEOS-Ausgabe des "Rechner" fuer GeoWorks 1.2
#  DATEI:     rechner.gp  -  Geode-Parameter fuer den GLUE-Linker
#
##############################################################################

name     rechner.app
longname "Rechner"

# Kennung RECH mit eigener Hersteller-ID 16506 (Programm und Icon)
tokenchars "RECH"
tokenid    16506

type   appl, process, single
class  RProcessClass
appobj RApp

heapspace 4000
stack     6000

library geos
library ui
library ansic
library text

resource AppResource  ui-object
resource Interface    ui-object
resource Content      object
resource ICONRESOURCE ui-object
resource StringsUI    lmem read-only shared
resource CalcCode     code read-only shared
resource FuncCode     code read-only shared
resource LogicCode    code read-only shared
resource DrawCode     code read-only shared

export RContentClass
export RCalcClass
