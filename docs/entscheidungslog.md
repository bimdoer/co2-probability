# Entscheidungslog: Datenaufbereitung und Feature-Auswahl

Hier steht, wo wir vom [Projekt-Pitch](projekt_pitch.md) abweichen und warum. Jeder Entscheid hat eine ID, damit Notebooks und Code darauf verweisen können (z. B. `# siehe D04`).

**Status:** ✅ entschieden und begründet · ⚠️ umgesetzt, aber Begründung fehlt oder ist widersprüchlich · ❓ offen, Team muss entscheiden

Stand: 14.12.2026. Zahlen nachgerechnet aus `data/raw/wer_MC_data_org.xlsx` mit der Pipeline aus `notebooks/eda_melanie_updated.ipynb`.

---

## 1. Übersicht: Pitch vs. aktueller Stand

| Pitch-Attribut | Aktuell | Entscheid |
|---|---|---|
| `bldg_struct_type` | auf 3 Klassen reduziert: Brick / Concrete / Wood | D05 |
| `bldg_roof_type` | genutzt; „Single pitched roof“ teils mit „Other“ zusammengelegt | D07 |
| `bldg_area_gfa` | **nicht genutzt** | D02 |
| `bldg_volume_gbv` | **nicht genutzt**: in beiden Quellen zu 0 % befüllt | D02 |
| `bldg_floors_ag` | genutzt, nur ≤ 2 | D04, D11 |
| `bldg_floors_bg` | im Notebook `probability_mix` entfernt, in `synthesise_ghg.py` noch drin | D08 |
| `bldg_use_type` / `bldg_use_subtype` | zu `use_type` zusammengeführt; teils nur „Single family house“ | D06 |
| *(neu)* `bldg_project_status`, `site_country` | nur als Filter genutzt | D04 |
| **Methode:** Regression + Residuen + Monte Carlo | Wahrscheinlichkeitstabelle pro Kombination + synthetische Daten | D10 |

---

## 1b. Was die Feature-Auswahl tatsächlich bestimmt hat

Ein datengestützter Relevanznachweis (welches Merkmal erklärt GHG?) wurde **bisher nicht gemacht**. Die Auswahl ergab sich in vier Stufen:

| Stufe | Kriterium | Wo | Effekt |
|---|---|---|---|
| 1. Fachliche Vorauswahl | Früh in der Planung verfügbare Gebäudeparameter | Pitch | 8 Kandidaten-Attribute |
| 2. Datenverfügbarkeit | Attribut überhaupt befüllt; vollständige Zeilen; Filter auf homogene Teilmenge | `eda_melanie_updated` | Volumen fällt weg (0 % befüllt); GFA wird ohne Begründung nicht geladen; 1673 → 409 Zeilen (D02–D05) |
| 3. Abdeckung der Kombinationen | Möglichst viele Merkmalskombinationen sollen mit echten Fällen besetzt sein | `probability_mix` (Coverage-Analyse) | `floors_bg` und `use_type` entfernt, Dachklassen zusammengelegt (D07, D08) |
| 4. Visuelle Prüfung | KDE-Plots der Zielgrösse je Gruppe | `eda_melanie_updated` | Angeschaut, aber kein Entscheid festgehalten |

**Konsequenz:** Merkmale wurden danach behalten, ob genug Daten vorhanden sind, und nicht danach, ob sie GHG erklären. Für den Bericht muss das so formuliert werden. Optional lässt sich eine Relevanzanalyse auf dem finalen Datensatz nachholen, z. B. Kruskal-Wallis + η² je Merkmal oder Permutation Importance aus einem einfachen Random Forest.

