# Zusammenfassung Datengrundlage

Stand 15.12.2026. Details: [Entscheidungslog](entscheidungslog.md).

## Befunde
- **Doppelte:** Alle 510 GBDB-Gebäude aus Frankreich sind Kopien von CSTB. Fast alle Notebooks rechnen damit.
- **Geschosse ag = 0** heisst „fehlend“ (85 EFH).
- **Zielgrösse** = nur graue Emissionen. Passt zu RE2020 `Icconstruction`.
- **Variablenauswahl** war bisher nur nach Datenmenge, nicht nach Relevanz. Die PCA hatte keinen Einfluss.

## Neue Datengrundlage
Nur `CSTB_processed`: 487 → mit Zielgrösse 463 → Neubau 462 → EFH 333 → ohne exakte Doppelte **330**.

Nur Frankreich, weil RE2020 nur dort gilt und die Methode einheitlich ist (50 J., INIES).

## Variablen
- **Input:** Dach, Tragwerk (vorläufig), Antragsjahr (→ Schwelle 10.6 / 9.5 / 8.3)
- **Offen:** GFA
- **Gestrichen:** Geschosse ag und bg (viele fehlende Werte, kleiner Effekt), Nutzungstyp (jetzt Scope: EFH)

## Vorgehen
- Anteil über Schwelle pro Kombination + Hypothesentest (statt Monte Carlo)
- Pro Aussage ca. 50 Gebäude für ± 10 Prozentpunkte

## Offen
GFA prüfen · Dachklassen · Tragwerk · Bezugsfläche RE2020 · Präzisionsziel · Wechsel von Monte Carlo zu Hypothesentest mit Dozent klären
