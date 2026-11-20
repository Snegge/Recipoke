# Mengenstrings und Einheiten

`quantity` ist ein String, keine JSON-Zahl und nicht null. Beispiele: `"2"`, `"0.5"`, `"1/2"`, `"1 1/2"`, `"3-4"`, `"1/2-1 1/2"`. Alte Clients mit Zahlenvertrag sind inkompatibel; Backend und Frontend gemeinsam aktualisieren.

## Speicherung und Validierung

Dezimalkomma wird zu Punkt, Bereichstrenner `–`, `—`, `to`, `bis` zu `-`, unterstützte Unicode-Brüche zu ASCII-Brüchen. Brüche bleiben rational, ohne vorherige Fließkommaannäherung. Beide Bereichsgrenzen liegen aufsteigend zwischen **0.001 und 100000**, Eingabe und normalisierte Ausgabe haben höchstens **64 Zeichen**. Negative Werte, null, Nenner null, ungültige Syntax und Grenzüberschreitungen werden abgewiesen. `toTaste` verlangt exakt `""`.

Unvollständige Importentwürfe behalten Originaltext, `requiresReview` und Begründung. Speichern verlangt gültige Menge/Einheit; Ausnahme ist `toTaste`. Verpackungsanzahlen nutzen `pack`, `can`, `jar`; Angaben wie „à 175 g“ bleiben Notizen. Kein Glasvolumen wird erfunden. Erst nach Prüfung erkannter Einheiten darf fehlende Einheit zu `piece` werden. Nicht unterstützte Einheiten und fehlende Mengen bleiben ungeklärt, außer bei ausdrücklichem „nach Geschmack“/„to taste“.

## Umrechnung

| Quelle | Zieleinheit | Exakter Faktor | Regel |
|---|---|---|---|
| lb, lbs, pound(s) | g | 453.59237 | Avoirdupois-Masse |
| oz, ounce(s) | g | 28.349523125 | Masse; ausdrückliche Flüssigkeitsvarianten zuerst erkennen |
| US customary cup | ml | 236.5882365 | Standard ohne weitere Angabe; Prüfung erforderlich |
| Imperial cooking cup | ml | 284.130625 | Halber imperialer Pint |
| Metric cooking cup | ml | 250 | Kochkonvention; Prüfung wegen unterschiedlicher Definitionen |
| UCUM metric cup / US legal cup | ml | 240 | Ausdrückliche Definition |
| US fluid ounce | ml | 29.5735295625 | Standard ohne weitere Angabe; Prüfung erforderlich |
| Imperial fluid ounce | ml | 28.4130625 | Ausdrücklich UK/imperial |
| Metric fluid ounce | ml | 30 | UCUM-Konvention; Prüfung erforderlich |
| Deutsches Pfund | g | 500 | Deutsche Rezeptannahme mit Prüfhinweis; nicht englisches lb |

Beide Bereichsgrenzen werden exakt rational multipliziert. Erst das Endergebnis auf drei Dezimalstellen runden, halbe Werte von null weg; keine Endnullen oder Exponentialschreibweise. Grenzen vor Rundung prüfen, kleine positive Mengen nicht still zu null machen. Ohne Umrechnung bleiben Brüche erhalten. Volumen wird ohne Dichteangabe nicht in Masse umgerechnet. `TL`/`EL` bleiben 5/15 ml; unpräzise englische Löffelaliase behalten den Prüfhinweis, ausdrückliche US-Löffel werden in ml umgerechnet.

Grundlage: [UCUM 2.2](https://github.com/ucum-org/ucum/blob/ef4c31cd7d3bc81de1a1bf2cc8414bf502b6304f/ucum-essence.xml): lb = 7000 grains, grain = 64.79891 mg, oz = lb/16; US gallon = 231 Kubikzoll mit Zoll = 2.54 cm; US cup = 16 US tablespoons; imperial gallon = 4.54609 l und fluid ounce = gallon/160. Weitere NIST-/UK-Quellen stehen in `MeasurementUnits.json`. Die 250-ml-Kochkonvention ist ausdrücklich von UCUMs 240 ml getrennt.

## Migration

Für Altbestände den vollständigen [Konten-Upgradeablauf](accounts-and-cookbooks.md#upgrade-an-existing-installation) verwenden. API stoppen und gesamten Datenbestand samt Schlüsseln/Journals sichern; tatsächliches `DataDirectory` verwenden. Die EF-Design-Time-Datei `design-time.db` ist kein Bestandsziel. SQLite startet mit Migrationen, PostgreSQL folgt der [Cloud-Anleitung](cloud-deployment.md).

`StringIngredientQuantities` übernimmt vorhandene invariante TEXT-Dezimalwerte ohne REAL-/Float-Zwischenschritt; null wird `""`. Nur die Zutatentabelle wird für die Pflichtspalte neu aufgebaut; IDs, Reihenfolge, Notizen, Rezeptzuordnung, Index und Fremdschlüssel bleiben erhalten. Rezepte, Schritte, Bilder und Schlüssel ändern sich nicht. Referenz: `string-ingredient-quantities.sql`.

Ein Schemarückbau wird verweigert, weil Brüche/Bereiche im alten Dezimalvertrag nicht darstellbar sind. Wiederherstellung verlangt Vor-Upgrade-Backup und beide alten Anwendungsversionen. Die Mengenmigration ändert keine Zugangsdaten; beim zusätzlichen Kontenupgrade ist dagegen Bootstrap und neue Anmeldung erforderlich.

## Prüfungen

Konsolenrunner und `tests/integration.py` prüfen Parser, Zutaten, JSON-LD einschließlich PropertyValue, Validierung und Migration unter deutscher Kultur sowie Speichern/Neuladen/Neustart. `tests/check_shared_contracts.py FRONTEND` vergleicht Einheiten und Testdaten beider Repositories; Befehle in der [README](../README.md#prüfungen-und-vertragssynchronisation).

Clientseitige Portionsskalierung beginnt immer beim gespeicherten Original und skaliert beide Bereichsgrenzen, ohne Rezeptänderung. Ungültige Altwerte bleiben mit einem Hinweis unverändert sichtbar. Frontend-Tests decken Eingabe, Einheitenwechsel, Entwurfsprüfung und Portionsänderung ab.