**Gedanke Manuel** Allenfalls die Relevanzanalyse prüfen, Begründung für Auswahl Parameter auch aus fachlicher Logik definieren. Es ist spannend, dass die Tragwerksart fast keinen Einfluss hat. Es stellt sich die Frage, ob durch die Berechnung pro Jahr plötzlich der Betrieb im Vordergrund steht. Müssen wir die Vorhersage noch differenzierter machen? Im Datensatz prüfen, ob CO2 zwischen Bauzeit und Betrieb unterschieden wird.

**Was die Auswahl nicht bestimmt hat:**
- **PCA** (`pca.ipynb`): siehe D14.
- **Cramér's V** (`eda_melanie_updated`, Heatmap): `GHG_sum_em_m2a` wird dort als Kategorie mit Hunderten Ausprägungen behandelt. Dadurch fallen die V-Werte zur Zielgrösse künstlich hoch aus. Für die Relevanz der Merkmale ist die Heatmap nicht aussagekräftig, sinnvoll ist nur der Teil, der die Merkmale untereinander vergleicht.

**Gedanke Manuel** Nach meinem Verständnis hat der PCA eine Aussage über den Zusammenhang der Merkmale gemacht, aber keine Aussage darüber, ob sie einen Einfluss aufdie Emissionen haben. Der PCA kann aber hier trotzdem helfen zu sagen, welche Merkmale redundant sind.

### Erkenntnis: Kriterien, wann eine Variable sinnvoll ist

Ob eine Variable sinnvoll ist, beurteilen wir mit Kriterien, die **vor** der Auswertung festgelegt werden:

| # | Frage | Womit prüfen |
|---|---|---|
| 1 | **Verändert die Variable die Zielgrösse?** Bei uns heisst das: die Überschreitungswahrscheinlichkeit | χ² auf Überschreitung (p-Wert) **und** wie gross der Unterschied ist (z. B. 13 % vs. 36 %) |
| 2 | **Gibt es genug Daten pro Ausprägung**, um den Wert verlässlich zu schätzen? | Fallzahl pro Gruppe (Faustregel ≥ 20–30) |
| 3 | **Bringt sie etwas Neues**, oder sagt sie dasselbe wie eine andere Variable? | Abhängigkeit zwischen den Merkmalen (z. B. Flachdach ↔ MFH) |
| 4 | **Ist sie früh in der Planung bekannt?** | Fachlich, aus dem Pitch |

Ergänzend gilt:
- **Signifikanz und Effektgrösse zusammen betrachten.** Bei vielen Daten wird auch ein winziger Unterschied signifikant, bei wenigen bleibt auch ein grosser unbestätigt.
- **Lagetests reichen nicht.** Kruskal-Wallis erkennt vor allem, ob eine Gruppe tendenziell höhere Werte hat, aber kaum Unterschiede in der Streuung. Für Überschreitungswahrscheinlichkeiten zählt der obere Rand der Verteilung. Deshalb prüfen wir mit χ² auf Überschreitung und mit Anderson-Darling (ganze Verteilung).
- **Variablen auch gemeinsam prüfen.** Mit einer logistischen Regression auf „über der Schwelle ja/nein“ lässt sich testen, ob eine Variable noch etwas beiträgt, wenn die anderen bereits bekannt sind.

**Vorläufige Anwendung** (nur EFH, 357 echte Zeilen, Schwelle = 75 %-Quantil = 13.2; noch ohne Notebook und ohne gemeinsamen Test):

| Variable | Effekt auf P(> 13.2) | χ² p | Datenlage | Vorläufiges Urteil |
|---|---|---|---|---|
| Dach | Satteldach 17 %, Other 13 %, Flachdach 36 %, Pultdach 46 % | 0.002 | Flach- und Pultdach haben wenige Fälle | behalten; Pultdach eher zu Flachdach statt zu „Other“ (betrifft D07) |
| Geschosse ag | 0: 27 %, 1: 19 %, 2: 13 % | 0.019 | ok | behalten, sobald D11 geklärt ist |
| Tragwerk | Holz 10 %, Backstein 18 %, Beton 29 % | 0.15 | Holz und Beton haben wenige Fälle | unsicher: fachlich plausibel, statistisch nicht belegt |
| Geschosse bg | 0: 19 %, 1: 15 % | 0.59 | grösstenteils fehlende Werte | weglassen |
| Nutzungstyp | über alle Gebäude stärkster Effekt (η² = 0.16) | – | MFH und Non-res haben wenige Fälle | als Scope festlegen (nur EFH), nicht als Variable |

