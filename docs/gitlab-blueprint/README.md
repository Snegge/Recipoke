# Recipoke – lokaler GitLab-Blueprint

Stand: 19.11.2026. Lokaler Entwurf der Hochschulunterlagen für das bestehende Projekt, für die GitLab-Übernahme vorbereitet. **Wireframe-Zeichnungen entfernt; eigene Zeichnungen folgen. GitLab-Übernahme: siehe Übernahmeprotokoll und Issue-Mapping.** Produktname: Recipoke; RecipeAtlas bleibt in den vorhandenen Repository-/Kompatibilitätsnamen erhalten.

## Einstieg und Aufgabenabdeckung

| Hochschulaufgabe / Ergebnis | Datei |
|---|---|
| Bestand, Grenzen, Prüfung bisheriger Inhalte, Core-Abgrenzung, Annahmen | [VALIDIERUNG.md](VALIDIERUNG.md) |
| Produktvision mit vier Sätzen, Kern-Use-Cases UC-01 bis UC-04 | [wiki/Vision.md](wiki/Vision.md) |
| Acht konkrete Core-Stories und sechs grobe Erweiterungs-Issues | [BACKLOG.md](BACKLOG.md), Einzeldateien unten |
| Fünf Qualitätsszenarien, zwei davon Modifiability, Mermaid-Baum | [wiki/Utility-Tree.md](wiki/Utility-Tree.md) |
| Fünf geplante Core-Screens mit Daten-/Aktionszuordnung; Zeichnungen offen | [wiki/Wireframes.md](wiki/Wireframes.md) |
| 15 bestehende API-Operationen für diese Screens | [wiki/API-Entwurf.md](wiki/API-Entwurf.md) |
| Nachträgliche Stack-Entscheidung mit belegten Versionen/Alternativen | [decisions/ADR-001-Technologie-Stack.md](decisions/ADR-001-Technologie-Stack.md) |
| Konkrete GitLab-Übertragung, Importdatei und Duplikatabgleich | [GITLAB-UEBERNAHME.md](GITLAB-UEBERNAHME.md) |
| Durchgeführte und offene Prüfungen | [PRUEFPROTOKOLL.md](PRUEFPROTOKOLL.md) |
| Konkrete Quell-/Vorlagenverweise und lokale PDF-Textauszüge | [nachweise/QUELLEN.md](nachweise/QUELLEN.md) |
| Vollständiger Git-/Hash-Ausgangszustand und rein lesender Dokumentationscheck | [ausgangszustand.json](nachweise/ausgangszustand.json), [pruefen.py](nachweise/pruefen.py) |

