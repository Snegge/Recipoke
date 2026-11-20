# API-Zuordnung: Shared Shopping List

Review-Entwurf zu [EPIC-03](SHARED-SHOPPING-LISTE.md). Quelle sind die bestehenden [Endpoints](../../backend/RecipeAtlas.Api/Features/Shopping/Api/ShoppingEndpoints.cs), [DTOs](../../backend/RecipeAtlas.Api/Features/Shopping/Application/ShoppingContracts.cs) und der [OpenAPI-Vertrag](../../contracts/recipoke.openapi.json). Es wird keine zusätzliche API vorgeschlagen.

`L` steht für `/api/shopping-lists/{listId}`, `I` für `L/items/{id}`. `operationId` bezeichnet eine neue fachliche Aktion; für den Retry einer ungewissen Antwort bleiben ID und Payload unverändert. `expectedVersion` ist die Version des betroffenen Aggregats/Eintrags, keine automatisch zu erhöhende Zahl.

| Story / Wireframe | HTTP | Wesentliche Eingabe / Rückgabe |
|---|---|---|
| SL-01 / WF-08 | GET `/api/shopping-lists` | Vorschau, Rolle, Name, Anzahl offen/gekauft |
| SL-01 / WF-08 | POST `/api/shopping-lists` | `listId`, `name`, `operationId` |
| SL-02 / WF-08 | GET `/api/shopping-list-invitations` | Nur eigene Einladungen mit Listenname und ListVersion |
| SL-02 / WF-10 | POST `L/invitations` | `username`, `expectedVersion`, `operationId` |
| SL-02 / WF-08 | POST `L/invitations/{id}/respond` | `accept`, `expectedVersion`, `operationId` |
| SL-02 / WF-10 | DELETE `L/invitations/{id}` | `If-Match`, `X-Operation-Id` |
| SL-03 / WF-09 | GET `L` | Autorisierter Snapshot einschließlich Items, Mitglieder und Einladungen |
| SL-03 / WF-09 | POST `L/items` | `id`, `text`, `operationId` |
| SL-04 / WF-09 | POST `I/reservation` | `token`, `expectedVersion`; Antwort mit Ablaufzeit |
| SL-04 / WF-09 | PUT `I` | `text`, `expectedVersion`, `token`, `operationId` |
| SL-04 / WF-09 | DELETE `I/reservation` | JSON-Body mit `token` |
| SL-03 / WF-09 | PUT `I/purchased` | `purchased`, `expectedVersion`, `operationId` |
| SL-05 / WF-09 | DELETE `I` | `If-Match`, `X-Operation-Id`; Antwort mit UndoUntilUtc |
| SL-05 / WF-09 | POST `I/restore` | `deletionOperationId`, neue `operationId` |
| SL-06 / WF-10 | PUT `L` | `name`, `expectedVersion`, `operationId` |
| SL-06 / WF-10 | DELETE `L/members/{userId}` | `If-Match`, `X-Operation-Id` |
| SL-06 / WF-10 | POST `L/leave` | `expectedVersion`, `operationId` |
| SL-06 / WF-10 | POST `L/transfer` | `newOwnerUserId`, `expectedVersion`, `operationId` |
| SL-06 / WF-10 | DELETE `L` | `If-Match`, `X-Operation-Id`; bewusste Bestätigung im Client |

Alle Routen sind authentifiziert. Browser-Schreibzugriffe behalten den bestehenden Header `X-RecipeAtlas: 1`. Listen-/Eintragsversionen sowie Rollen und aktive Mitgliedschaft werden serverseitig geprüft. Eine UI-Sperre ersetzt diese Prüfungen nicht. Ungültige Eingaben, Versionskonflikte, Reservierungen und Rechteverlust sind getrennte Fehlerzustände; bei unklarer Schreibantwort wird kein Erfolg vorgetäuscht.

`/api/shopping-events` ist der SignalR-Endpunkt mit LongPolling, kein zweiter Schreibkanal. `Watch(listId)` setzt autorisierten Zugriff voraus; `Changed` führt zum erneuten Lesen, `AccessLost` stoppt weitere Zugriffe. Für Offline-Schreiben, Rezeptzutatenübernahme und Mengenaggregation gibt es in diesem Feature keinen implementierten Vertrag.