---

## 2. Entscheide

### D01 – Datenquellen ✅/⚠️
- **Was:** Die Sheets `CSTB_processed` (487 Zeilen) und `GBDB_data` (1294 Zeilen) aus `wer_MC_data_org.xlsx` werden zusammengeführt. Laut Pitch war nur GBDB vorgesehen.
- **Warum:** *Begründung ergänzen.*
- **Achtung:** CSTB ist grösstenteils eine Teilmenge von GBDB-Frankreich: 532 Treffer bei gleicher GFA, gleichem Subtyp und gleichem GHG-Wert. `drop_duplicates()` erkennt diese Doppelten nicht, weil sich die Stockwerkangaben unterscheiden (siehe D11). Im Moment fliegen die GBDB-Kopien nur zufällig raus, weil sie NaN-Stockwerke haben. Im finalen Datensatz kommen 372 Zeilen aus CSTB und 37 aus GBDB.

### D02 – GFA und Volumen nicht verwendet ⚠️
- **Was:** `bldg_area_gfa` und `bldg_volume_gbv` werden gar nicht erst geladen.
- **Volumen:** in beiden Sheets 0 Werte, also **nicht verfügbar**. Begründung ✅
- **GFA:** in CSTB zu 100 % befüllt, in GBDB zu 82 %. Sie **wäre verfügbar**. Die Begründung fehlt. Vermutlich passt eine stetige Variable nicht zum Ansatz „Wahrscheinlichkeit pro Kombination“ (D10). Falls ja, so festhalten oder GFA in Klassen einteilen (z. B. `bldg_area_interval`).

### D03 – Nur vollständige Zeilen (Complete-Case) ✅/⚠️
- **Was:** Zeilen mit NaN oder „No data“ in einer der 9 Spalten werden entfernt: 1673 → 600 Zeilen.
- **Warum:** *ergänzen.* Der Pitch nannte Imputation als Alternative. Grösster Verlust durch `bldg_floors_bg` (1021 NaN) und `bldg_floors_ag` (430 NaN).

### D04 – Filter auf Neubau, Frankreich, ≤ 2 Obergeschosse ⚠️
| Filter | Zeilen danach | Begründung |
|---|---|---|
| `New Built` | 594 | *ergänzen* (wahrscheinlich: Sanierung/Bestand sind nicht vergleichbar) |
| `France` | 525 | *ergänzen* (wahrscheinlich: homogene LCA-Methode, siehe Pitch „heterogene Scopes“) |
| `bldg_floors_ag <= 2` | 410 | *fehlt* (wahrscheinlich: zu wenig Fälle ab 3 OG, nur 1–51 pro Stufe) |
| Struktur zuordenbar (D05) | 409 | – |

Folge: Das Modell gilt nur für **französische Neubauten mit max. 3 Geschossen**. Das gehört so in den Bericht.

### D05 – Tragwerk auf 3 Materialklassen reduziert ⚠️
- **Was:** `get_struct_type()` legt Frame und Massiv zusammen. Steel und Other werden entfernt.
- **Nebeneffekt:** „frame concrete/wood“ wird zu **Wood**, weil zuerst auf „wood“ geprüft wird. Das passiert eher zufällig als bewusst. Bitte entscheiden.
- **Warum Frame und Massiv zusammenlegen:** *ergänzen.*

