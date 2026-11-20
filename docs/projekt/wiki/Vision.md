# Vision

Recipoke bündelt private Rezepte aus Notizen und Webseiten in geschützten Kochbüchern. Menschen, die regelmäßig zu Hause kochen, finden Gerichte über Titel oder Zutaten und bewahren Mengen, Zubereitungsschritte und Bilder zusammen auf. Verlässliche Zugriffs- und Änderungsregeln ermöglichen das Teilen ohne unbeabsichtigte Freigabe oder stilles Überschreiben. Unabhängige Einkaufslisten unterstützen die gemeinsame Einkaufsplanung.

## Einordnung und aktueller Stand

Der vorgeschlagene Hochschulkern umfasst den persönlichen Rezeptkreislauf mit bestehendem Konto und Kochbuch. Implementierter Funktionsumfang und verpflichtender Abgabeumfang sind getrennt ([Annahmen](../VALIDIERUNG.md)). Die Kernabläufe wurden statisch geprüft; für Einkaufslisten liegen [automatisierte Main-Nachweise](../../verification/shared-shopping-main.md) vor. Fachliche Abnahme bleibt offen.

## Kern-Use-Cases

| ID | Nutzerziel und Ablauf | Core-Stories |
|---|---|---|
| UC-01 | Mit bestehendem Konto eine geschützte Sitzung öffnen und beenden. | [US-01](../user-stories/CORE.md#us-01--persönlichen-zugang-öffnen-und-beenden) |
| UC-02 | Zugängliche Kochbücher abrufen und darin Rezepte über Titel oder Zutat finden. | [US-02, US-03](../user-stories/CORE.md) |
| UC-03 | Rezepte mit geordneten Zutaten/Schritten und optionalem Bild validiert speichern, versionsgeschützt ändern und löschen. | [US-04, US-06 bis US-08](../user-stories/CORE.md) |
| UC-04 | Vollständige Rezeptdaten zum Kochen lesen; Portionsanzeige und Abhaken verändern das gespeicherte Original nicht. | [US-05](../user-stories/CORE.md) |

## Erweiterungen außerhalb des verpflichtenden Cores

Import, zusätzliche Kochbücher/Freigaben, Einkaufslisten, Kontoverwaltung, installierbare Hülle und Darstellung sind im [Backlog](../BACKLOG.md) eingeordnet. Die Abgrenzung entfernt keine vorhandene Funktion. Rezeptübernahme in Einkaufslisten, persistierte Kochsitzungen und private Offline-Synchronisation sind zurückgestellt, ohne zugesagten Termin.

## Ergänzender Use-Case

| ID | Nutzerziel und Ablauf | Erweiterungs-Stories |
|---|---|---|
| UC-05 | Eine unabhängige Einkaufsliste anlegen, bestehende Konten mit deren Zustimmung beteiligen und Textartikel gemeinsam pflegen. Reservierungen, Versionen und wiederholbare Aufträge schützen Änderungen. | [US-09 bis US-14](../user-stories/SHARED-SHOPPING.md), [EPIC-03](../user-stories/EPIC-03.md) |

Mengenaggregation und Offline-Schreiben gehören nicht zum umgesetzten Textlisten-Umfang. Quellen und Formvorlagen: [Q-01](../nachweise/QUELLEN.md#q-01--produkt-vorlagen-und-architektur).
