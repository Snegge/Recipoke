# API-Entwurf – Gemeinsame Einkaufsliste

Zugeordnet zu [WF-08 bis WF-10](wireframes/SHARED-SHOPPING.md) und [US-09 bis US-14](user-stories/SHARED-SHOPPING.md). Die API-IDs setzen API-01 bis API-15 des vorhandenen Core-Entwurfs fort. Quelle sind [Endpunkte](../../backend/RecipeAtlas.Api/Features/Shopping/Api/ShoppingEndpoints.cs), [DTOs](../../backend/RecipeAtlas.Api/Features/Shopping/Application/ShoppingContracts.cs) und [OpenAPI](../../contracts/recipoke.openapi.json). **Vorhanden** bezeichnet implementierte Routen; die ausgeführten lokalen Prüfungen und ihre Grenzen stehen im [Prüfbericht](../verification/shared-shopping-main.md).

GUIDs, vorhandene Sitzung und `X-RecipeAtlas: 1` für Schreibaufrufe. `expectedVersion` bzw. starkes `If-Match` bezieht sich auf den geprüften Stand. Wiederholungen behalten Operations-ID und Nutzlast; [gemeinsame Regeln](wiki/API-Entwurf.md#gemeinsame-listen-versionen-und-wiederholungen). Dieser Auszug bleibt inhaltlich mit API-16 bis API-35 des Wiki-Entwurfs identisch.

| API-ID | Ressource mit Pfad | HTTP-Methode | Zweck | Wichtigste Anfragefelder / Parameter | Wichtigste Antwortfelder | Bildschirm-ID | User-Story-ID | Status |
|---|---|---|---|---|---|---|---|---|
| API-16 | `/api/shopping-lists` | GET | Zugängliche Listen anzeigen | Keine Parameter | Array mit id, name, role, version, preview, activeCount, purchasedCount | WF-08 | US-09 | vorhanden |
| API-17 | `/api/shopping-lists` | POST | Liste anlegen | `listId`, `name`, `operationId` | listId, version | WF-08 | US-09 | vorhanden |
| API-18 | `/api/shopping-list-invitations` | GET | Eigene Einladungen anzeigen | Keine Parameter | Array mit id, listId, listName, ownerDisplayName, listVersion | WF-08 | US-10 | vorhanden |
| API-19 | `/api/shopping-lists/{listId}/invitations` | POST | Bestehendes Konto einladen | `username`, `expectedVersion`, `operationId` | listId, version | WF-10 | US-10 | vorhanden |
| API-20 | `/api/shopping-lists/{listId}/invitations/{id}/respond` | POST | Einladung beantworten | `accept`, `expectedVersion`, `operationId` | listId, version | WF-08 | US-10 | vorhanden |
| API-21 | `/api/shopping-lists/{listId}/invitations/{id}` | DELETE | Offene Einladung widerrufen | `If-Match`, `X-Operation-Id` | listId, version | WF-10 | US-10 | vorhanden |
| API-22 | `/api/shopping-lists/{listId}` | GET | Gemeinsamen Stand laden | Pfad `listId` | id, name, role, version, items[], members[], invitations[] (nur Owner) | WF-09 | US-11 | vorhanden |
| API-23 | `/api/shopping-lists/{listId}/items` | POST | Textartikel ergänzen | `id`, `text`, `operationId` | listId, version, item | WF-09 | US-11 | vorhanden |
| API-24 | `/api/shopping-lists/{listId}/items/{id}/reservation` | POST | Bearbeitung reservieren | `token`, `expectedVersion` | token, expiresAtUtc | WF-09 | US-12 | vorhanden |
| API-25 | `/api/shopping-lists/{listId}/items/{id}` | PUT | Textänderung speichern | `text`, `expectedVersion`, `token`, `operationId` | listId, version, item | WF-09 | US-12 | vorhanden |
| API-26 | `/api/shopping-lists/{listId}/items/{id}/reservation` | DELETE | Reservierung freigeben | JSON-Body mit `token` | Kein Antwortinhalt (204) | WF-09 | US-12 | vorhanden |
| API-27 | `/api/shopping-lists/{listId}/items/{id}/purchased` | PUT | Gekauft-Zustand ändern | `purchased`, `expectedVersion`, `operationId` | listId, version, item | WF-09 | US-11 | vorhanden |
| API-28 | `/api/shopping-lists/{listId}/items/{id}` | DELETE | Artikel entfernen | `If-Match`, `X-Operation-Id` | listId, version, undoUntilUtc | WF-09 | US-13 | vorhanden |
| API-29 | `/api/shopping-lists/{listId}/items/{id}/restore` | POST | Artikel wiederherstellen | `deletionOperationId`, neue `operationId` | listId, version, item | WF-09 | US-13 | vorhanden |
| API-30 | `/api/shopping-lists/{listId}` | PUT | Liste umbenennen | `name`, `expectedVersion`, `operationId` | listId, version | WF-10 | US-14 | vorhanden |
| API-31 | `/api/shopping-lists/{listId}/members/{userId}` | DELETE | Mitglied entfernen | `If-Match`, `X-Operation-Id` | listId, version | WF-10 | US-14 | vorhanden |
| API-32 | `/api/shopping-lists/{listId}/leave` | POST | Selbst austreten | `expectedVersion`, `operationId` | listId, version | WF-10 | US-14 | vorhanden |
| API-33 | `/api/shopping-lists/{listId}/transfer` | POST | Eigentum übertragen | `newOwnerUserId`, `expectedVersion`, `operationId` | listId, version | WF-10 | US-14 | vorhanden |
| API-34 | `/api/shopping-lists/{listId}` | DELETE | Gesamte Liste löschen | `If-Match`, `X-Operation-Id` | Kein Antwortinhalt (204) | WF-10 | US-14 | vorhanden |
| API-35 | `/api/shopping-events` | SignalR / LongPolling (GET/POST) | Autorisierte Invalidierungen empfangen | Sitzung; Watch(listId); Transport-Aushandlung durch SignalR | Changed(listId), AccessLost(listId); keine Inhaltsdaten oder Schreibbefehle | WF-08 bis WF-10 | US-09 bis US-14 | vorhanden |

## Backend-Zugriffe der geplanten Ansichten

| Bildschirm | Lesen / Anzeigen | Schreiben / Aktion | Ausschließlich lokal |
|---|---|---|---|
| WF-08 | API-16, API-18; beim Öffnen API-22 | API-17, API-20 | Auswahl/Navigation, Namenseingabe |
| WF-09 | API-22, API-35 mit erneutem GET | API-23 bis API-29 | Tabwechsel, Entwurf, Fokus, Anzeige der verbleibenden Rücknahme-Zeit |
| WF-10 | API-22, API-35 mit erneutem GET | API-19, API-21, API-30 bis API-34 | Tabwechsel, Bestätigung öffnen/abbrechen |

`ShoppingMutationResponse` enthält immer `listId`, `version`, `item`, `undoUntilUtc`; die letzten drei Felder sind nullable. Die Tabelle nennt die für den Vorgang relevanten Felder. Bei Austritt, Selbstentfernung oder Ablehnung werden keine geschützten Inhalte zurückgegeben. `version` bezeichnet die Listenverwaltung, `item.version` den Eintrag. Ausführliche Typen: [OpenAPI](../../contracts/recipoke.openapi.json).

## Regeln und begründete Abweichungen

Keine API-Änderung: Diese Zuordnung dokumentiert den vorhandenen Vertrag. Owner-/Member-Rechte werden serverseitig geprüft, offene Einladungen geben keinen Inhaltszugriff. Die Versionsprüfung, kurze Reservierungen und wiederholbare Operations-IDs erfüllen verschiedene Aufgaben und ersetzen einander nicht. Rezeptübernahme, Mengenaggregation und Offline-Schreiben erhalten keine erfundenen Endpunkte.