### D06 – Nutzungstyp ⚠️ (widersprüchlich)
- In `eda_melanie_updated`: Residential → Subtyp (EFH/MFH), alles andere → „Non-residential“ (Office, Schule, Hotel … in einer Klasse).
- Commit `4f10bfb` „remove non-residential“: der Filter in `dist_analysis_mel` ist jetzt auskommentiert.
- In `probability_mix`: nur noch „Single family house“, `use_type` wird entfernt.
- In `synthesise_ghg.py`: `use_type` ist wieder Feature, inkl. Non-residential.
- **❓ Entscheiden:** Was ist der Scope? Wenn nur EFH, dann einheitlich in der Pipeline umsetzen.

### D07 – Dachform: „Single pitched“ → „Other“ ✅/⚠️
- **Was** (`probability_mix`): „Single pitched roof“ wird mit „Other“ zusammengelegt.
- **Warum:** Für fast keine Kombination gibt es alle Ausprägungen, und die Verteilung der Zielgröße ist ähnlich (Histogramm im Notebook). ✅
- **Aber:** In `synthesise_ghg.py` ist das nicht übernommen, dort gibt es 4 Dachklassen.

### D08 – Features wegen zu wenig Kombinationen entfernt ⚠️
- **Was** (`probability_mix`, Coverage-Analyse): Bei EFH sind nur 28 von 72 Kombinationen beobachtet. Am Ende bleiben `bldg_floors_ag`, `bldg_roof_type` und `struct_type`, d. h. `bldg_floors_bg` und `use_type` fliegen raus.
- **Begründung** steht im Notebook als Markdown. Sie gehört aber hier hin, mit dem Kriterium (z. B. „min. X Fälle pro Zelle“).
- **Widerspruch:** `synthesise_ghg.py` und alle CSVs in `data/processed/ghg_*` nutzen **alle 5 Features**.

### D09 – Synthetische Daten auffüllen ❓
- **Was:** `synthesise_ghg.py` füllt jede „plausible“ Kombination auf 20 Zeilen auf (Resampling + Jitter + Back-off).
- **Ausmass:** 3256 Zeilen, davon **2847 synthetisch (87 %)**. **166 von 216 Zellen haben keine einzige echte Beobachtung.**
- **Problem:** `dist_analysis_mel` passt die Verteilungen auf diesen aufgefüllten Daten an. Damit sind die Q-Q-Plots ein Zirkelschluss: Sie prüfen vor allem den Jitter-Generator.
- **❓ Entscheiden:** Synthetische Daten nur für Demo/Lookup verwenden oder ganz weglassen und stattdessen Features weiter reduzieren (D08)? In jedem Fall gilt: Verteilungsanalyse nur auf echten Daten.

### D10 – Methodenwechsel gegenüber Pitch ⚠️
- **Pitch:** Regression (linear/Ridge/RF) → Residuenverteilung → Monte Carlo.
- **Aktuell:** Empirische Verteilung pro Merkmalskombination → `P(GHG > Schwellenwert)`-Lookup.
- **Warum:** *ergänzen.* Das ist die grösste Abweichung vom Pitch und muss im Bericht begründet werden.

### D11 – Bedeutung von `bldg_floors_ag = 0` ❓ (kritisch)
- In CSTB haben 122 Gebäude `floors_ag = 0`. **Dieselben Gebäude haben in GBDB `NaN`** (132 von 135 Treffern). Wahrscheinlich ist „0“ also ein **mit 0 aufgefüllter fehlender Wert** und keine echte Kategorie. Genauso bei `floors_bg` (CSTB: 406 × 0, GBDB-Frankreich: nur 81 Werte befüllt).
- Gegenprobe: Ein EFH mit 96 m² und „0 Obergeschossen“ ist physisch sinnlos. Und laut Attribut-Doku beginnt `bldg_floors_ag_interval` bei 1.
- **Betrifft 29 % des finalen Datensatzes.**
- `synthesise_ghg.py` sagt dagegen *„bldg_floors_* == 0 is a genuine category“*.
- **❓ Entscheiden:** 0 als NaN behandeln (dann fallen ~120 Zeilen weg) oder als „R+0 / nur Erdgeschoss“ interpretieren? Wenn Letzteres: mit der CSTB-Doku belegen.

