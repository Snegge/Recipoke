# Validierung der Hochschulaufgaben

Statische Bestandsaufnahme vom 18./19.11.2026, ergänzt um den Einkaufslisten-Nachweis vom 20.11.2026. Die Dokumentation definiert einen begründeten Abgabeumfang; sie ist keine vollständige Funktionsabnahme.

## Bestandsgrundlage

Ausgangsrevisionen: Backend `bfb36c4`, Frontend `20e3b64` mit vorhandenen lokalen Änderungen. Der damalige Abgleich bestätigte 437 unveränderte Ausgangsdateien außerhalb der Projektunterlagen. Keine Datenbanken/Geheimnisse ausgewertet und keine Anwendung gestartet; SQLite-Start würde Migrationen ausführen. Vorhandene Quelltexte, Screenshots, Berichte und drei Hochschulvorlagen wurden gelesen ([Quellen](nachweise/QUELLEN.md)). PDF-Textextraktion belegt nicht das vollständige Layout oder Fettmarkierungen.

## Aufgabenabgleich

| Anforderung | Nachweis | Grenze / offene Entscheidung |
|---|---|---|
| Vision mit Zielgruppe, Problem und Nutzen | [Vier Sätze und UC-01 bis UC-05](wiki/Vision.md) | Kernumfang ist Vorschlag, A-01 |
| Vollständiger persönlicher Rezeptablauf | [US-01 bis US-08](user-stories/CORE.md) | Vorhandener Code, fachliche Abnahme offen |
| Erweiterungen als normale Issues mit `epic` | [Backlog](BACKLOG.md), sechs bestehende Epics | Einkaufslisten zusätzlich in US-09 bis US-14 konkretisiert |
| Story-Vorlage mit Voraussetzungen, Aufgaben, Kriterien und Testfällen | [Kernstories](user-stories/CORE.md), [Einkaufslisten](user-stories/SHARED-SHOPPING.md) | Lokale Überarbeitung, noch nicht in GitLab übernommen |
| Qualitätsszenarien, Schwerpunkt Änderbarkeit | [Utility Tree](wiki/Utility-Tree.md): fünf Kernszenarien, drei ergänzende Shopping-Szenarien | Aufwands-/Usabilityziele nicht als Messwerte ausgeben |
| Drei bis fünf Hauptansichten | [Fünf Kernansichten und zwei Dialogzustände](wireframes/README.md), drei Shopping-Ansichten | SVG/PNG-Entwürfe vorhanden; kein neuer Funktionsnachweis |
| API aus Interaktionen ableiten | [API-01 bis API-35](wiki/API-Entwurf.md) | Bestehende Pfade/Versionen; lokale Anzeigeaktionen ohne erfundene Endpunkte |
| Stack begründen | [Technologieentscheidung](decisions/ADR-001-Technologie-Stack.md) | Nachträgliche Bewertung; Vorerfahrung ist Annahme |
| Quellen und Übernahme nachvollziehbar halten | [Q-01 bis Q-09](nachweise/QUELLEN.md), [GitLab-Migration](../migration/README.md) | Aktives Ziel RLP 62335; Quellprojekt bleibt historisch |

## Begründete Core-Abgrenzung

Kern ist Zugang, geschützter Kochbuchkontext, Suche, manuelles Erfassen, Lesen, versionsgeschütztes Ändern, optionales Foto und bewusstes Löschen. Mengen und Reihenfolge gehören zu einem vollständigen Rezept. Rollenprüfung und Konfliktschutz gelten auch für bereits geteilte Bestände.

Ein aktives eingeladenes Konto mit persönlichem Kochbuch wird vorausgesetzt. Kontobereitstellung, zusätzliche Kochbücher/Freigaben, Import, Einkaufslisten, PWA und Darstellung sind Erweiterungen. „Außerhalb des Cores“ bedeutet weder fehlende Implementierung noch Entfernung bestehender Funktionen. Portionsskalierung und Zutatenhäkchen bleiben lokale Ergänzungen ohne eigenen Schreibendpunkt.

## Statusvokabular

| Begriff | Aussage |
|---|---|
| im Code vorhanden | Zusammenhängender statischer Implementierungspfad, allein kein Laufzeitnachweis |
| teilweise vorhanden | Genannter Teil fehlt oder ist Entwurf |
| geplant | Zurückgestellt, nicht als umgesetzt gezählt |
| vorgeschlagene Verbesserung | Kein umgesetzter oder bestätigter Produktbeschluss |
| automatisiert geprüft | Nur die datierten, ausdrücklich ausgeführten Fälle |
| Abnahme offen | Fachliche Freigabe steht unabhängig vom Implementierungsstand aus |

## Annahmen und offene Fragen

- **A-01:** Der Lehrende hat keinen verbindlichen individuellen Kernumfang vorgegeben. Acht Kernstories sind der begründete Vorschlag; IDs bei späterer Anpassung erhalten.
- **A-02:** Vorerfahrung mit C#/.NET und Angular/TypeScript ist angenommen, nicht aus der Codebasis quantifizierbar.
- **A-03:** Synthetische aktive Konten und ein zugängliches Kochbuch stehen zur Abnahme bereit.
- **A-04:** Dokumentationssprache ist Deutsch. Technische Bezeichner und bestehende UI-Beschriftungen bleiben Referenzen, keine beauftragte Produktübersetzung.
- **A-05:** Zeit-/Aufwands-/Usabilitywerte des Utility Trees sind Planungsziele.
- SDK 10.0.401 ist dokumentierter Prüfstand, mangels `global.json` kein Repository-Pin. Diese Redaktion ändert keine Konfiguration.
- Laufzeitabnahme des gesamten aktuellen Arbeitsstands, physische Geräte und Live-Importanbieter bleiben offen.

## Ergänzung: Einkaufslisten auf Main

[Revisionsvergleich und Tests](../verification/shared-shopping-main.md) belegen enthaltenen Featureumfang; sechs Backend-Transaktionsstarts verwenden inzwischen die gemeinsame PostgreSQL-fähige Hilfe. Die Einkaufslisten im aktuellen Frontend-Main entsprechen dem Feature. [Stories](user-stories/SHARED-SHOPPING.md), [Wireframes](wireframes/SHARED-SHOPPING.md) und [Wiki](wiki/README.md) dokumentieren den Bestand. Keine neue PostgreSQL-/Produktions- oder Geräteabnahme und keine automatische Issue-Schließung.

Historische Übernahme: [Prüfprotokoll](https://gitlab.rlp.net/mab-ws2026/recipoke/-/blob/efffae8373ab5cbbbc90a75b8a558549bb6376c0/docs/gitlab-blueprint/PRUEFPROTOKOLL.md).
