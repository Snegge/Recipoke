# Vision

Recipoke hilft Menschen, die regelmäßig zu Hause kochen, ihre über Notizen und Webseiten verstreuten Lieblingsrezepte an einem verlässlichen Ort zu sammeln. Sie finden passende Gerichte anhand des Namens oder einer vorhandenen Zutat wieder und können die Zutatenmengen beim Kochen auf die benötigten Portionen abstimmen. Auf dem Smartphone bleiben Zutaten, Zubereitung und eigene Bilder zusammen zugänglich, sodass weniger zwischen Quellen gewechselt werden muss. Persönliche Kochbücher geben der Sammlung einen übersichtlichen Rahmen und schützen sie vor unberechtigtem Zugriff.

## Einordnung und aktueller Stand

Recipoke ist der etablierte Produktname; RecipeAtlas bleibt in Repository-Namen, Verzeichnissen und Kompatibilitätsbezeichnern erhalten. Die Vision verdichtet die weiterhin passenden Aussagen der vorhandenen README und Architekturübersicht: private Rezeptverwaltung, persönliche Konten und Kochbücher. Eine eigene bisherige Recipoke-Vision mit drei bis fünf Sätzen wurde nicht gefunden. Das Hochschulbeispiel MyFlow.Money dient als Formvorbild, nicht als fachlicher Funktionskatalog.

Die folgenden Kernabläufe sind **im Code vorhanden**, ausschließlich statisch geprüft. Die präzisierten Abnahmekriterien und markierten UX-Vorschläge sind keine Behauptung einer vollständigen funktionalen Verifikation. Mobile Nutzung bedeutet hier eine online nutzbare Weboberfläche; private Rezeptdaten werden nicht als offline verfügbar zugesagt.

## Kern-Use-Cases

| ID | Nutzerziel und Ablauf | Core-Stories |
|---|---|---|
| UC-01 | Ein bereits eingeladener Nutzer meldet sich an, öffnet seinen privaten Bereich und beendet die Sitzung auf Wunsch. | [US-01](https://gitlab.ai.it.hs-worms.de/inf4155/Recipoke/-/work_items/9) |
| UC-02 | Ein Nutzer wählt ein zugängliches Kochbuch und findet darin ein Rezept über Titel oder Zutat. | [US-02](https://gitlab.ai.it.hs-worms.de/inf4155/Recipoke/-/work_items/10), [US-03](https://gitlab.ai.it.hs-worms.de/inf4155/Recipoke/-/work_items/11) |
| UC-03 | Ein schreibberechtigter Nutzer bewahrt ein Rezept mit Zutaten, Schritten und optionalem Foto auf, korrigiert es später oder entfernt es bewusst. | [US-04](https://gitlab.ai.it.hs-worms.de/inf4155/Recipoke/-/work_items/12), [US-06](https://gitlab.ai.it.hs-worms.de/inf4155/Recipoke/-/work_items/14), [US-07](https://gitlab.ai.it.hs-worms.de/inf4155/Recipoke/-/work_items/15), [US-08](https://gitlab.ai.it.hs-worms.de/inf4155/Recipoke/-/work_items/16) |
| UC-04 | Ein Nutzer kocht nach einem gespeicherten Rezept, passt die angezeigten Mengen an und hakt benötigte Zutaten lokal ab. | [US-05](https://gitlab.ai.it.hs-worms.de/inf4155/Recipoke/-/work_items/13) |

## Erweiterungen außerhalb des verpflichtenden Cores

Import aus Webseiten bzw. Text/Social-Beschreibungen, gemeinsame Kochbücher, unabhängige Einkaufslisten, Kontoverwaltung, installierbare Anwendungshülle und Darstellungseinstellungen sind gesondert im [Backlog](https://gitlab.ai.it.hs-worms.de/inf4155/Recipoke/-/blob/main/docs/gitlab-blueprint/BACKLOG.md) erfasst. Diese Abgrenzung beschreibt den vorgeschlagenen Hochschulumfang und keine Entfernung bereits entwickelter Funktionen. Die vorhandene Dokumentation bezeichnet Rezeptübernahme in Einkaufslisten, Cooking Sessions und Offline-Synchronisation als zurückgestellt; sie sind **geplant**, ohne zugesagten Termin oder Core-Abnahmekriterium.

Grundlagen: [Quellen und Vorlagen](https://gitlab.ai.it.hs-worms.de/inf4155/Recipoke/-/blob/main/docs/gitlab-blueprint/nachweise/QUELLEN.md), [Validierung und Annahmen](https://gitlab.ai.it.hs-worms.de/inf4155/Recipoke/-/blob/main/docs/gitlab-blueprint/VALIDIERUNG.md).
