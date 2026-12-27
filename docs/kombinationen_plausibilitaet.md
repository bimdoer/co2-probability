# Kombinationen: fachliche Plausibilität

Alle Kombinationen der 5 Variablen aus `eda_melanie_updated` (`cleaned_filtered_data.csv`, 409 Zeilen): 3 × 3 × 4 × 3 × 2 = **216**.

**Vorgehen:** Spalte *Sinnvoll?* durchgehen und mit **ja / nein / ?** füllen. Bei *nein* kurz begründen. Ergebnis fliesst in D12 im [Entscheidungslog](entscheidungslog.md).

**Hinweise**
- *n echt* = Anzahl echter Gebäude in den Daten. Nur zur Orientierung: Auch eine Kombination mit 0 Fällen kann sinnvoll sein, sie ist dann einfach nicht belegt.
- `Geschosse ag = 0` ist vermutlich ein fehlender Wert und kein Gebäude ohne Obergeschoss (D11). Wenn man es als „nur Erdgeschoss“ liest, ist eine Kombination mit 0 eher plausibel.
- `Geschosse ag` = oberirdische Geschosse, `Geschosse bg` = Untergeschosse.
- Tragwerk: Frame und Massiv sind zusammengelegt (D05).



## EFH

| # | Nutzung | Tragwerk | Dach | Geschosse ag | Geschosse bg | n echt | Sinnvoll? | Bemerkung |
|---|---|---|---|---|---|---:|---|---|
| 1 | EFH | Backstein | Satteldach | 0 | 0 | 32 | nein | kein oberirdisches Geschoss |
| 2 | EFH | Backstein | Satteldach | 0 | 1 | 0 | nein | nur Untergeschoss, kein oberirdisches Geschoss |
| 3 | EFH | Backstein | Satteldach | 1 | 0 | 37 | | |
| 4 | EFH | Backstein | Satteldach | 1 | 1 | 0 | | |
| 5 | EFH | Backstein | Satteldach | 2 | 0 | 52 | | |
| 6 | EFH | Backstein | Satteldach | 2 | 1 | 30 | | |
| 7 | EFH | Backstein | Flachdach | 0 | 0 | 5 | nein | kein oberirdisches Geschoss |
| 8 | EFH | Backstein | Flachdach | 0 | 1 | 0 | nein | nur Untergeschoss, kein oberirdisches Geschoss |
| 9 | EFH | Backstein | Flachdach | 1 | 0 | 1 | | |
| 10 | EFH | Backstein | Flachdach | 1 | 1 | 0 | | |
| 11 | EFH | Backstein | Flachdach | 2 | 0 | 6 | | |
| 12 | EFH | Backstein | Flachdach | 2 | 1 | 8 | | |
| 13 | EFH | Backstein | Pultdach | 0 | 0 | 3 | nein | kein oberirdisches Geschoss |
| 14 | EFH | Backstein | Pultdach | 0 | 1 | 0 | nein | nur Untergeschoss, kein oberirdisches Geschoss |
| 15 | EFH | Backstein | Pultdach | 1 | 0 | 3 | | |
| 16 | EFH | Backstein | Pultdach | 1 | 1 | 0 | | |
| 17 | EFH | Backstein | Pultdach | 2 | 0 | 5 | | |
| 18 | EFH | Backstein | Pultdach | 2 | 1 | 0 | | |
| 19 | EFH | Backstein | Other | 0 | 0 | 38 | nein | kein oberirdisches Geschoss |
| 20 | EFH | Backstein | Other | 0 | 1 | 0 | nein | nur Untergeschoss, kein oberirdisches Geschoss |
| 21 | EFH | Backstein | Other | 1 | 0 | 27 | | |
| 22 | EFH | Backstein | Other | 1 | 1 | 11 | | |
| 23 | EFH | Backstein | Other | 2 | 0 | 19 | | |
| 24 | EFH | Backstein | Other | 2 | 1 | 12 | | |
| 25 | EFH | Beton | Satteldach | 0 | 0 | 3 | nein | kein oberirdisches Geschoss |
| 26 | EFH | Beton | Satteldach | 0 | 1 | 0 | nein | nur Untergeschoss, kein oberirdisches Geschoss |
| 27 | EFH | Beton | Satteldach | 1 | 0 | 2 | | |
| 28 | EFH | Beton | Satteldach | 1 | 1 | 0 | | |
| 29 | EFH | Beton | Satteldach | 2 | 0 | 8 | | |
| 30 | EFH | Beton | Satteldach | 2 | 1 | 6 | | |
| 31 | EFH | Beton | Flachdach | 0 | 0 | 0 | nein | kein oberirdisches Geschoss |
| 32 | EFH | Beton | Flachdach | 0 | 1 | 0 | nein | nur Untergeschoss, kein oberirdisches Geschoss |
| 33 | EFH | Beton | Flachdach | 1 | 0 | 0 | | |
| 34 | EFH | Beton | Flachdach | 1 | 1 | 0 | | |
| 35 | EFH | Beton | Flachdach | 2 | 0 | 0 | | |
| 36 | EFH | Beton | Flachdach | 2 | 1 | 0 | | |
| 37 | EFH | Beton | Pultdach | 0 | 0 | 0 | nein | kein oberirdisches Geschoss |
| 38 | EFH | Beton | Pultdach | 0 | 1 | 0 | nein | nur Untergeschoss, kein oberirdisches Geschoss |
| 39 | EFH | Beton | Pultdach | 1 | 0 | 1 | | |
| 40 | EFH | Beton | Pultdach | 1 | 1 | 0 | | |
| 41 | EFH | Beton | Pultdach | 2 | 0 | 1 | | |
| 42 | EFH | Beton | Pultdach | 2 | 1 | 0 | | |
| 43 | EFH | Beton | Other | 0 | 0 | 0 | nein | kein oberirdisches Geschoss |
| 44 | EFH | Beton | Other | 0 | 1 | 0 | nein | nur Untergeschoss, kein oberirdisches Geschoss |
| 45 | EFH | Beton | Other | 1 | 0 | 0 | | |
| 46 | EFH | Beton | Other | 1 | 1 | 0 | | |
| 47 | EFH | Beton | Other | 2 | 0 | 1 | | |
| 48 | EFH | Beton | Other | 2 | 1 | 6 | | |
| 49 | EFH | Holz | Satteldach | 0 | 0 | 3 | nein | kein oberirdisches Geschoss |
| 50 | EFH | Holz | Satteldach | 0 | 1 | 0 | nein | nur Untergeschoss, kein oberirdisches Geschoss |
| 51 | EFH | Holz | Satteldach | 1 | 0 | 6 | | |
| 52 | EFH | Holz | Satteldach | 1 | 1 | 0 | | |
| 53 | EFH | Holz | Satteldach | 2 | 0 | 25 | | |
| 54 | EFH | Holz | Satteldach | 2 | 1 | 0 | | |
| 55 | EFH | Holz | Flachdach | 0 | 0 | 0 | nein | kein oberirdisches Geschoss |
| 56 | EFH | Holz | Flachdach | 0 | 1 | 0 | nein | nur Untergeschoss, kein oberirdisches Geschoss |
| 57 | EFH | Holz | Flachdach | 1 | 0 | 0 | | |
| 58 | EFH | Holz | Flachdach | 1 | 1 | 0 | | |
| 59 | EFH | Holz | Flachdach | 2 | 0 | 5 | | |
| 60 | EFH | Holz | Flachdach | 2 | 1 | 0 | | |
| 61 | EFH | Holz | Pultdach | 0 | 0 | 0 | nein | kein oberirdisches Geschoss |
| 62 | EFH | Holz | Pultdach | 0 | 1 | 0 | nein | nur Untergeschoss, kein oberirdisches Geschoss |
| 63 | EFH | Holz | Pultdach | 1 | 0 | 0 | | |
| 64 | EFH | Holz | Pultdach | 1 | 1 | 0 | | |
| 65 | EFH | Holz | Pultdach | 2 | 0 | 0 | | |
| 66 | EFH | Holz | Pultdach | 2 | 1 | 0 | | |
| 67 | EFH | Holz | Other | 0 | 0 | 1 | nein | kein oberirdisches Geschoss |
| 68 | EFH | Holz | Other | 0 | 1 | 0 | nein | nur Untergeschoss, kein oberirdisches Geschoss |
| 69 | EFH | Holz | Other | 1 | 0 | 0 | | |
| 70 | EFH | Holz | Other | 1 | 1 | 0 | | |
| 71 | EFH | Holz | Other | 2 | 0 | 0 | | |
| 72 | EFH | Holz | Other | 2 | 1 | 0 | | |

