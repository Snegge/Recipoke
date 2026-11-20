# GitLab-Migration nach RLP

Quelle: gitlab.ai.it.hs-worms.de, Projekt 3630, inf4155/Recipoke.
Ziel: [mab-ws2026/recipoke](https://gitlab.rlp.net/mab-ws2026/recipoke), Projekt 62335.

Die Migration erfolgte am 20.11.2026 mit Projekt-Maintainer-Rechten über Git und REST API. Die Quelle und GitHub wurden nicht verändert. Es gab keine Force-Pushes und keine neu erzeugten Ersatz-Merges.

## Übertragen und geprüft

- Alle 4 ursprünglichen Branches mit identischen Commit-Hashes; keine Tags oder LFS-Dateien vorhanden.
- 3 Merge Requests chronologisch rekonstruiert und durch Push der ursprünglichen Merge-Commits als gemergt erkannt. Die beiden früher gelöschten Quellbranches bleiben zur Nachvollziehbarkeit zusätzlich bestehen.
- 14 Issues: 8 Core-User-Stories und 6 als Issues modellierte Erweiterungs-Epics. Titel, vollständige Beschreibungen, Akzeptanzkriterien, Status, Labels und Checklistenstand verglichen.
- 26 Labels mit Farben und Beschreibungen; Board Development ohne konfigurierte Listen.
- 42 ursprüngliche Systemeinträge als gekennzeichnete Kommentare mit Originalautor und Originalzeit übernommen. Es gab keine separaten menschlichen Kommentare.
- 5 Wiki-Seiten mit vollständiger Git-Historie und 7 PNG-Anhängen. Original-Wiki-Hash vor Linkkorrektur: 3e5111bdd84fc3acd26cc8fadc6c3737c3dacfa1.
- Keine Milestones, expliziten Issue-Links, Projekt-Uploads, Releases, Snippets, Pakete, Container-Repositories, Pipelines, Umgebungen, Deployments, Webhooks, Pipeline-Zeitpläne oder Integrationen im Quellinventar. Inhaltliche Abhängigkeiten in den Beschreibungen bleiben erhalten.
- Relevante Projektfeatures und Merge-Einstellungen abgeglichen. Repository und Wiki erhalten jeweils einen zusätzlichen Dokumentationscommit für neue interne Links; alle alten Commits bleiben unverändert erreichbar.

## Zuordnung

| Quelle | Ziel |
| --- | --- |
| Issue #9 | [#1](https://gitlab.rlp.net/mab-ws2026/recipoke/-/issues/1) |
| Issue #10 | [#2](https://gitlab.rlp.net/mab-ws2026/recipoke/-/issues/2) |
| Issue #11 | [#3](https://gitlab.rlp.net/mab-ws2026/recipoke/-/issues/3) |
| Issue #12 | [#4](https://gitlab.rlp.net/mab-ws2026/recipoke/-/issues/4) |
| Issue #13 | [#5](https://gitlab.rlp.net/mab-ws2026/recipoke/-/issues/5) |
| Issue #14 | [#6](https://gitlab.rlp.net/mab-ws2026/recipoke/-/issues/6) |
| Issue #15 | [#7](https://gitlab.rlp.net/mab-ws2026/recipoke/-/issues/7) |
| Issue #16 | [#8](https://gitlab.rlp.net/mab-ws2026/recipoke/-/issues/8) |
| Issue #17 | [#9](https://gitlab.rlp.net/mab-ws2026/recipoke/-/issues/9) |
| Issue #18 | [#10](https://gitlab.rlp.net/mab-ws2026/recipoke/-/issues/10) |
| Issue #19 | [#11](https://gitlab.rlp.net/mab-ws2026/recipoke/-/issues/11) |
| Issue #20 | [#12](https://gitlab.rlp.net/mab-ws2026/recipoke/-/issues/12) |
| Issue #21 | [#13](https://gitlab.rlp.net/mab-ws2026/recipoke/-/issues/13) |
| Issue #22 | [#14](https://gitlab.rlp.net/mab-ws2026/recipoke/-/issues/14) |
| MR !9 | [!1](https://gitlab.rlp.net/mab-ws2026/recipoke/-/merge_requests/1) |
| MR !10 | [!2](https://gitlab.rlp.net/mab-ws2026/recipoke/-/merge_requests/2) |
| MR !11 | [!3](https://gitlab.rlp.net/mab-ws2026/recipoke/-/merge_requests/3) |

Vollständige numerische Zuordnung: [mapping.json](mapping.json).

## Grenzen und Originalnachweise

Die normalen Erstell-APIs erlauben mit diesen Rechten keine unveränderte Übernahme aller Zeitstempel, IIDs und Systemereignisse. Neue Ressourcen haben neue IDs und Migrationszeitpunkte; Originalautor/-zeiten stehen in Herkunftskommentaren und [source-metadata.json](source-metadata.json). Der Autor inf4155 wurde dem eigenen RLP-Konto inf4155 zugeordnet. Historische MR-Diff-Versionen und frühere Systemereignisse sind archiviert, nicht als alte native API-Ereignisse nachgebildet. Rohdiff-Endpunkte liefern zeitweise Bot-Prüfseiten. Die abschließende Prüfung vergleicht deshalb für alle MRs die identischen unveränderlichen Basis-/Head-Hashes und originalen Merge-Hashes mit einer unabhängig geklonten Zielrepository-Kopie. Die Zugriffssperre wird nicht umgangen.

Der [ursprüngliche native Export](source-export.tar.gz) enthält zusätzlich historische Repository-Refs und die originalen exportierbaren Projektmetadaten. SHA-256: `0be2d4eea22186143ef9a29e3cfe01ccd0949123dcd7b351b131b818c442156a`. Originalarchiv und Metadaten behalten bewusst die Quell-URLs als Herkunftsnachweis.

Das Ziel bleibt privat; die Quelle war intern sichtbar. Pages behält deshalb den mit privater Sichtbarkeit kompatiblen Zugriff. Vorhandene Gruppen-/Standardbranch-Schutzregeln bleiben bestehen. Drei Quell-Instanzrunner sind an die alte Instanz gebunden; RLP stellt drei eigene Instanzrunner bereit. Runner-Zugangsdaten werden nicht kopiert. Ein Iterations-Endpunkt lieferte auf der Quelle 404 und wird nicht als bestätigter Leerbestand gewertet. Die GraphQL-Abfrage ausschließlich der CI-Variablenschlüssel ergab einen leeren Bestand. CI-Variablen-/Secret-Werte wurden nicht gelesen oder übertragen; keine CI-Ausführung wurde ausgelöst. Mitgliedschaften der Zielgruppe bleiben erhalten.

## Weiterarbeit

Aktive Projektlinks zeigen auf RLP; Quelllinks in Archiv-/Herkunftsdaten bleiben absichtlich bestehen. Bestehende GitHub-Remotes und Branch-Tracking werden bei der lokalen Umstellung bewahrt. Zum Pushen ausschließlich nach RLP den Remote gitlab verwenden; origin behält den bestehenden Dual-Push nach RLP und GitHub.
