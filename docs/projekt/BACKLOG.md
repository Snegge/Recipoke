# Priorisierter Entwicklungs- und Abnahmebacklog

Stand: 20.11.2026; ursprüngliche statische Einordnung vom 18.11.2026. **P0:** unverzichtbarer persönlicher Ablauf und Schutz vorhandener Daten. **P1:** vervollständigende Core-Pflege. **P2:** fachliche Erweiterungen. **P3:** Komfort. Innerhalb gleicher Priorität gilt die Reihenfolge unten unter Beachtung der Abhängigkeiten. Für bereits vorhandenen Code bedeutet die nächste Arbeit zunächst Abgleich/Abnahme, keine Neuimplementierung.

Lokale [Kernstory-Entwürfe](user-stories/CORE.md) und [Einkaufslisten-Stories](user-stories/SHARED-SHOPPING.md) dienen dem Review. Die Tabelle verlinkt bestehende GitLab-Issues; die stabilen US-/EPIC-IDs bleiben erhalten. Implementierungsstand und Prüfstatus werden getrennt. Statische Sichtung allein schließt keine Story. UX-01 bis UX-03 sind ausschließlich [Entwurfsvorschläge](https://gitlab.rlp.net/mab-ws2026/recipoke/-/wikis/Wireframes#entwurfsvorschläge).

| ID / Titel | Priorität | Core/Erweiterung | Vorgeschlagene Labels | Abhängigkeiten | Entwicklungsstand | Prüfstatus / späterer Issue-Status |
|---|---|---|---|---|---|---|
| [US-01 – Persönlichen Zugang öffnen und beenden](https://gitlab.rlp.net/mab-ws2026/recipoke/-/work_items/1) | P0 | Core | core, story, priority:P0, area:auth, verification:pending | Bestehendes aktives Konto/Setup | im Code vorhanden | statisch geprüft; offen |
| [US-02 – Das passende Kochbuch wählen](https://gitlab.rlp.net/mab-ws2026/recipoke/-/work_items/2) | P0 | Core | core, story, priority:P0, area:cookbooks, verification:pending | US-01; bestehendes persönliches Kochbuch | Fachfunktion vorhanden; UX-01 ergänzend offen | statisch geprüft; offen |
| [US-03 – Rezepte über Titel oder Zutat finden](https://gitlab.rlp.net/mab-ws2026/recipoke/-/work_items/3) | P0 | Core | core, story, priority:P0, area:recipes, verification:pending | US-02; synthetische Rezeptdaten | im Code vorhanden | statisch geprüft; offen |
| [US-04 – Ein eigenes Rezept erfassen](https://gitlab.rlp.net/mab-ws2026/recipoke/-/work_items/4) | P0 | Core | core, story, priority:P0, area:recipes, verification:pending | US-02; Schreibrecht | im Code vorhanden | statisch geprüft; offen |
| [US-05 – Nach Rezept kochen und Portionen anpassen](https://gitlab.rlp.net/mab-ws2026/recipoke/-/work_items/5) | P0 | Core | core, story, priority:P0, area:recipes, verification:pending | US-02; üblich US-03 | Fachfunktion vorhanden; UX-02 ergänzend offen | statisch geprüft; offen |
| [US-06 – Ein Rezept ohne stillen Datenverlust korrigieren](https://gitlab.rlp.net/mab-ws2026/recipoke/-/work_items/6) | P0 | Core | core, story, priority:P0, area:recipes, verification:pending | US-04 Feldregeln, US-05 Einstieg | im Code vorhanden | statisch geprüft; offen |
| [US-07 – Ein Rezept mit einem eigenen Foto wiedererkennen](https://gitlab.rlp.net/mab-ws2026/recipoke/-/work_items/7) | P1 | Core | core, story, priority:P1, area:recipes, verification:pending | US-04, US-06 bei Änderung | Fachfunktion vorhanden; UX-03 ergänzend offen | statisch geprüft; offen |
| [US-08 – Ein nicht mehr benötigtes Rezept bewusst löschen](https://gitlab.rlp.net/mab-ws2026/recipoke/-/work_items/8) | P1 | Core | core, story, priority:P1, area:recipes, verification:pending | US-05, US-06 Versionskonzept | im Code vorhanden | statisch geprüft; offen |
| [EPIC-04 – Konten per Einladung bereitstellen und pflegen](https://gitlab.rlp.net/mab-ws2026/recipoke/-/work_items/9) | P2 | Erweiterung | epic, extension, priority:P2, area:auth, verification:pending | Administrator-Setup; US-01 für Pflege | im Code vorhanden; weitere Kontofunktionen zurückgestellt | statisch geprüft; offen |
| [EPIC-01 – Gefundene Rezepte als prüfbaren Entwurf übernehmen](https://gitlab.rlp.net/mab-ws2026/recipoke/-/work_items/10) | P2 | Erweiterung | epic, extension, priority:P2, area:imports, verification:pending | US-04, US-06; optional US-07 | im Code vorhanden | statisch geprüft; Live-Provider offen |
| [EPIC-02 – Kochbücher organisieren und gezielt teilen](https://gitlab.rlp.net/mab-ws2026/recipoke/-/work_items/11) | P2 | Erweiterung | epic, extension, priority:P2, area:cookbooks, verification:pending | US-01, US-02, EPIC-04 Konten | im Code vorhanden; Eigentum-Transfer zurückgestellt | statisch geprüft; offen |
| [EPIC-03 – Gemeinsam eine Einkaufsliste führen](https://gitlab.rlp.net/mab-ws2026/recipoke/-/work_items/12) | P2 | Erweiterung | epic, extension, priority:P2, area:shopping, verification:pending | US-01, EPIC-04 Konten | Gemeinsame Textlisten auf Main vorhanden; [US-09 bis US-14](user-stories/SHARED-SHOPPING.md); Rezeptübernahme/Offline nicht implementiert | [automatisiert geprüft](../verification/shared-shopping-main.md); Review/Geräteabnahme offen |
| [EPIC-05 – Die mobile Webanwendung installieren und sicher aktualisieren](https://gitlab.rlp.net/mab-ws2026/recipoke/-/work_items/13) | P3 | Erweiterung | epic, extension, priority:P3, area:pwa, verification:pending | Bestehende Shell und Core-Flows | Öffentliche Hülle vorhanden; private Offline-Synchronisation nicht implementiert | statisch geprüft; Geräteabnahme offen |
| [EPIC-06 – Die Darstellung persönlich anpassen](https://gitlab.rlp.net/mab-ws2026/recipoke/-/work_items/14) | P3 | Erweiterung | epic, extension, priority:P3, area:appearance, verification:pending | Frontend-Shell, US-01 | im lokalen Code vorhanden, uncommittiert | statisch geprüft; offen |

„Abhängigkeit“ umfasst fachliche Vorbedingungen und den Einstieg im Nutzerablauf, nicht automatisch eine technische Build-Reihenfolge. US-03 kann mit synthetischen Bestandsrezepten geprüft werden, ohne US-04 erneut zu implementieren. Einladungsannahme schafft bereits ein persönliches Kochbuch; die Core-Abnahme braucht deshalb keinen vollständigen neuen Verwaltungsablauf.

Die sechs Erweiterungen sind als **normale Issues mit dem Label `epic`** angelegt. Implementierungsbelege stehen in den Quellen. Schließen erst nach belegter Erfüllung der jeweils vereinbarten Kriterien und einem Review; für die groben Epics zunächst den Umfang konkretisieren.

## Einkaufslisten-Stories in GitLab

| Story | Issue |
|---|---|
| US-09 | [#15](https://gitlab.rlp.net/mab-ws2026/recipoke/-/work_items/15) |
| US-10 | [#16](https://gitlab.rlp.net/mab-ws2026/recipoke/-/work_items/16) |
| US-11 | [#17](https://gitlab.rlp.net/mab-ws2026/recipoke/-/work_items/17) |
| US-12 | [#18](https://gitlab.rlp.net/mab-ws2026/recipoke/-/work_items/18) |
| US-13 | [#19](https://gitlab.rlp.net/mab-ws2026/recipoke/-/work_items/19) |
| US-14 | [#20](https://gitlab.rlp.net/mab-ws2026/recipoke/-/work_items/20) |