### D12 – Plausibilitätsregeln für Kombinationen ⚠️
Die aktuellen Regeln in `synthesise_ghg.plausible()`:
1. MFH / Non-residential mit `floors_ag = 0` → unplausibel
2. `floors_ag = 0` und `floors_bg = 1` → unplausibel

**Diese Regeln widersprechen den echten Daten:** MFH / Brick / Flat / 0 / 0 hat 7 echte Zeilen, MFH / Brick / Flat / 0 / 1 hat 5 echte Zeilen, Non-res / Brick / Flat / 0 / 0 hat 8 echte Zeilen. Das ist ein weiteres Indiz für D11.

Weitere Kombinationen, die man ausschliessen oder zumindest prüfen sollte, sobald D11 geklärt ist:
- EFH mit Flachdach und Massivbau Beton und Untergeschoss: physisch möglich, aber in FR-Daten kaum vorhanden. Nicht synthetisch erzeugen.
- Non-residential als eine Klasse: Büro, Schule und Spital in einer Zelle zu mitteln ist inhaltlich fragwürdig (Mittelwert ~23 vs. ~12 bei EFH).
- **Grundsatz-Vorschlag:** Statt „kartesisches Produkt minus Ausschlussliste“ nur **beobachtete Kombinationen mit ≥ N echten Fällen** zulassen. Dann braucht es keine Plausibilitätsregeln mehr.

### D13 – Zielvariable gerundet ⚠️
- `GHG_sum_em_m2a` wird auf 1 Nachkommastelle gerundet. Kleine Ursache, aber sie erzeugt künstliche Ties und zusätzliche „Duplikate“. *Begründen oder entfernen.*

### D14 – PCA hatte keinen Einfluss auf die Auswahl ✅
- **Was:** `pca.ipynb` (Commit `8aa68af`, 27.10.2026) auf 559 Zeilen aus allen Ländern, inkl. GFA und `inv_mat_1_type`, One-hot-kodiert (35 Spalten).
- **Warum nicht verwendet:**
  1. Die Zielgrösse wird vor der PCA entfernt. Die PCA ist unüberwacht und zeigt nur, wie die Merkmale untereinander variieren, nicht ihre Relevanz für GHG.
  2. Keine klare Struktur: PC1 erklärt 17 % der Varianz, PC2 12 %. Für 70 % braucht es ~10 von 35 Komponenten.
  3. Rechenfehler:
     - `W = X @ R` statt standardisierte Daten mal Eigenvektoren.
     - `W[0, :]` ist das erste Gebäude, nicht die Ladungen von PC1.
     - GFA geht unskaliert ein.
     - `np.linalg.eig` statt `eigh` liefert komplexe Werte.
  4. Andere Datengrundlage als der finale Datensatz (D04).
- **Folge:** Es gibt kein Fazit im Notebook, und kein späterer Schritt bezieht sich darauf. Für gemischte kategoriale Daten wäre MCA/FAMD geeigneter, für die Relevanzfrage ein überwachtes Verfahren (siehe Abschnitt 1b).

---

## 3. Reproduzierbarkeit

- `cleaned_filtered_data.csv` wird in `eda_melanie_updated` erzeugt, aber der Export ist **auskommentiert**. Man kann also nicht nachvollziehen, welcher Stand in `data/processed/` liegt. (Er hat aktuell 409 Zeilen und passt zur Pipeline.)
- Vorschlag: Die Filterschritte D03–D07 in **eine** Funktion in `src/` verschieben, z. B. `prepare_data.py`, mit einem Kommentar `# D0x` pro Schritt. Alle Notebooks laden dann von dort.
