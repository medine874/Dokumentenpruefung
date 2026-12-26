# Dokumentenpruefung

### Kleines Python-Skript zum Prüfen von XML-Einträgen
## Vorgehen

1. **Ausgangsdatei:** Ich habe eine `xml.xml` mit `<Eintrag>`-Blöcken (`<ID>`, `<Titel>`, `<Version>`) verwendet.
2. **Prüfung mit Python (`export.py`):** Das Skript liest die Datei ein, zerlegt sie mit `split` und prüft mit einer einfachen `if`-Bedingung, ob `Titel` nicht leer ist und `Version` mit `v` beginnt.
3. **Ausgabe:** Fehlerhafte Einträge komplett in `errors.csv` (getrennt durch Semikolon).

## Warum die Einträge als Fehler gelandet sind

Wichtig: Das Skript markiert **nicht** einzelne Spalten als fehlerhaft und prüft auch nicht, ob ein Titel „inhaltlich“ stimmt. Sobald ein Eintrag die Regel nicht erfüllt, wird der ganze Eintrag in `errors.csv` geschrieben:

- **MIS-2 (`Report`, `1.0`):** Die Version beginnt nicht mit `v` (es fehlt das führende `v`).
- **MIS-3 (`Sicherheit`, leer):** Die `<Version>` fehlt komplett (ist leer).