## MFH

| # | Nutzung | Tragwerk | Dach | Geschosse ag | Geschosse bg | n echt | Sinnvoll? | Bemerkung |
|---|---|---|---|---|---|---:|---|---|
| 73 | MFH | Backstein | Satteldach | 0 | 0 | 0 | | |
| 74 | MFH | Backstein | Satteldach | 0 | 1 | 0 | | |
| 75 | MFH | Backstein | Satteldach | 1 | 0 | 0 | | |
| 76 | MFH | Backstein | Satteldach | 1 | 1 | 0 | | |
| 77 | MFH | Backstein | Satteldach | 2 | 0 | 3 | | |
| 78 | MFH | Backstein | Satteldach | 2 | 1 | 0 | | |
| 79 | MFH | Backstein | Flachdach | 0 | 0 | 7 | | |
| 80 | MFH | Backstein | Flachdach | 0 | 1 | 5 | | |
| 81 | MFH | Backstein | Flachdach | 1 | 0 | 0 | | |
| 82 | MFH | Backstein | Flachdach | 1 | 1 | 0 | | |
| 83 | MFH | Backstein | Flachdach | 2 | 0 | 2 | | |
| 84 | MFH | Backstein | Flachdach | 2 | 1 | 3 | | |
| 85 | MFH | Backstein | Pultdach | 0 | 0 | 0 | | |
| 86 | MFH | Backstein | Pultdach | 0 | 1 | 0 | | |
| 87 | MFH | Backstein | Pultdach | 1 | 0 | 0 | | |
| 88 | MFH | Backstein | Pultdach | 1 | 1 | 0 | | |
| 89 | MFH | Backstein | Pultdach | 2 | 0 | 0 | | |
| 90 | MFH | Backstein | Pultdach | 2 | 1 | 0 | | |
| 91 | MFH | Backstein | Other | 0 | 0 | 1 | | |
| 92 | MFH | Backstein | Other | 0 | 1 | 0 | | |
| 93 | MFH | Backstein | Other | 1 | 0 | 0 | | |
| 94 | MFH | Backstein | Other | 1 | 1 | 0 | | |
| 95 | MFH | Backstein | Other | 2 | 0 | 1 | | |
| 96 | MFH | Backstein | Other | 2 | 1 | 0 | | |
| 97 | MFH | Beton | Satteldach | 0 | 0 | 0 | | |
| 98 | MFH | Beton | Satteldach | 0 | 1 | 0 | | |
| 99 | MFH | Beton | Satteldach | 1 | 0 | 0 | | |
| 100 | MFH | Beton | Satteldach | 1 | 1 | 0 | | |
| 101 | MFH | Beton | Satteldach | 2 | 0 | 1 | | |
| 102 | MFH | Beton | Satteldach | 2 | 1 | 0 | | |
| 103 | MFH | Beton | Flachdach | 0 | 0 | 2 | | |
| 104 | MFH | Beton | Flachdach | 0 | 1 | 0 | | |
| 105 | MFH | Beton | Flachdach | 1 | 0 | 0 | | |
| 106 | MFH | Beton | Flachdach | 1 | 1 | 0 | | |
| 107 | MFH | Beton | Flachdach | 2 | 0 | 0 | | |
| 108 | MFH | Beton | Flachdach | 2 | 1 | 0 | | |
| 109 | MFH | Beton | Pultdach | 0 | 0 | 0 | | |
| 110 | MFH | Beton | Pultdach | 0 | 1 | 0 | | |
| 111 | MFH | Beton | Pultdach | 1 | 0 | 0 | | |
| 112 | MFH | Beton | Pultdach | 1 | 1 | 0 | | |
| 113 | MFH | Beton | Pultdach | 2 | 0 | 0 | | |
| 114 | MFH | Beton | Pultdach | 2 | 1 | 0 | | |
| 115 | MFH | Beton | Other | 0 | 0 | 0 | | |
| 116 | MFH | Beton | Other | 0 | 1 | 0 | | |
| 117 | MFH | Beton | Other | 1 | 0 | 0 | | |
| 118 | MFH | Beton | Other | 1 | 1 | 0 | | |
| 119 | MFH | Beton | Other | 2 | 0 | 0 | | |
| 120 | MFH | Beton | Other | 2 | 1 | 0 | | |
| 121 | MFH | Holz | Satteldach | 0 | 0 | 4 | | |
| 122 | MFH | Holz | Satteldach | 0 | 1 | 0 | | |
| 123 | MFH | Holz | Satteldach | 1 | 0 | 0 | | |
| 124 | MFH | Holz | Satteldach | 1 | 1 | 0 | | |
| 125 | MFH | Holz | Satteldach | 2 | 0 | 0 | | |
| 126 | MFH | Holz | Satteldach | 2 | 1 | 0 | | |
| 127 | MFH | Holz | Flachdach | 0 | 0 | 2 | | |
| 128 | MFH | Holz | Flachdach | 0 | 1 | 0 | | |
| 129 | MFH | Holz | Flachdach | 1 | 0 | 1 | | |
| 130 | MFH | Holz | Flachdach | 1 | 1 | 0 | | |
| 131 | MFH | Holz | Flachdach | 2 | 0 | 0 | | |
| 132 | MFH | Holz | Flachdach | 2 | 1 | 0 | | |
| 133 | MFH | Holz | Pultdach | 0 | 0 | 0 | | |
| 134 | MFH | Holz | Pultdach | 0 | 1 | 0 | | |
| 135 | MFH | Holz | Pultdach | 1 | 0 | 0 | | |
| 136 | MFH | Holz | Pultdach | 1 | 1 | 0 | | |
| 137 | MFH | Holz | Pultdach | 2 | 0 | 0 | | |
| 138 | MFH | Holz | Pultdach | 2 | 1 | 0 | | |
| 139 | MFH | Holz | Other | 0 | 0 | 0 | | |
| 140 | MFH | Holz | Other | 0 | 1 | 0 | | |
| 141 | MFH | Holz | Other | 1 | 0 | 0 | | |
| 142 | MFH | Holz | Other | 1 | 1 | 0 | | |
| 143 | MFH | Holz | Other | 2 | 0 | 0 | | |
| 144 | MFH | Holz | Other | 2 | 1 | 0 | | |

