# API-Entwurf

Zugeordnet zu den fünf [geplanten Core-Screens](https://gitlab.rlp.net/mab-ws2026/recipoke/-/wikis/Wireframes), deren bisherige Zeichnungen am 19.11.2026 entfernt wurden und per Hand ersetzt werden. Die Zuordnung muss danach mit den neuen Zeichnungen abgeglichen werden. Bereits abgeglichen mit Endpunkten, DTOs, Angular-Services und dem vorhandenen Vertragssnapshot ([Quellen Q-02 bis Q-06](https://gitlab.rlp.net/mab-ws2026/recipoke/-/blob/main/docs/projekt/nachweise/QUELLEN.md)). **Vorhanden** bedeutet statisch im Code gefunden, nicht funktional neu verifiziert. Es ist keine Ersatz-API und keine vollständige OpenAPI-Spezifikation.

Alle Pfad-IDs sind GUIDs. JSON-Feldnamen folgen der bestehenden camelCase-Serialisierung. Geschützte Aufrufe nutzen die vorhandene Sitzung; alle schreibenden Requests tragen `X-RecipeAtlas: 1`. JSON-Writes verwenden `application/json`, Bild-PUTs einen rohen Binärbody mit passendem Content-Type, **kein Multipart**. `expectedVersion` im JSON bzw. `If-Match` als zitierte GUID bei Bild-/Löschoperationen beziehen sich auf den angezeigten Stand. Sitzungsprüfung API-02 und Kontextprüfung API-05 können durch Guards erneut auftreten; das sind keine neuen Ressourcen.

| API-ID | Ressource mit Pfad | HTTP-Methode | Zweck | Wichtigste Request-Felder / Parameter | Wichtigste Response-Felder | Bildschirm-ID | User-Story-ID | Status |
|---|---|---|---|---|---|---|---|---|
| API-01 | `/api/auth/login` | POST | Sitzung öffnen | JSON `username`, `password` | Kein Body (204), Sitzungscookie | WF-01 | US-01 | vorhanden |
| API-02 | `/api/auth/me` | GET | Identität/Sitzung prüfen | Sitzungscookie; keine Query | `id`, `username`, `displayName`, `isAdministrator`, `email`, `avatarUrl` (letzte Felder im Core nicht dargestellt) | WF-01 bis WF-05 | US-01; Voraussetzung US-02 bis US-08 | vorhanden |
| API-03 | `/api/auth/logout` | POST | Sitzung beenden | Leeres JSON-Objekt im vorhandenen Client; Cookie | Kein Body (204) | WF-02 | US-01 | vorhanden |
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
| API-15 | `/api/cookbooks/{cookbookId}/recipes/{id}` | DELETE | Bestätigtes Rezept dauerhaft entfernen | Pfad `cookbookId`, `id`; Header `If-Match` | Kein Body (204) | WF-05 → WF-03 | US-08 | vorhanden |

## Backend-Zugriffe der geplanten Screens

| Bildschirm | Lesen / Anzeigen | Schreiben / Aktion | Ausschließlich lokal |
|---|---|---|---|
| WF-01 | API-02 nach Login | API-01 | Feldvalidierung, Passwort sichtbar/verdeckt |
| WF-02 | API-02, API-04, optional API-13; beim Öffnen API-05 im Zielguard | API-03 | Auswahl/Navigation; keine Änderung des Kochbuchs |
| WF-03 | API-02/API-05, API-06, optional API-09 | Keine | Navigation, Debounce; Suche/Blättern lösen dann API-06 aus |
| WF-04 | API-02/API-05/API-07; bei bestehendem Rezept oder Konflikt API-08; vorhandenes Bild API-09 | API-10 oder API-11; anschließend bei Änderung API-12 oder API-14 | Formular, Reihenfolge durch Zeilenfolge, Vorschau/Resize, Bestätigung beim Verlassen, Konfliktauswahl ohne Save |
| WF-05 | API-02/API-05/API-08, optional API-09; Konflikt bei Löschung erneut API-08 | API-15 nach Bestätigung; danach Liste API-06 | Portionen, Zutatenhäkchen, Öffnen/Abbrechen des Löschdialogs |

Optionale Bilder werden über die vom Server gelieferten `imageUrl` geladen; keine öffentliche URL oder neue Proxyroute erfinden. Der Quellenlink `sourceUrl` öffnet auf Nutzeraktion eine externe Webseite und ist kein Recipoke-Backend-Zugriff. Der Blueprint selbst ruft keine dieser APIs auf.

## Regeln und begründete Abweichungen

**Keine API-Änderung erforderlich:** UX-01 verwendet vorhandenes `role`, UX-02 lokale Validierung, UX-03 vorhandenen Save-/Bildstatus. Deshalb enthält die Tabelle keine künstlichen Einträge „anzupassen“ oder „neu vorgeschlagen“. Diese beiden Statuswerte bleiben für spätere tatsächliche Änderungsbedarfe vorgesehen.

Die früheren unscoped CRUD-Pfade `/api/recipes/{id}` sind laut Endpunktcode stillgelegt und werden nicht wiederverwendet. Der vorhandene Import-Endpunkt `/api/recipes/import` ist ein bewusster Sonderfall außerhalb der ausgewählten Core-Screens, kein Widerspruch. Ein Rezeptupdate kann das Kochbuch nicht wechseln.

Mengen bleiben Strings, Schritte geordnete Strings. Bilder werden getrennt gespeichert; bei Teilerfolg bleiben Rezept-ID und jüngste Version erhalten. Bei Konflikten wird der Serverstand gelesen und ausdrücklich überprüft, ohne automatischen Write. Es gibt keinen Endpunkt für Zielportionen, Zutatenhäkchen, Foto-Vorschau oder bloße Konfliktauswahl. Rezept-POSTs besitzen keine aus Shopping übertragene Exactly-once-Garantie.

Berechtigungen: aktive Sitzung für geschützte Aufrufe, Read für Owner/Editor/Viewer, Write nur Owner/Editor; unbekannte/unzugängliche Ressourcen nicht offenlegen. Die Fehlerdarstellung nutzt vorhandene ProblemDetails bzw. Feldfehler. Vollständige Statuscodekataloge und Endpunkte von Erweiterungen bleiben bewusst außerhalb dieser Unterlage.

## Ergänzung: Shared Shopping List

Die bestehende API besitzt `/api/shopping-lists`, `/api/shopping-list-invitations` und `/api/shopping-events`. HTTP führt Schreibaktionen mit Versionsvorbedingungen und Operations-IDs aus; SignalR/LongPolling invalidiert nur. Reservierungen schützen einzelne Einträge, nicht ganze Listen. Die vollständige Story-/Wireframe-Zuordnung steht im [Shopping-API-Anhang](https://gitlab.rlp.net/mab-ws2026/recipoke/-/blob/docs/shared-shopping-list-review/docs/projekt/SHARED-SHOPPING-API.md).
