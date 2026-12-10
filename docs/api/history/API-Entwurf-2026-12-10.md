# API-Entwurf

Zugeordnet zu den Kernansichten WF-01 bis WF-07 und den Shopping-Ansichten WF-08 bis WF-10. Die Tabelle beschreibt vorhandene Endpunkte und DTOs. Für Shopping liegen neue lokale [Testnachweise](https://gitlab.rlp.net/mab-ws2026/recipoke/-/blob/docs/shared-shopping-list-review/docs/verification/shared-shopping-main.md) vor; die übrigen Einträge bleiben die bisherige statische Bestandsaufnahme. Es ist keine Ersatz-API und keine vollständige OpenAPI-Spezifikation.

Alle Pfad-IDs sind GUIDs. JSON-Feldnamen folgen der bestehenden camelCase-Serialisierung. Geschützte Aufrufe nutzen die vorhandene Sitzung; alle schreibenden Anfragen tragen `X-RecipeAtlas: 1`. JSON-Schreibzugriffe verwenden `application/json`, Bild-PUTs einen rohen Binärbody mit passendem Content-Type, **kein Multipart**. `expectedVersion` im JSON bzw. `If-Match` als zitierte GUID bei Bild-/Löschoperationen beziehen sich auf den angezeigten Stand. Wiederholte Sitzungs-/Kontextprüfungen verwenden API-02/API-05.

| API-ID | Ressource mit Pfad | HTTP-Methode | Zweck | Wichtigste Anfragefelder / Parameter | Wichtigste Antwortfelder | Bildschirm-ID | User-Story-ID | Status |
|---|---|---|---|---|---|---|---|---|
| API-01 | `/api/auth/login` | POST | Sitzung öffnen | JSON `username`, `password` | Kein Antwortinhalt (204), Sitzungscookie | WF-01 | US-01 | vorhanden |
| API-02 | `/api/auth/me` | GET | Identität/Sitzung prüfen | Sitzungscookie; keine Query | `id`, `username`, `displayName`, `isAdministrator`, `email`, `avatarUrl` (letzte Felder im Core nicht dargestellt) | WF-01 bis WF-05 | US-01; Voraussetzung US-02 bis US-08 | vorhanden |
| API-03 | `/api/auth/logout` | POST | Sitzung beenden | Leeres JSON-Objekt im vorhandenen Client; Cookie | Kein Antwortinhalt (204) | WF-02 | US-01 | vorhanden |
| API-04 | `/api/cookbooks` | GET | Zugängliche Kochbücher anzeigen | Keine Pfad-/Queryparameter | Array mit `id`, `name`, `role`, `version`, `description`, `imageUrl`, `recipeCount` | WF-02 | US-02 | vorhanden |
| API-05 | `/api/cookbooks/{id}` | GET | Gewählten Kontext und Rechte aktuell laden | Pfad `id` = gewählte cookbookId | `id`, `name`, `role`, `version`, `description`, `imageUrl`, `recipeCount` | WF-02 → WF-03; Guards WF-03 bis WF-05 | US-02; Voraussetzung US-03 bis US-08 | vorhanden |
| API-06 | `/api/cookbooks/{cookbookId}/recipes` | GET | Suchen und blättern | Pfad `cookbookId`; Query `search` max. 200 Zeichen, `page` 1–100000, `pageSize` 1–100; UI sendet 12 | `items[]` mit `id`, `title`, `description`, `servings`, `updatedAtUtc`, `imageUrl`; `total`, `page`, `pageSize` | WF-03 | US-03 | vorhanden |
| API-07 | `/api/units` | GET | Erlaubte Zutateneinheiten laden | Keine Parameter; Sitzung | Array `code`, `label`, `milliliters` (nullable) | WF-04 | US-04, US-06 | vorhanden |
| API-08 | `/api/cookbooks/{cookbookId}/recipes/{id}` | GET | Detail, Editor-Ausgangsstand oder Konfliktrevision laden | Pfad `cookbookId`, `id` | `id`, `title`, `description`, `sourceUrl`, `servings`, `ingredients[] {name,quantity,unit,note}`, `steps[]`, `imageUrl`, `createdAtUtc`, `updatedAtUtc`, `version` | WF-04 beim Bearbeiten/Konflikt, WF-05 | US-05, US-06, US-07, US-08 | vorhanden |
| API-09 | `/api/cookbooks/{cookbookId}/recipes/{id}/image` | GET | Geschütztes Rezeptbild anzeigen | Pfad `cookbookId`, `id`; Editor ggf. Query `v` als Cache-Busting aus version, kein fachlicher API-Parameter | Bildbytes JPEG/PNG/WebP; kein JSON | WF-03, WF-04, WF-05 | US-03, US-05, US-07 | vorhanden |
| API-10 | `/api/cookbooks/{cookbookId}/recipes` | POST | Manuelles Rezept erstmals speichern | Pfad `cookbookId`; JSON `title`, `description`, `sourceUrl`, `servings`, `ingredients[] {name,quantity,unit,note}`, `steps[]`; keine benötigte Vorversion | Vollständige RecipeResponse wie API-08, neue `id` und `version` (201) | WF-04 | US-04; Basis für US-07 | vorhanden |
| API-11 | `/api/cookbooks/{cookbookId}/recipes/{id}` | PUT | Vorhandenes Rezept vollständig korrigieren | Pfad `cookbookId`, `id`; Felder wie API-10 plus `expectedVersion` | RecipeResponse wie API-08 mit neuer `version` | WF-04 | US-06; ggf. Textphase US-07 | vorhanden |
| API-12 | `/api/cookbooks/{cookbookId}/recipes/{id}/image` | PUT | Bild hinzufügen/ersetzen | Pfad `cookbookId`, `id`; rohe Bildbytes max. 5 MiB; `Content-Type`; Header `If-Match` | `imageUrl`, `version`, `updatedAtUtc` | WF-04 | US-07 | vorhanden |
| API-13 | `/api/cookbooks/{id}/image` | GET | Vorhandenes Cover in Auswahl laden | Pfad `id`; Aufruf nur bei imageUrl | Bildbytes JPEG/PNG/WebP | WF-02 | US-02 | vorhanden |
| API-14 | `/api/cookbooks/{cookbookId}/recipes/{id}/image` | DELETE | Gespeichertes Rezeptbild entfernen | Pfad `cookbookId`, `id`; Header `If-Match` | `imageUrl` = null, `version`, `updatedAtUtc` | WF-04 | US-07 | vorhanden |
| API-15 | `/api/cookbooks/{cookbookId}/recipes/{id}` | DELETE | Bestätigtes Rezept dauerhaft entfernen | Pfad `cookbookId`, `id`; Header `If-Match` | Kein Antwortinhalt (204) | WF-05 → WF-03 | US-08 | vorhanden |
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
| WF-01 | API-02 nach Login | API-01 | Feldvalidierung, Passwort sichtbar/verdeckt |
| WF-02 | API-02, API-04, optional API-13; beim Öffnen API-05 im Zielguard | API-03 | Auswahl/Navigation; keine Änderung des Kochbuchs |
| WF-03 | API-02/API-05, API-06, optional API-09 | Keine | Navigation, Debounce; Suche/Blättern lösen dann API-06 aus |
| WF-04 | API-02/API-05/API-07; bei bestehendem Rezept oder Konflikt API-08; vorhandenes Bild API-09 | API-10 oder API-11; anschließend bei Änderung API-12 oder API-14 | Formular, Reihenfolge durch Zeilenfolge, Vorschau/Resize, Bestätigung beim Verlassen, Konfliktauswahl ohne Speichern |
| WF-05 | API-02/API-05/API-08, optional API-09; Konflikt bei Löschung erneut API-08 | API-15 nach Bestätigung; danach Liste API-06 | Portionen, Zutatenhäkchen, Öffnen/Abbrechen des Löschdialogs |
| WF-08 | API-16, API-18; beim Öffnen API-22 | API-17, API-20 | Auswahl/Navigation, Namenseingabe |
| WF-09 | API-22, API-35 mit erneutem GET | API-23 bis API-29 | Tabwechsel, Entwurf, Fokus, Anzeige der verbleibenden Rücknahme-Zeit |
| WF-10 | API-22, API-35 mit erneutem GET | API-19, API-21, API-30 bis API-34 | Tabwechsel, Bestätigung öffnen/abbrechen |

`imageUrl` verweist auf geschützte Bildrouten. `sourceUrl` führt auf Nutzeraktion extern; lokale Anzeigeänderungen benötigen keinen Endpunkt.

`ShoppingMutationResponse` enthält immer `listId`, `version`, `item`, `undoUntilUtc`; die letzten drei Felder sind nullable. Die Tabelle nennt relevante Felder. Austritt, Selbstentfernung und Ablehnung liefern keine geschützten Inhalte. Listen- und Eintragsversion sind unabhängig. Vollständige Typen: [OpenAPI](https://gitlab.rlp.net/mab-ws2026/recipoke/-/blob/docs/shared-shopping-list-review/contracts/recipoke.openapi.json).

## Regeln und begründete Abweichungen

**Keine API-Änderung:** UX-01 bis UX-03 nutzen vorhandene Rollen-/Speicherdaten oder lokale Validierung. „Vorhanden“ beschreibt Implementierung, keine Abnahme.

Die früheren unscoped CRUD-Pfade `/api/recipes/{id}` sind laut Endpunktcode stillgelegt und werden nicht wiederverwendet. Der vorhandene Import-Endpunkt `/api/recipes/import` ist ein bewusster Sonderfall außerhalb der ausgewählten Kernansichten, kein Widerspruch. Ein Rezeptupdate kann das Kochbuch nicht wechseln.

Mengen bleiben Strings, Schritte geordnete Strings. Bilder werden getrennt gespeichert; bei Teilerfolg bleiben Rezept-ID und jüngste Version erhalten. Bei Konflikten wird der Serverstand gelesen und ausdrücklich überprüft, ohne automatischen Schreibzugriff. Es gibt keinen Endpunkt für Zielportionen, Zutatenhäkchen, Foto-Vorschau oder bloße Konfliktauswahl. Rezept-POSTs besitzen keine aus Shopping übertragene Exactly-once-Garantie.

Berechtigungen: aktive Sitzung für geschützte Aufrufe, Lesezugriff für Owner/Editor/Viewer, Schreibzugriff nur Owner/Editor; unbekannte/unzugängliche Ressourcen nicht offenlegen. Die Fehlerdarstellung nutzt vorhandene ProblemDetails bzw. Feldfehler. Nicht zugeordnete Verwaltungs-/Importendpunkte und vollständige Fehlerkataloge stehen in OpenAPI und den Betriebsanleitungen.

## Gemeinsame Listen: Versionen und Wiederholungen

`operationId` bzw. `X-Operation-Id` bleibt bei einer ungewissen Aktion mit identischer Nutzlast gleich; neue Aktionen erhalten neue IDs. Die aktuelle Berechtigung wird auch vor Wiederholung geprüft. Reservierungen gelten 15 Sekunden ohne Verlängerung; Wiederherstellung referenziert die Löschoperation und endet nach fünf Sekunden. HTTP schreibt, SignalR invalidiert; erneutes autorisiertes Lesen gleicht Ereignisverlust aus. Keine Offline-Schreib- oder Zustellgarantie. [Betriebsregeln](https://gitlab.rlp.net/mab-ws2026/recipoke/-/blob/docs/shared-shopping-list-review/docs/shared-shopping-lists.md).
