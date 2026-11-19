# GitLab-Übernahme

Stand: 19.11.2026. Ziel: [inf4155/Recipoke](https://gitlab.ai.it.hs-worms.de/inf4155/Recipoke), Projekt 3630.

## Zugriff und Bestand

Verwendet wurde glab 1.131.0 mit bestehender Windows-Keyring-Anmeldung. In der Sandbox meldete glab einen fehlenden Token; außerhalb der Sandbox waren authentifizierte API-Aufrufe erfolgreich. glab war nicht auf PATH und wurde über seinen Installationspfad gestartet. Keine Anmeldedaten wurden ausgegeben oder geändert.

Alle offenen und geschlossenen Issues wurden vorab abgefragt: keine vorhanden. Wiki und offene Merge Requests waren ebenfalls leer. Vorhandene Labels hatten keine gleichbedeutenden Blueprint-Labels. 16 Labels und 14 normale offene Issues wurden angelegt. Kein Issue wurde geschlossen; Milestones sind im Blueprint nicht vorgesehen.

## Veröffentlichung

Die Dokumentation liegt in [Merge Request !9](https://gitlab.ai.it.hs-worms.de/inf4155/Recipoke/-/merge_requests/9) ausschließlich unter `docs/gitlab-blueprint/` zur Übernahme nach `main`. Der vollständige MR-Diff wurde geprüft: ausschließlich neue Blueprint-Dateien. Die Übertragung erfolgt mit glab über die Commit-API; lokaler Branch, Index und Anwendungsdateien bleiben unverändert. Die CSV ist eine Exportdatei und darf nicht erneut importiert werden.

Wiki-Seiten: [Startseite](https://gitlab.ai.it.hs-worms.de/inf4155/Recipoke/-/wikis/home), [Vision](https://gitlab.ai.it.hs-worms.de/inf4155/Recipoke/-/wikis/Vision), [Utility Tree](https://gitlab.ai.it.hs-worms.de/inf4155/Recipoke/-/wikis/Utility-Tree), [Wireframes](https://gitlab.ai.it.hs-worms.de/inf4155/Recipoke/-/wikis/Wireframes), [API-Entwurf](https://gitlab.ai.it.hs-worms.de/inf4155/Recipoke/-/wikis/API-Entwurf).

Quellen aus dem lokalen Frontend und unversionierte Hochschulvorlagen sind als lokale Quellen ohne Remote-Link gekennzeichnet. Der historische Hash-Nachweis enthält Arbeitsplatzpfade. Die fünf Handzeichnungen bleiben offen; alte SVGs/PNGs werden nicht veröffentlicht. Funktionsabnahme und visuelle GitLab-Rendering-Prüfung sind nicht Bestandteil der automatischen Strukturprüfung.

## Lokale ID → GitLab-Issue

| Lokale ID | GitLab-Issue | Übernahme / Prüfstatus |
|---|---|---|
| US-01 | [#9](https://gitlab.ai.it.hs-worms.de/inf4155/Recipoke/-/work_items/9) | neu angelegt; offen; verification:pending |
| US-02 | [#10](https://gitlab.ai.it.hs-worms.de/inf4155/Recipoke/-/work_items/10) | neu angelegt; offen; verification:pending |
| US-03 | [#11](https://gitlab.ai.it.hs-worms.de/inf4155/Recipoke/-/work_items/11) | neu angelegt; offen; verification:pending |
| US-04 | [#12](https://gitlab.ai.it.hs-worms.de/inf4155/Recipoke/-/work_items/12) | neu angelegt; offen; verification:pending |
| US-05 | [#13](https://gitlab.ai.it.hs-worms.de/inf4155/Recipoke/-/work_items/13) | neu angelegt; offen; verification:pending |
| US-06 | [#14](https://gitlab.ai.it.hs-worms.de/inf4155/Recipoke/-/work_items/14) | neu angelegt; offen; verification:pending |
| US-07 | [#15](https://gitlab.ai.it.hs-worms.de/inf4155/Recipoke/-/work_items/15) | neu angelegt; offen; verification:pending |
| US-08 | [#16](https://gitlab.ai.it.hs-worms.de/inf4155/Recipoke/-/work_items/16) | neu angelegt; offen; verification:pending |
| EPIC-04 | [#17](https://gitlab.ai.it.hs-worms.de/inf4155/Recipoke/-/work_items/17) | neu angelegt; offen; verification:pending |
| EPIC-01 | [#18](https://gitlab.ai.it.hs-worms.de/inf4155/Recipoke/-/work_items/18) | neu angelegt; offen; verification:pending |
| EPIC-02 | [#19](https://gitlab.ai.it.hs-worms.de/inf4155/Recipoke/-/work_items/19) | neu angelegt; offen; verification:pending |
| EPIC-03 | [#20](https://gitlab.ai.it.hs-worms.de/inf4155/Recipoke/-/work_items/20) | neu angelegt; offen; verification:pending |
| EPIC-05 | [#21](https://gitlab.ai.it.hs-worms.de/inf4155/Recipoke/-/work_items/21) | neu angelegt; offen; verification:pending |
| EPIC-06 | [#22](https://gitlab.ai.it.hs-worms.de/inf4155/Recipoke/-/work_items/22) | neu angelegt; offen; verification:pending |

## Technische Abschlussprüfung

Alle fünf Wiki-Seiten wurden angelegt und ihr Markdown-Inhalt per API identisch zurückgelesen. Die 14 Issue-Beschreibungen enthalten die tatsächlichen Issue-Links. Alle Issues bleiben offen und tragen `verification:pending`. Export, Strukturprüfung und die 437 historischen Datei-Hashes bestehen. Der endgültige Merge-Status ist im verlinkten Merge Request einsehbar.