Core-Issues: [US-01 Zugang](https://gitlab.ai.it.hs-worms.de/inf4155/Recipoke/-/work_items/9), [US-02 Kochbuchwahl](https://gitlab.ai.it.hs-worms.de/inf4155/Recipoke/-/work_items/10), [US-03 Finden](https://gitlab.ai.it.hs-worms.de/inf4155/Recipoke/-/work_items/11), [US-04 Erfassen](https://gitlab.ai.it.hs-worms.de/inf4155/Recipoke/-/work_items/12), [US-05 Kochen](https://gitlab.ai.it.hs-worms.de/inf4155/Recipoke/-/work_items/13), [US-06 Korrigieren](https://gitlab.ai.it.hs-worms.de/inf4155/Recipoke/-/work_items/14), [US-07 Foto](https://gitlab.ai.it.hs-worms.de/inf4155/Recipoke/-/work_items/15), [US-08 Löschen](https://gitlab.ai.it.hs-worms.de/inf4155/Recipoke/-/work_items/16).

Erweiterungen: [EPIC-01 Import](https://gitlab.ai.it.hs-worms.de/inf4155/Recipoke/-/work_items/18), [EPIC-02 Kochbücher teilen](https://gitlab.ai.it.hs-worms.de/inf4155/Recipoke/-/work_items/19), [EPIC-03 Einkaufslisten](https://gitlab.ai.it.hs-worms.de/inf4155/Recipoke/-/work_items/20), [EPIC-04 Konten](https://gitlab.ai.it.hs-worms.de/inf4155/Recipoke/-/work_items/17), [EPIC-05 PWA](https://gitlab.ai.it.hs-worms.de/inf4155/Recipoke/-/work_items/21), [EPIC-06 Darstellung](https://gitlab.ai.it.hs-worms.de/inf4155/Recipoke/-/work_items/22). Das sind normale Issue-Entwürfe mit Label `epic`.

Die bisherigen SVG-/PNG-Wireframes sind entfernt. Eigene Zeichnungen können unter den bestehenden WF-01 bis WF-05 in [Wireframes](wiki/Wireframes.md) ergänzt werden. Die Importdatei und die Schritte für GitLab stehen in [GITLAB-UEBERNAHME.md](GITLAB-UEBERNAHME.md).

## Use-Case → Story → geplanter Screen → API

| Use-Case | Story | Geplanter Screen | API-ID und wesentlicher Endpunkt |
|---|---|---|---|
| UC-01 Persönlicher Zugang | US-01 | WF-01, WF-02 | API-01 POST `/api/auth/login`; API-02 GET `/api/auth/me`; API-03 POST `/api/auth/logout` |
| UC-02 Sammlung wählen und finden | US-02 | WF-02, WF-03 | API-04 GET `/api/cookbooks`; API-05 GET `/api/cookbooks/{id}`; API-13 GET `/api/cookbooks/{id}/image` |
| UC-02 Sammlung wählen und finden | US-03 | WF-03 | API-06 GET `/api/cookbooks/{cookbookId}/recipes`; API-09 GET `…/recipes/{id}/image` |
| UC-03 Rezept bewahren und pflegen | US-04 | WF-04 | API-07 GET `/api/units`; API-10 POST `/api/cookbooks/{cookbookId}/recipes` |
| UC-04 Nach Rezept kochen | US-05 | WF-05 | API-08 GET `/api/cookbooks/{cookbookId}/recipes/{id}`; API-09 GET `…/image`; Portionen/Häkchen lokal |
| UC-03 Rezept bewahren und pflegen | US-06 | WF-04, Einstieg WF-05 | API-07/API-08 Lesen; API-11 PUT `/api/cookbooks/{cookbookId}/recipes/{id}` |
| UC-03 Rezept bewahren und pflegen | US-07 | WF-04; Bildanzeige WF-03/WF-05 | API-12 PUT und API-14 DELETE `/api/cookbooks/{cookbookId}/recipes/{id}/image`; API-09 GET; vorgelagerter Textsave API-10/API-11 |
| UC-03 Rezept bewahren und pflegen | US-08 | WF-05, Rückkehr WF-03 | API-15 DELETE `/api/cookbooks/{cookbookId}/recipes/{id}`; bei Konflikt API-08, danach Liste API-06 |

Die Tabelle zeigt fachliche Hauptbeziehungen; API-02 und API-05 sind zusätzlich gemeinsame Sitzungs-/Kontextprüfungen der geschützten Screens. Die vollständige Request-/Response-Zuordnung einschließlich Bildbytes und Versionsvorbedingungen steht im [API-Entwurf](wiki/API-Entwurf.md).

## Bewusst nicht abgedeckte Beziehungen

Erweiterungen bekommen keine künstlichen Core-Use-Cases, Detailstories oder zusätzlichen Screens; ihre vorhandenen Routen sind im Quellenverzeichnis belegt. Der gewählte Core verwendet bereits bereitgestellte Konten und persönliche Kochbücher. Deren Bereitstellung ist eine Vorbedingung und erweitert in EPIC-04 erfasst. Einladungsbox, Avatar, App-Einstellungen, Importdialog und Shopping-Navigation liegen außerhalb der geplanten Core-Ansichten. Das ändert die Anwendung nicht.

Lokale Portionen, Häkchen, Formularentwürfe und Konfliktauswahl haben absichtlich keinen Schreibendpunkt. QS-01/QS-02 beschreiben Änderungssituationen, keine zugesagten neuen Funktionen. Offline-Sync, Rezeptübernahme in Shopping Lists und Cooking Sessions bleiben dokumentierte Planungen. Die vorgeschlagenen UX-01 bis UX-03 benötigen keine neue API.

Alle Entwicklungsstände beruhen auf statischer Prüfung. Vorhandene historische Testberichte werden referenziert, aber kein Issue wird allein deshalb als geschlossen vorgeschlagen. Der [Prüfbericht](PRUEFPROTOKOLL.md) trennt Dokumentationsprüfung und ausstehende Funktionsabnahme.