## Non-res

| # | Nutzung | Tragwerk | Dach | Geschosse ag | Geschosse bg | n echt | Sinnvoll? | Bemerkung |
|---|---|---|---|---|---|---:|---|---|
| 145 | Non-res | Backstein | Satteldach | 0 | 0 | 0 | | |
| 146 | Non-res | Backstein | Satteldach | 0 | 1 | 0 | | |
| 147 | Non-res | Backstein | Satteldach | 1 | 0 | 0 | | |
| 148 | Non-res | Backstein | Satteldach | 1 | 1 | 0 | | |
| 149 | Non-res | Backstein | Satteldach | 2 | 0 | 0 | | |
| 150 | Non-res | Backstein | Satteldach | 2 | 1 | 0 | | |
| 151 | Non-res | Backstein | Flachdach | 0 | 0 | 8 | | |
| 152 | Non-res | Backstein | Flachdach | 0 | 1 | 0 | | |
| 153 | Non-res | Backstein | Flachdach | 1 | 0 | 1 | | |
| 154 | Non-res | Backstein | Flachdach | 1 | 1 | 0 | | |
| 155 | Non-res | Backstein | Flachdach | 2 | 0 | 2 | | |
| 156 | Non-res | Backstein | Flachdach | 2 | 1 | 0 | | |
| 157 | Non-res | Backstein | Pultdach | 0 | 0 | 1 | | |
| 158 | Non-res | Backstein | Pultdach | 0 | 1 | 0 | | |
| 159 | Non-res | Backstein | Pultdach | 1 | 0 | 0 | | |
| 160 | Non-res | Backstein | Pultdach | 1 | 1 | 0 | | |
| 161 | Non-res | Backstein | Pultdach | 2 | 0 | 0 | | |
| 162 | Non-res | Backstein | Pultdach | 2 | 1 | 0 | | |
| 163 | Non-res | Backstein | Other | 0 | 0 | 0 | | |
| 164 | Non-res | Backstein | Other | 0 | 1 | 0 | | |
| 165 | Non-res | Backstein | Other | 1 | 0 | 0 | | |
| 166 | Non-res | Backstein | Other | 1 | 1 | 0 | | |
| 167 | Non-res | Backstein | Other | 2 | 0 | 0 | | |
| 168 | Non-res | Backstein | Other | 2 | 1 | 0 | | |
| 169 | Non-res | Beton | Satteldach | 0 | 0 | 2 | | |
| 170 | Non-res | Beton | Satteldach | 0 | 1 | 0 | | |
| 171 | Non-res | Beton | Satteldach | 1 | 0 | 0 | | |
| 172 | Non-res | Beton | Satteldach | 1 | 1 | 0 | | |
| 173 | Non-res | Beton | Satteldach | 2 | 0 | 0 | | |
| 174 | Non-res | Beton | Satteldach | 2 | 1 | 0 | | |
| 175 | Non-res | Beton | Flachdach | 0 | 0 | 0 | | |
| 176 | Non-res | Beton | Flachdach | 0 | 1 | 0 | | |
| 177 | Non-res | Beton | Flachdach | 1 | 0 | 2 | | |
| 178 | Non-res | Beton | Flachdach | 1 | 1 | 0 | | |
| 179 | Non-res | Beton | Flachdach | 2 | 0 | 1 | | |
| 180 | Non-res | Beton | Flachdach | 2 | 1 | 0 | | |
| 181 | Non-res | Beton | Pultdach | 0 | 0 | 0 | | |
| 182 | Non-res | Beton | Pultdach | 0 | 1 | 0 | | |
| 183 | Non-res | Beton | Pultdach | 1 | 0 | 0 | | |
| 184 | Non-res | Beton | Pultdach | 1 | 1 | 0 | | |
| 185 | Non-res | Beton | Pultdach | 2 | 0 | 0 | | |
| 186 | Non-res | Beton | Pultdach | 2 | 1 | 0 | | |
| 187 | Non-res | Beton | Other | 0 | 0 | 0 | | |
| 188 | Non-res | Beton | Other | 0 | 1 | 0 | | |
| 189 | Non-res | Beton | Other | 1 | 0 | 0 | | |
| 190 | Non-res | Beton | Other | 1 | 1 | 0 | | |
| 191 | Non-res | Beton | Other | 2 | 0 | 0 | | |
| 192 | Non-res | Beton | Other | 2 | 1 | 0 | | |
| 193 | Non-res | Holz | Satteldach | 0 | 0 | 1 | | |
| 194 | Non-res | Holz | Satteldach | 0 | 1 | 0 | | |
| 195 | Non-res | Holz | Satteldach | 1 | 0 | 0 | | |
| 196 | Non-res | Holz | Satteldach | 1 | 1 | 0 | | |
| 197 | Non-res | Holz | Satteldach | 2 | 0 | 0 | | |
| 198 | Non-res | Holz | Satteldach | 2 | 1 | 0 | | |
| 199 | Non-res | Holz | Flachdach | 0 | 0 | 0 | | |
| 200 | Non-res | Holz | Flachdach | 0 | 1 | 0 | | |
| 201 | Non-res | Holz | Flachdach | 1 | 0 | 0 | | |
| 202 | Non-res | Holz | Flachdach | 1 | 1 | 0 | | |
| 203 | Non-res | Holz | Flachdach | 2 | 0 | 0 | | |
| 204 | Non-res | Holz | Flachdach | 2 | 1 | 0 | | |
| 205 | Non-res | Holz | Pultdach | 0 | 0 | 2 | | |
| 206 | Non-res | Holz | Pultdach | 0 | 1 | 0 | | |
| 207 | Non-res | Holz | Pultdach | 1 | 0 | 0 | | |
| 208 | Non-res | Holz | Pultdach | 1 | 1 | 0 | | |
| 209 | Non-res | Holz | Pultdach | 2 | 0 | 0 | | |
| 210 | Non-res | Holz | Pultdach | 2 | 1 | 0 | | |
| 211 | Non-res | Holz | Other | 0 | 0 | 0 | | |
| 212 | Non-res | Holz | Other | 0 | 1 | 0 | | |
| 213 | Non-res | Holz | Other | 1 | 0 | 0 | | |
| 214 | Non-res | Holz | Other | 1 | 1 | 0 | | |
| 215 | Non-res | Holz | Other | 2 | 0 | 0 | | |
| 216 | Non-res | Holz | Other | 2 | 1 | 0 | | |
