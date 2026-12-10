# API-Entwurf

Überarbeiteter Zwischenstand vom 10.12.2026. Ab jetzt wird der Vertrag in [docs/api/openapi.yaml](../../api/openapi.yaml) gepflegt. Diese Wiki-Fassung bleibt als Zwischenstand erhalten.

## Sicherung des bisherigen Entwurfs

Der zuvor veröffentlichte Entwurf wurde **vor der Änderung unverändert gesichert**: [Wiki-Sicherung](https://gitlab.rlp.net/mab-ws2026/recipoke/-/wikis/API-Entwurf-Stand-2026-12-10) und [versionierbare lokale Kopie](../../api/history/API-Entwurf-2026-12-10.md). Die bestehende Seitenhistorie bleibt erhalten. Die Sicherung bezeichnet den tatsächlich vorgefundenen Stand; sie behauptet keine nachträgliche Zuordnung zu einem unbekannten ursprünglichen Worksheet-3-Commit.

## Langfristiger Vertrag

Verbindlicher API-Vertrag für Recipoke. Diese YAML-Datei wird gepflegt; das Wiki hält den überarbeiteten Zwischenstand fest. JSON-Antworten dürfen neue optionale Felder erhalten: Clients ignorieren unbekannte Antwortfelder. Bestehende Felder, Typen und Bedeutungen werden nicht still geändert. Keine automatische Wiederholung unsicherer Schreiboperationen. Problem Details (RFC 9457), ergänzt um optionales code und Validierungs-errors. API-Antworten: Cache-Control: no-store. Eine API-Instanz; keine Offline-Schreibgarantie.

Alle IDs sind UUIDs. Geschützte Aufrufe verwenden das HttpOnly-Cookie `Recipoke.Session`. Schreibende API-Aufrufe benötigen `X-RecipeAtlas: 1`. JSON: `application/json`; Bilder: rohe JPEG/PNG/WebP-Bytes, kein Multipart. Versions-UUIDs kommen aus dem zuletzt angezeigten autorisierten GET; `If-Match` wird stark zitiert. Eine Version ist keine Berechtigung. Unzugängliche Ressourcen werden mit 404 verborgen.

Fehler: `application/problem+json` mit `type`, `title`, `status` und optional `detail`, `instance`, `code`; Feldvalidierung ergänzt `errors`. Clients werten HTTP-Status und vorhandenes `code` aus, nicht übersetzbare Texte. Auch unbekannte Fehler-Erweiterungen müssen toleriert werden. 204 hat keinen Antwortbody.

Beispiel Konflikt: `{"type":"about:blank","title":"Resource changed","status":409,"code":"concurrency_conflict"}`. Der konkrete type/title-Text kann abweichen.

Die Rezeptliste ist paginiert. Andere derzeit vollständige Listen werden unten ausdrücklich als Prototypgrenze ausgewiesen; für unbeschränkt große Bestände besteht keine Vollständigkeits-/Performancezusage. Die Einladungswarteschlange liefert fünf Einträge; das ist keine frei navigierbare Pagination.

## Prüfbarkeit

Je HTTP-Operation stehen Status- und Antwortinhaltprüfungen in [api_contract_smoke.py](../../../tests/api_contract_smoke.py), Beispielanfragen in [requests.http](../../api/requests.http). Der Test meldet fehlende Operationen als Fehler. Der externe Import wird lokal deterministisch mit 503 `ai_not_configured` geprüft, ohne kostenpflichtigen Anbieter. Start, Prüfbefehle und offene Zusagen: [README](../../../README.md#api-abgabe-und-prüfbarkeit).

Die drei Fälle betreffen Rezept-PUT: [verlorene Antwort](../../api/issues/retry.md), [konkurrierende Clients](../../api/issues/concurrency.md), [neues optionales Antwortfeld](../../api/issues/optional-field.md). Veröffentlichte Issue-Links stehen im [Veröffentlichungsnachweis](../../api/publication.json).

## Endpunkte

Die bestehende [Zuordnung zu Stories und Wireframes](../../api/history/API-Entwurf-2026-12-10.md) bleibt im gesicherten Entwurf nachvollziehbar. Die folgenden Einträge umfassen zusätzlich Konten- und Verwaltungsoperationen. Maßgeblich für Schemas und Pflichtfelder ist OpenAPI.

### `DELETE /api/account/avatar`

**Erfolg:** 204.

**Wichtigste Fehler:** 400: Ungültige Eingabe, JSON oder Version; keine fachliche Änderung.; 401: Aktive Anmeldung fehlt oder Sitzung ist ungültig.; 403: Rolle/Aktion nicht erlaubt oder X-RecipeAtlas: 1 fehlt.; 500: Unerwarteter Serverfehler; Ausgang einer Schreibanfrage vor Wiederholung klären.; 503: Setup oder benötigte Provider-/Einladungskonfiguration fehlt.

Berechtigung: Aktives Konto, ausschließlich eigenes Profil.

Wiederholung: Profil- und Bildersetzung setzen denselben fachlichen Zielzustand erneut; Bildersetzung kann eine neue Bild-URL erzeugen. DELETE avatar ist wiederholbar (204). Kein Antwortbeleg.

Gleichzeitige Änderung: Kein Versionstoken: letzte gespeicherte Profil-/Bildänderung gewinnt. Eindeutigkeit der E-Mail wird geprüft (400).

Pagination: Nicht anwendbar (Einzelressource oder Schreibantwort).

**Beispiel/Test:** Block `delete_api_account_avatar` in requests.http; api_contract_smoke.py.

### `PUT /api/account/avatar`

**Erfolg:** 200.

**Wichtigste Fehler:** 400: Ungültige Eingabe, JSON oder Version; keine fachliche Änderung.; 401: Aktive Anmeldung fehlt oder Sitzung ist ungültig.; 403: Rolle/Aktion nicht erlaubt oder X-RecipeAtlas: 1 fehlt.; 413: Bild über 5 MiB oder Request über dem Serverlimit.; 415: Bildsignatur wird nicht unterstützt; JPEG, PNG oder WebP verwenden.; 500: Unerwarteter Serverfehler; Ausgang einer Schreibanfrage vor Wiederholung klären.; 503: Setup oder benötigte Provider-/Einladungskonfiguration fehlt.

Berechtigung: Aktives Konto, ausschließlich eigenes Profil.

Wiederholung: Profil- und Bildersetzung setzen denselben fachlichen Zielzustand erneut; Bildersetzung kann eine neue Bild-URL erzeugen. DELETE avatar ist wiederholbar (204). Kein Antwortbeleg.

Gleichzeitige Änderung: Kein Versionstoken: letzte gespeicherte Profil-/Bildänderung gewinnt. Eindeutigkeit der E-Mail wird geprüft (400).

Pagination: Nicht anwendbar (Einzelressource oder Schreibantwort).

**Beispiel/Test:** Block `put_api_account_avatar` in requests.http; api_contract_smoke.py.

### `PUT /api/account/profile`

**Erfolg:** 200.

**Wichtigste Fehler:** 400: Ungültige Eingabe, JSON oder Version; keine fachliche Änderung.; 401: Aktive Anmeldung fehlt oder Sitzung ist ungültig.; 403: Rolle/Aktion nicht erlaubt oder X-RecipeAtlas: 1 fehlt.; 500: Unerwarteter Serverfehler; Ausgang einer Schreibanfrage vor Wiederholung klären.; 503: Setup oder benötigte Provider-/Einladungskonfiguration fehlt.

Berechtigung: Aktives Konto, ausschließlich eigenes Profil.

Wiederholung: Profil- und Bildersetzung setzen denselben fachlichen Zielzustand erneut; Bildersetzung kann eine neue Bild-URL erzeugen. DELETE avatar ist wiederholbar (204). Kein Antwortbeleg.

Gleichzeitige Änderung: Kein Versionstoken: letzte gespeicherte Profil-/Bildänderung gewinnt. Eindeutigkeit der E-Mail wird geprüft (400).

Pagination: Nicht anwendbar (Einzelressource oder Schreibantwort).

**Beispiel/Test:** Block `put_api_account_profile` in requests.http; api_contract_smoke.py.

### `GET /api/accounts/{id}/avatar`

**Erfolg:** 200.

**Wichtigste Fehler:** 401: Aktive Anmeldung fehlt oder Sitzung ist ungültig.; 403: Rolle/Aktion nicht erlaubt oder X-RecipeAtlas: 1 fehlt.; 404: Ressource fehlt oder ist für dieses Konto nicht zugänglich.; 500: Unerwarteter Serverfehler; Ausgang einer Schreibanfrage vor Wiederholung klären.; 503: Setup oder benötigte Provider-/Einladungskonfiguration fehlt.

Berechtigung: Aktives Konto: eigenes Bild, gemeinsames Kochbuch oder ausdrücklich erlaubte Einladungsvorschau; sonst 404.

Wiederholung: Lesend und ohne fachliche Änderung wiederholbar; der gelesene Zustand kann inzwischen neuer sein.

Gleichzeitige Änderung: Kein Schreibzugriff. Kein über mehrere Requests fixierter Snapshot.

Pagination: Nicht anwendbar (Einzelressource oder Schreibantwort).

**Beispiel/Test:** Block `get_api_accounts_id_avatar` in requests.http; api_contract_smoke.py.

### `GET /api/admin/accounts`

**Erfolg:** 200.

**Wichtigste Fehler:** 401: Aktive Anmeldung fehlt oder Sitzung ist ungültig.; 403: Rolle/Aktion nicht erlaubt oder X-RecipeAtlas: 1 fehlt.; 500: Unerwarteter Serverfehler; Ausgang einer Schreibanfrage vor Wiederholung klären.; 503: Setup oder benötigte Provider-/Einladungskonfiguration fehlt.

Berechtigung: Aktives Administratorkonto. Administration gewährt keinen Zugriff auf fremde Rezepte/Kochbücher.

Wiederholung: Lesend und ohne fachliche Änderung wiederholbar; der gelesene Zustand kann inzwischen neuer sein.

Gleichzeitige Änderung: Kein Schreibzugriff. Kein über mehrere Requests fixierter Snapshot.

Pagination: Derzeit vollständiges Array ohne Pagination. Grenze des Prototyps: für große Bestände nicht zugesagt; vor größerem Betrieb ist ein abgestimmter paginierter Vertrag erforderlich.

**Beispiel/Test:** Block `get_api_admin_accounts` in requests.http; api_contract_smoke.py.

### `PUT /api/admin/accounts/{id}/status`

**Erfolg:** 204.

**Wichtigste Fehler:** 400: Ungültige Eingabe, JSON oder Version; keine fachliche Änderung.; 401: Aktive Anmeldung fehlt oder Sitzung ist ungültig.; 403: Rolle/Aktion nicht erlaubt oder X-RecipeAtlas: 1 fehlt.; 404: Ressource fehlt oder ist für dieses Konto nicht zugänglich.; 500: Unerwarteter Serverfehler; Ausgang einer Schreibanfrage vor Wiederholung klären.; 503: Setup oder benötigte Provider-/Einladungskonfiguration fehlt.

Berechtigung: Aktives Administratorkonto. Administration gewährt keinen Zugriff auf fremde Rezepte/Kochbücher.

Wiederholung: Derselbe Zielstatus ist wiederholbar mit 204. Keine wiederholte Security-Stamp-Änderung, wenn der Status schon gilt.

Gleichzeitige Änderung: Kein Versionstoken. Bei entgegengesetzten parallelen Befehlen gilt der zuletzt gespeicherte Zielstatus. Administratoren sind über diese Route nicht deaktivierbar (403).

Pagination: Nicht anwendbar (Einzelressource oder Schreibantwort).

**Beispiel/Test:** Block `put_api_admin_accounts_id_status` in requests.http; api_contract_smoke.py.

### `GET /api/admin/invitations`

**Erfolg:** 200.

**Wichtigste Fehler:** 401: Aktive Anmeldung fehlt oder Sitzung ist ungültig.; 403: Rolle/Aktion nicht erlaubt oder X-RecipeAtlas: 1 fehlt.; 500: Unerwarteter Serverfehler; Ausgang einer Schreibanfrage vor Wiederholung klären.; 503: Setup oder benötigte Provider-/Einladungskonfiguration fehlt.

Berechtigung: Aktives Administratorkonto. Administration gewährt keinen Zugriff auf fremde Rezepte/Kochbücher.

Wiederholung: Lesend und ohne fachliche Änderung wiederholbar; der gelesene Zustand kann inzwischen neuer sein.

Gleichzeitige Änderung: Kein Schreibzugriff. Kein über mehrere Requests fixierter Snapshot.

Pagination: Derzeit vollständiges Array ohne Pagination. Grenze des Prototyps: für große Bestände nicht zugesagt; vor größerem Betrieb ist ein abgestimmter paginierter Vertrag erforderlich.

**Beispiel/Test:** Block `get_api_admin_invitations` in requests.http; api_contract_smoke.py.

### `POST /api/admin/invitations`

**Erfolg:** 200.

**Wichtigste Fehler:** 400: Ungültige Eingabe, JSON oder Version; keine fachliche Änderung.; 401: Aktive Anmeldung fehlt oder Sitzung ist ungültig.; 403: Rolle/Aktion nicht erlaubt oder X-RecipeAtlas: 1 fehlt.; 500: Unerwarteter Serverfehler; Ausgang einer Schreibanfrage vor Wiederholung klären.; 503: Setup oder benötigte Provider-/Einladungskonfiguration fehlt.

Berechtigung: Aktives Administratorkonto. Administration gewährt keinen Zugriff auf fremde Rezepte/Kochbücher.

Wiederholung: Nicht idempotent: erneute Zustellung erzeugt eine weitere Ressource und eine neue ID. Kein Idempotenzschlüssel. Nach verlorener Antwort Bestand prüfen; nicht automatisch erneut senden.

Gleichzeitige Änderung: Unabhängige parallele Anlagen können beide erfolgreich sein und unterschiedliche IDs erzeugen; keine fachliche Duplikaterkennung zugesagt.

Pagination: Nicht anwendbar (Einzelressource oder Schreibantwort).

**Beispiel/Test:** Block `post_api_admin_invitations` in requests.http; api_contract_smoke.py.

### `DELETE /api/admin/invitations/{id}`

**Erfolg:** 204.

**Wichtigste Fehler:** 400: Ungültige Eingabe, JSON oder Version; keine fachliche Änderung.; 401: Aktive Anmeldung fehlt oder Sitzung ist ungültig.; 403: Rolle/Aktion nicht erlaubt oder X-RecipeAtlas: 1 fehlt.; 404: Ressource fehlt oder ist für dieses Konto nicht zugänglich.; 409: Versions- oder Zustandskonflikt; code und aktuellen autorisierten Zustand prüfen.; 500: Unerwarteter Serverfehler; Ausgang einer Schreibanfrage vor Wiederholung klären.; 503: Setup oder benötigte Provider-/Einladungskonfiguration fehlt.

Berechtigung: Aktives Administratorkonto. Administration gewährt keinen Zugriff auf fremde Rezepte/Kochbücher.

Wiederholung: Erster Widerruf 204; erneuter Widerruf eines nicht mehr offenen Tokens 409 invitation_not_pending.

Gleichzeitige Änderung: Einlösung/Widerruf sind transaktional geordnet; nur Pending kann widerrufen werden.

Pagination: Nicht anwendbar (Einzelressource oder Schreibantwort).

**Beispiel/Test:** Block `delete_api_admin_invitations_id` in requests.http; api_contract_smoke.py.

### `POST /api/auth/login`

**Erfolg:** 204.

**Wichtigste Fehler:** 400: Ungültige Eingabe, JSON oder Version; keine fachliche Änderung.; 401: Aktive Anmeldung fehlt oder Sitzung ist ungültig.; 403: Rolle/Aktion nicht erlaubt oder X-RecipeAtlas: 1 fehlt.; 429: Anfragelimit erreicht; später erneut versuchen.; 500: Unerwarteter Serverfehler; Ausgang einer Schreibanfrage vor Wiederholung klären.; 503: Setup oder benötigte Provider-/Einladungskonfiguration fehlt.

Berechtigung: Ohne Sitzung; bei Schreiben X-RecipeAtlas: 1. Login benötigt Zugangsdaten, Einladungsaufrufe den geheimen Einladungstoken.

Wiederholung: Erneute gültige Anmeldung liefert 204 und setzt ein Sitzungscookie; keine neue Kontorressource. Fehlversuche zählen zum Lockout/Rate-Limit.

Gleichzeitige Änderung: Parallele Sitzungen sind erlaubt; Login prüft aktuellen Kontostatus. 10 Login-Anfragen je 15 Minuten pro API-Instanz, danach 429.

Pagination: Nicht anwendbar (Einzelressource oder Schreibantwort).

**Beispiel/Test:** Block `post_api_auth_login` in requests.http; api_contract_smoke.py.

### `POST /api/auth/logout`

**Erfolg:** 204.

**Wichtigste Fehler:** 400: Ungültige Eingabe, JSON oder Version; keine fachliche Änderung.; 401: Aktive Anmeldung fehlt oder Sitzung ist ungültig.; 403: Rolle/Aktion nicht erlaubt oder X-RecipeAtlas: 1 fehlt.; 500: Unerwarteter Serverfehler; Ausgang einer Schreibanfrage vor Wiederholung klären.; 503: Setup oder benötigte Provider-/Einladungskonfiguration fehlt.

Berechtigung: Aktives Konto; nur eigene bzw. zugängliche Daten.

Wiederholung: Erster Aufruf 204, nach entferntem Cookie 401. Keine zusätzliche fachliche Wirkung.

Gleichzeitige Änderung: Beendet die aufrufende Sitzung; keine globale Abmeldung aller parallelen Sitzungen.

Pagination: Nicht anwendbar (Einzelressource oder Schreibantwort).

**Beispiel/Test:** Block `post_api_auth_logout` in requests.http; api_contract_smoke.py.

### `GET /api/auth/me`

**Erfolg:** 200.

**Wichtigste Fehler:** 401: Aktive Anmeldung fehlt oder Sitzung ist ungültig.; 403: Rolle/Aktion nicht erlaubt oder X-RecipeAtlas: 1 fehlt.; 500: Unerwarteter Serverfehler; Ausgang einer Schreibanfrage vor Wiederholung klären.; 503: Setup oder benötigte Provider-/Einladungskonfiguration fehlt.

Berechtigung: Aktives Konto; nur eigene bzw. zugängliche Daten.

Wiederholung: Lesend und ohne fachliche Änderung wiederholbar; der gelesene Zustand kann inzwischen neuer sein.

Gleichzeitige Änderung: Kein Schreibzugriff. Kein über mehrere Requests fixierter Snapshot.

Pagination: Nicht anwendbar (Einzelressource oder Schreibantwort).

**Beispiel/Test:** Block `get_api_auth_me` in requests.http; api_contract_smoke.py.

### `POST /api/auth/password`

**Erfolg:** 204.

**Wichtigste Fehler:** 400: Ungültige Eingabe, JSON oder Version; keine fachliche Änderung.; 401: Aktive Anmeldung fehlt oder Sitzung ist ungültig.; 403: Rolle/Aktion nicht erlaubt oder X-RecipeAtlas: 1 fehlt.; 500: Unerwarteter Serverfehler; Ausgang einer Schreibanfrage vor Wiederholung klären.; 503: Setup oder benötigte Provider-/Einladungskonfiguration fehlt.

Berechtigung: Aktives Konto; nur eigene bzw. zugängliche Daten.

Wiederholung: Erneut mit altem currentPassword: 400. Nach verlorener Antwort neue Anmeldung prüfen; keine automatische Wiederholung.

Gleichzeitige Änderung: Passwortprüfung/Identity-Update; andere Sitzungen werden ungültig. Kein öffentliches expectedVersion-Protokoll.

Pagination: Nicht anwendbar (Einzelressource oder Schreibantwort).

**Beispiel/Test:** Block `post_api_auth_password` in requests.http; api_contract_smoke.py.

### `GET /api/cookbook-invitations`

**Erfolg:** 200.

**Wichtigste Fehler:** 401: Aktive Anmeldung fehlt oder Sitzung ist ungültig.; 403: Rolle/Aktion nicht erlaubt oder X-RecipeAtlas: 1 fehlt.; 500: Unerwarteter Serverfehler; Ausgang einer Schreibanfrage vor Wiederholung klären.; 503: Setup oder benötigte Provider-/Einladungskonfiguration fehlt.

Berechtigung: Aktives Konto; ausschließlich eigene Einladungen.

Wiederholung: Lesend und ohne fachliche Änderung wiederholbar; der gelesene Zustand kann inzwischen neuer sein.

Gleichzeitige Änderung: Kein Schreibzugriff. Kein über mehrere Requests fixierter Snapshot.

Pagination: Arbeitswarteschlange: höchstens 5 älteste Einladungen, nach Antwort erneut GET. Kein frei navigierbares page-/Cursor-Protokoll.

**Beispiel/Test:** Block `get_api_cookbook_invitations` in requests.http; api_contract_smoke.py.

### `POST /api/cookbook-invitations/{id}`

**Erfolg:** 204.

**Wichtigste Fehler:** 400: Ungültige Eingabe, JSON oder Version; keine fachliche Änderung.; 401: Aktive Anmeldung fehlt oder Sitzung ist ungültig.; 403: Rolle/Aktion nicht erlaubt oder X-RecipeAtlas: 1 fehlt.; 404: Ressource fehlt oder ist für dieses Konto nicht zugänglich.; 409: Versions- oder Zustandskonflikt; code und aktuellen autorisierten Zustand prüfen.; 428: Erforderliche Version fehlt; zuerst aktuellen Stand lesen.; 500: Unerwarteter Serverfehler; Ausgang einer Schreibanfrage vor Wiederholung klären.; 503: Setup oder benötigte Provider-/Einladungskonfiguration fehlt.

Berechtigung: Aktives Konto; ausschließlich eigene Einladungen.

Wiederholung: Keine Antwortwiederholung. Nach erfolgreicher Änderung ist die alte Version verbraucht: dieselbe Anfrage scheitert mit 409; bei inzwischen gelöschter/unzugänglicher Ressource 404 bzw. fehlender Berechtigung 403. Keine zweite Wirkung.

Gleichzeitige Änderung: expectedVersion im JSON ist erforderlich: fehlend 428, fehlerhaft 400, veraltet 409. Versionsvergleich und Änderung erfolgen atomar. Zwei Änderungen derselben Version können nicht beide erfolgreich sein. Danach autorisiert neu lesen und bewusst entscheiden.

Pagination: Nicht anwendbar (Einzelressource oder Schreibantwort).

**Beispiel/Test:** Block `post_api_cookbook_invitations_id` in requests.http; api_contract_smoke.py.

### `GET /api/cookbooks`

**Erfolg:** 200.

**Wichtigste Fehler:** 401: Aktive Anmeldung fehlt oder Sitzung ist ungültig.; 403: Rolle/Aktion nicht erlaubt oder X-RecipeAtlas: 1 fehlt.; 500: Unerwarteter Serverfehler; Ausgang einer Schreibanfrage vor Wiederholung klären.; 503: Setup oder benötigte Provider-/Einladungskonfiguration fehlt.

Berechtigung: Aktives Konto; nur eigene bzw. zugängliche Daten.

Wiederholung: Lesend und ohne fachliche Änderung wiederholbar; der gelesene Zustand kann inzwischen neuer sein.

Gleichzeitige Änderung: Kein Schreibzugriff. Kein über mehrere Requests fixierter Snapshot.

Pagination: Derzeit vollständiges Array ohne Pagination. Grenze des Prototyps: für große Bestände nicht zugesagt; vor größerem Betrieb ist ein abgestimmter paginierter Vertrag erforderlich.

**Beispiel/Test:** Block `get_api_cookbooks` in requests.http; api_contract_smoke.py.

### `POST /api/cookbooks`

**Erfolg:** 201.

**Wichtigste Fehler:** 400: Ungültige Eingabe, JSON oder Version; keine fachliche Änderung.; 401: Aktive Anmeldung fehlt oder Sitzung ist ungültig.; 403: Rolle/Aktion nicht erlaubt oder X-RecipeAtlas: 1 fehlt.; 404: Ein als anf?ngliches Mitglied genanntes aktives Konto existiert nicht; gesamte Kochbuchanlage wird zur?ckgerollt.; 409: Versions- oder Zustandskonflikt; code und aktuellen autorisierten Zustand prüfen.; 500: Unerwarteter Serverfehler; Ausgang einer Schreibanfrage vor Wiederholung klären.; 503: Setup oder benötigte Provider-/Einladungskonfiguration fehlt.

Berechtigung: Aktives Konto; nur eigene bzw. zugängliche Daten.

Wiederholung: Nicht idempotent: erneute Zustellung erzeugt eine weitere Ressource und eine neue ID. Kein Idempotenzschlüssel. Nach verlorener Antwort Bestand prüfen; nicht automatisch erneut senden.

Gleichzeitige Änderung: Unabhängige parallele Anlagen können beide erfolgreich sein und unterschiedliche IDs erzeugen; keine fachliche Duplikaterkennung zugesagt.

Pagination: Nicht anwendbar (Einzelressource oder Schreibantwort).

**Beispiel/Test:** Block `post_api_cookbooks` in requests.http; api_contract_smoke.py.

### `GET /api/cookbooks/{cookbookId}/recipes`

**Erfolg:** 200.

**Wichtigste Fehler:** 400: Ungültige Eingabe, JSON oder Version; keine fachliche Änderung.; 401: Aktive Anmeldung fehlt oder Sitzung ist ungültig.; 403: Rolle/Aktion nicht erlaubt oder X-RecipeAtlas: 1 fehlt.; 404: Ressource fehlt oder ist für dieses Konto nicht zugänglich.; 500: Unerwarteter Serverfehler; Ausgang einer Schreibanfrage vor Wiederholung klären.; 503: Setup oder benötigte Provider-/Einladungskonfiguration fehlt.

Berechtigung: Kochbuch-Owner/Editor/Viewer.

Wiederholung: Lesend und ohne fachliche Änderung wiederholbar; der gelesene Zustand kann inzwischen neuer sein.

Gleichzeitige Änderung: Kein Schreibzugriff. Kein über mehrere Requests fixierter Snapshot.

Pagination: Offset-Pagination: page ab 1 (Standard 1, maximal 100000), pageSize 1–100 (Standard 20), search maximal 200 Zeichen. Sortierung updatedAtUtc absteigend, dann id. Antwort items,total,page,pageSize. Leere/zu hohe Seite: 200 mit leerem items. Bei gleichzeitigen Änderungen sind Verschiebungen/Duplikate zwischen Seiten möglich; kein Snapshot-Cursor.

**Beispiel/Test:** Block `get_api_cookbooks_cookbookId_recipes` in requests.http; api_contract_smoke.py.

### `POST /api/cookbooks/{cookbookId}/recipes`

**Erfolg:** 201.

**Wichtigste Fehler:** 400: Ungültige Eingabe, JSON oder Version; keine fachliche Änderung.; 401: Aktive Anmeldung fehlt oder Sitzung ist ungültig.; 403: Rolle/Aktion nicht erlaubt oder X-RecipeAtlas: 1 fehlt.; 404: Ressource fehlt oder ist für dieses Konto nicht zugänglich.; 500: Unerwarteter Serverfehler; Ausgang einer Schreibanfrage vor Wiederholung klären.; 503: Setup oder benötigte Provider-/Einladungskonfiguration fehlt.

Berechtigung: Kochbuch-Owner oder Editor; Viewer erhält 403, Nichtmitglied 404.

Wiederholung: Nicht idempotent: erneute Zustellung erzeugt eine weitere Ressource und eine neue ID. Kein Idempotenzschlüssel. Nach verlorener Antwort Bestand prüfen; nicht automatisch erneut senden.

Gleichzeitige Änderung: Unabhängige parallele Anlagen können beide erfolgreich sein und unterschiedliche IDs erzeugen; keine fachliche Duplikaterkennung zugesagt.

Pagination: Nicht anwendbar (Einzelressource oder Schreibantwort).

**Beispiel/Test:** Block `post_api_cookbooks_cookbookId_recipes` in requests.http; api_contract_smoke.py.

### `DELETE /api/cookbooks/{cookbookId}/recipes/{id}`

**Erfolg:** 204.

**Wichtigste Fehler:** 400: Ungültige Eingabe, JSON oder Version; keine fachliche Änderung.; 401: Aktive Anmeldung fehlt oder Sitzung ist ungültig.; 403: Rolle/Aktion nicht erlaubt oder X-RecipeAtlas: 1 fehlt.; 404: Ressource fehlt oder ist für dieses Konto nicht zugänglich.; 412: If-Match stimmt nicht mit der aktuellen Version überein; keine Änderung.; 428: Erforderliche Version fehlt; zuerst aktuellen Stand lesen.; 500: Unerwarteter Serverfehler; Ausgang einer Schreibanfrage vor Wiederholung klären.; 503: Setup oder benötigte Provider-/Einladungskonfiguration fehlt.

Berechtigung: Kochbuch-Owner oder Editor; Viewer erhält 403, Nichtmitglied 404.

Wiederholung: Keine Antwortwiederholung. Nach erfolgreicher Änderung ist die alte Version verbraucht: dieselbe Anfrage scheitert mit 412; bei inzwischen gelöschter/unzugänglicher Ressource 404 bzw. fehlender Berechtigung 403. Keine zweite Wirkung.

Gleichzeitige Änderung: If-Match als einzelne stark zitierte Versions-UUID ist erforderlich: fehlend 428, fehlerhaft 400, veraltet 412. Versionsvergleich und Änderung erfolgen atomar. Zwei Änderungen derselben Version können nicht beide erfolgreich sein. Danach autorisiert neu lesen und bewusst entscheiden.

Pagination: Nicht anwendbar (Einzelressource oder Schreibantwort).

**Beispiel/Test:** Block `delete_api_cookbooks_cookbookId_recipes_id` in requests.http; api_contract_smoke.py.

### `GET /api/cookbooks/{cookbookId}/recipes/{id}`

**Erfolg:** 200.

**Wichtigste Fehler:** 401: Aktive Anmeldung fehlt oder Sitzung ist ungültig.; 403: Rolle/Aktion nicht erlaubt oder X-RecipeAtlas: 1 fehlt.; 404: Ressource fehlt oder ist für dieses Konto nicht zugänglich.; 500: Unerwarteter Serverfehler; Ausgang einer Schreibanfrage vor Wiederholung klären.; 503: Setup oder benötigte Provider-/Einladungskonfiguration fehlt.

Berechtigung: Kochbuch-Owner/Editor/Viewer.

Wiederholung: Lesend und ohne fachliche Änderung wiederholbar; der gelesene Zustand kann inzwischen neuer sein.

Gleichzeitige Änderung: Kein Schreibzugriff. Kein über mehrere Requests fixierter Snapshot.

Pagination: Nicht anwendbar (Einzelressource oder Schreibantwort).

**Beispiel/Test:** Block `get_api_cookbooks_cookbookId_recipes_id` in requests.http; api_contract_smoke.py.

### `PUT /api/cookbooks/{cookbookId}/recipes/{id}`

**Erfolg:** 200.

**Wichtigste Fehler:** 400: Ungültige Eingabe, JSON oder Version; keine fachliche Änderung.; 401: Aktive Anmeldung fehlt oder Sitzung ist ungültig.; 403: Rolle/Aktion nicht erlaubt oder X-RecipeAtlas: 1 fehlt.; 404: Ressource fehlt oder ist für dieses Konto nicht zugänglich.; 409: Versions- oder Zustandskonflikt; code und aktuellen autorisierten Zustand prüfen.; 428: Erforderliche Version fehlt; zuerst aktuellen Stand lesen.; 500: Unerwarteter Serverfehler; Ausgang einer Schreibanfrage vor Wiederholung klären.; 503: Setup oder benötigte Provider-/Einladungskonfiguration fehlt.

Berechtigung: Kochbuch-Owner oder Editor; Viewer erhält 403, Nichtmitglied 404.

Wiederholung: Keine Antwortwiederholung. Nach erfolgreicher Änderung ist die alte Version verbraucht: dieselbe Anfrage scheitert mit 409; bei inzwischen gelöschter/unzugänglicher Ressource 404 bzw. fehlender Berechtigung 403. Keine zweite Wirkung.

Gleichzeitige Änderung: expectedVersion im JSON ist erforderlich: fehlend 428, fehlerhaft 400, veraltet 409. Versionsvergleich und Änderung erfolgen atomar. Zwei Änderungen derselben Version können nicht beide erfolgreich sein. Danach autorisiert neu lesen und bewusst entscheiden.

Pagination: Nicht anwendbar (Einzelressource oder Schreibantwort).

**Beispiel/Test:** Block `put_api_cookbooks_cookbookId_recipes_id` in requests.http; api_contract_smoke.py.

### `DELETE /api/cookbooks/{cookbookId}/recipes/{id}/image`

**Erfolg:** 200.

**Wichtigste Fehler:** 400: Ungültige Eingabe, JSON oder Version; keine fachliche Änderung.; 401: Aktive Anmeldung fehlt oder Sitzung ist ungültig.; 403: Rolle/Aktion nicht erlaubt oder X-RecipeAtlas: 1 fehlt.; 404: Ressource fehlt oder ist für dieses Konto nicht zugänglich.; 412: If-Match stimmt nicht mit der aktuellen Version überein; keine Änderung.; 428: Erforderliche Version fehlt; zuerst aktuellen Stand lesen.; 500: Unerwarteter Serverfehler; Ausgang einer Schreibanfrage vor Wiederholung klären.; 503: Setup oder benötigte Provider-/Einladungskonfiguration fehlt.

Berechtigung: Kochbuch-Owner oder Editor; Viewer erhält 403, Nichtmitglied 404.

Wiederholung: Keine Antwortwiederholung. Nach erfolgreicher Änderung ist die alte Version verbraucht: dieselbe Anfrage scheitert mit 412; bei inzwischen gelöschter/unzugänglicher Ressource 404 bzw. fehlender Berechtigung 403. Keine zweite Wirkung.

Gleichzeitige Änderung: If-Match als einzelne stark zitierte Versions-UUID ist erforderlich: fehlend 428, fehlerhaft 400, veraltet 412. Versionsvergleich und Änderung erfolgen atomar. Zwei Änderungen derselben Version können nicht beide erfolgreich sein. Danach autorisiert neu lesen und bewusst entscheiden.

Pagination: Nicht anwendbar (Einzelressource oder Schreibantwort).

**Beispiel/Test:** Block `delete_api_cookbooks_cookbookId_recipes_id_image` in requests.http; api_contract_smoke.py.

### `GET /api/cookbooks/{cookbookId}/recipes/{id}/image`

**Erfolg:** 200.

**Wichtigste Fehler:** 401: Aktive Anmeldung fehlt oder Sitzung ist ungültig.; 403: Rolle/Aktion nicht erlaubt oder X-RecipeAtlas: 1 fehlt.; 404: Ressource fehlt oder ist für dieses Konto nicht zugänglich.; 500: Unerwarteter Serverfehler; Ausgang einer Schreibanfrage vor Wiederholung klären.; 503: Setup oder benötigte Provider-/Einladungskonfiguration fehlt.

Berechtigung: Kochbuch-Owner/Editor/Viewer.

Wiederholung: Lesend und ohne fachliche Änderung wiederholbar; der gelesene Zustand kann inzwischen neuer sein.

Gleichzeitige Änderung: Kein Schreibzugriff. Kein über mehrere Requests fixierter Snapshot.

Pagination: Nicht anwendbar (Einzelressource oder Schreibantwort).

**Beispiel/Test:** Block `get_api_cookbooks_cookbookId_recipes_id_image` in requests.http; api_contract_smoke.py.

### `PUT /api/cookbooks/{cookbookId}/recipes/{id}/image`

**Erfolg:** 200.

**Wichtigste Fehler:** 400: Ungültige Eingabe, JSON oder Version; keine fachliche Änderung.; 401: Aktive Anmeldung fehlt oder Sitzung ist ungültig.; 403: Rolle/Aktion nicht erlaubt oder X-RecipeAtlas: 1 fehlt.; 404: Ressource fehlt oder ist für dieses Konto nicht zugänglich.; 412: If-Match stimmt nicht mit der aktuellen Version überein; keine Änderung.; 413: Bild über 5 MiB oder Request über dem Serverlimit.; 415: Bildsignatur wird nicht unterstützt; JPEG, PNG oder WebP verwenden.; 428: Erforderliche Version fehlt; zuerst aktuellen Stand lesen.; 500: Unerwarteter Serverfehler; Ausgang einer Schreibanfrage vor Wiederholung klären.; 503: Setup oder benötigte Provider-/Einladungskonfiguration fehlt.

Berechtigung: Kochbuch-Owner oder Editor; Viewer erhält 403, Nichtmitglied 404.

Wiederholung: Keine Antwortwiederholung. Nach erfolgreicher Änderung ist die alte Version verbraucht: dieselbe Anfrage scheitert mit 412; bei inzwischen gelöschter/unzugänglicher Ressource 404 bzw. fehlender Berechtigung 403. Keine zweite Wirkung.

Gleichzeitige Änderung: If-Match als einzelne stark zitierte Versions-UUID ist erforderlich: fehlend 428, fehlerhaft 400, veraltet 412. Versionsvergleich und Änderung erfolgen atomar. Zwei Änderungen derselben Version können nicht beide erfolgreich sein. Danach autorisiert neu lesen und bewusst entscheiden.

Pagination: Nicht anwendbar (Einzelressource oder Schreibantwort).

**Beispiel/Test:** Block `put_api_cookbooks_cookbookId_recipes_id_image` in requests.http; api_contract_smoke.py.

### `DELETE /api/cookbooks/{id}`

**Erfolg:** 204.

**Wichtigste Fehler:** 400: Ungültige Eingabe, JSON oder Version; keine fachliche Änderung.; 401: Aktive Anmeldung fehlt oder Sitzung ist ungültig.; 403: Rolle/Aktion nicht erlaubt oder X-RecipeAtlas: 1 fehlt.; 404: Ressource fehlt oder ist für dieses Konto nicht zugänglich.; 412: If-Match stimmt nicht mit der aktuellen Version überein; keine Änderung.; 428: Erforderliche Version fehlt; zuerst aktuellen Stand lesen.; 500: Unerwarteter Serverfehler; Ausgang einer Schreibanfrage vor Wiederholung klären.; 503: Setup oder benötigte Provider-/Einladungskonfiguration fehlt.

Berechtigung: Kochbuch-Owner.

Wiederholung: Keine Antwortwiederholung. Nach erfolgreicher Änderung ist die alte Version verbraucht: dieselbe Anfrage scheitert mit 412; bei inzwischen gelöschter/unzugänglicher Ressource 404 bzw. fehlender Berechtigung 403. Keine zweite Wirkung.

Gleichzeitige Änderung: If-Match als einzelne stark zitierte Versions-UUID ist erforderlich: fehlend 428, fehlerhaft 400, veraltet 412. Versionsvergleich und Änderung erfolgen atomar. Zwei Änderungen derselben Version können nicht beide erfolgreich sein. Danach autorisiert neu lesen und bewusst entscheiden.

Pagination: Nicht anwendbar (Einzelressource oder Schreibantwort).

**Beispiel/Test:** Block `delete_api_cookbooks_id` in requests.http; api_contract_smoke.py.

### `GET /api/cookbooks/{id}`

**Erfolg:** 200.

**Wichtigste Fehler:** 401: Aktive Anmeldung fehlt oder Sitzung ist ungültig.; 403: Rolle/Aktion nicht erlaubt oder X-RecipeAtlas: 1 fehlt.; 404: Ressource fehlt oder ist für dieses Konto nicht zugänglich.; 500: Unerwarteter Serverfehler; Ausgang einer Schreibanfrage vor Wiederholung klären.; 503: Setup oder benötigte Provider-/Einladungskonfiguration fehlt.

Berechtigung: Kochbuch-Owner/Editor/Viewer.

Wiederholung: Lesend und ohne fachliche Änderung wiederholbar; der gelesene Zustand kann inzwischen neuer sein.

Gleichzeitige Änderung: Kein Schreibzugriff. Kein über mehrere Requests fixierter Snapshot.

Pagination: Nicht anwendbar (Einzelressource oder Schreibantwort).

**Beispiel/Test:** Block `get_api_cookbooks_id` in requests.http; api_contract_smoke.py.

### `PUT /api/cookbooks/{id}`

**Erfolg:** 200.

**Wichtigste Fehler:** 400: Ungültige Eingabe, JSON oder Version; keine fachliche Änderung.; 401: Aktive Anmeldung fehlt oder Sitzung ist ungültig.; 403: Rolle/Aktion nicht erlaubt oder X-RecipeAtlas: 1 fehlt.; 404: Ressource fehlt oder ist für dieses Konto nicht zugänglich.; 409: Versions- oder Zustandskonflikt; code und aktuellen autorisierten Zustand prüfen.; 428: Erforderliche Version fehlt; zuerst aktuellen Stand lesen.; 500: Unerwarteter Serverfehler; Ausgang einer Schreibanfrage vor Wiederholung klären.; 503: Setup oder benötigte Provider-/Einladungskonfiguration fehlt.

Berechtigung: Kochbuch-Owner.

Wiederholung: Keine Antwortwiederholung. Nach erfolgreicher Änderung ist die alte Version verbraucht: dieselbe Anfrage scheitert mit 409; bei inzwischen gelöschter/unzugänglicher Ressource 404 bzw. fehlender Berechtigung 403. Keine zweite Wirkung.

Gleichzeitige Änderung: expectedVersion im JSON ist erforderlich: fehlend 428, fehlerhaft 400, veraltet 409. Versionsvergleich und Änderung erfolgen atomar. Zwei Änderungen derselben Version können nicht beide erfolgreich sein. Danach autorisiert neu lesen und bewusst entscheiden.

Pagination: Nicht anwendbar (Einzelressource oder Schreibantwort).

**Beispiel/Test:** Block `put_api_cookbooks_id` in requests.http; api_contract_smoke.py.

### `DELETE /api/cookbooks/{id}/image`

**Erfolg:** 200.

**Wichtigste Fehler:** 400: Ungültige Eingabe, JSON oder Version; keine fachliche Änderung.; 401: Aktive Anmeldung fehlt oder Sitzung ist ungültig.; 403: Rolle/Aktion nicht erlaubt oder X-RecipeAtlas: 1 fehlt.; 404: Ressource fehlt oder ist für dieses Konto nicht zugänglich.; 412: If-Match stimmt nicht mit der aktuellen Version überein; keine Änderung.; 428: Erforderliche Version fehlt; zuerst aktuellen Stand lesen.; 500: Unerwarteter Serverfehler; Ausgang einer Schreibanfrage vor Wiederholung klären.; 503: Setup oder benötigte Provider-/Einladungskonfiguration fehlt.

Berechtigung: Kochbuch-Owner.

Wiederholung: Keine Antwortwiederholung. Nach erfolgreicher Änderung ist die alte Version verbraucht: dieselbe Anfrage scheitert mit 412; bei inzwischen gelöschter/unzugänglicher Ressource 404 bzw. fehlender Berechtigung 403. Keine zweite Wirkung.

Gleichzeitige Änderung: If-Match als einzelne stark zitierte Versions-UUID ist erforderlich: fehlend 428, fehlerhaft 400, veraltet 412. Versionsvergleich und Änderung erfolgen atomar. Zwei Änderungen derselben Version können nicht beide erfolgreich sein. Danach autorisiert neu lesen und bewusst entscheiden.

Pagination: Nicht anwendbar (Einzelressource oder Schreibantwort).

**Beispiel/Test:** Block `delete_api_cookbooks_id_image` in requests.http; api_contract_smoke.py.

### `GET /api/cookbooks/{id}/image`

**Erfolg:** 200.

**Wichtigste Fehler:** 401: Aktive Anmeldung fehlt oder Sitzung ist ungültig.; 403: Rolle/Aktion nicht erlaubt oder X-RecipeAtlas: 1 fehlt.; 404: Ressource fehlt oder ist für dieses Konto nicht zugänglich.; 500: Unerwarteter Serverfehler; Ausgang einer Schreibanfrage vor Wiederholung klären.; 503: Setup oder benötigte Provider-/Einladungskonfiguration fehlt.

Berechtigung: Kochbuch-Owner/Editor/Viewer. Zusätzlich Empfänger einer offenen Einladung für die Covervorschau.

Wiederholung: Lesend und ohne fachliche Änderung wiederholbar; der gelesene Zustand kann inzwischen neuer sein.

Gleichzeitige Änderung: Kein Schreibzugriff. Kein über mehrere Requests fixierter Snapshot.

Pagination: Nicht anwendbar (Einzelressource oder Schreibantwort).

**Beispiel/Test:** Block `get_api_cookbooks_id_image` in requests.http; api_contract_smoke.py.

### `PUT /api/cookbooks/{id}/image`

**Erfolg:** 200.

**Wichtigste Fehler:** 400: Ungültige Eingabe, JSON oder Version; keine fachliche Änderung.; 401: Aktive Anmeldung fehlt oder Sitzung ist ungültig.; 403: Rolle/Aktion nicht erlaubt oder X-RecipeAtlas: 1 fehlt.; 404: Ressource fehlt oder ist für dieses Konto nicht zugänglich.; 412: If-Match stimmt nicht mit der aktuellen Version überein; keine Änderung.; 413: Bild über 5 MiB oder Request über dem Serverlimit.; 415: Bildsignatur wird nicht unterstützt; JPEG, PNG oder WebP verwenden.; 428: Erforderliche Version fehlt; zuerst aktuellen Stand lesen.; 500: Unerwarteter Serverfehler; Ausgang einer Schreibanfrage vor Wiederholung klären.; 503: Setup oder benötigte Provider-/Einladungskonfiguration fehlt.

Berechtigung: Kochbuch-Owner.

Wiederholung: Keine Antwortwiederholung. Nach erfolgreicher Änderung ist die alte Version verbraucht: dieselbe Anfrage scheitert mit 412; bei inzwischen gelöschter/unzugänglicher Ressource 404 bzw. fehlender Berechtigung 403. Keine zweite Wirkung.

Gleichzeitige Änderung: If-Match als einzelne stark zitierte Versions-UUID ist erforderlich: fehlend 428, fehlerhaft 400, veraltet 412. Versionsvergleich und Änderung erfolgen atomar. Zwei Änderungen derselben Version können nicht beide erfolgreich sein. Danach autorisiert neu lesen und bewusst entscheiden.

Pagination: Nicht anwendbar (Einzelressource oder Schreibantwort).

**Beispiel/Test:** Block `put_api_cookbooks_id_image` in requests.http; api_contract_smoke.py.

### `DELETE /api/cookbooks/{id}/invitations/{userId}`

**Erfolg:** 200.

**Wichtigste Fehler:** 400: Ungültige Eingabe, JSON oder Version; keine fachliche Änderung.; 401: Aktive Anmeldung fehlt oder Sitzung ist ungültig.; 403: Rolle/Aktion nicht erlaubt oder X-RecipeAtlas: 1 fehlt.; 404: Ressource fehlt oder ist für dieses Konto nicht zugänglich.; 412: If-Match stimmt nicht mit der aktuellen Version überein; keine Änderung.; 428: Erforderliche Version fehlt; zuerst aktuellen Stand lesen.; 500: Unerwarteter Serverfehler; Ausgang einer Schreibanfrage vor Wiederholung klären.; 503: Setup oder benötigte Provider-/Einladungskonfiguration fehlt.

Berechtigung: Kochbuch-Owner.

Wiederholung: Keine Antwortwiederholung. Nach erfolgreicher Änderung ist die alte Version verbraucht: dieselbe Anfrage scheitert mit 412; bei inzwischen gelöschter/unzugänglicher Ressource 404 bzw. fehlender Berechtigung 403. Keine zweite Wirkung.

Gleichzeitige Änderung: If-Match als einzelne stark zitierte Versions-UUID ist erforderlich: fehlend 428, fehlerhaft 400, veraltet 412. Versionsvergleich und Änderung erfolgen atomar. Zwei Änderungen derselben Version können nicht beide erfolgreich sein. Danach autorisiert neu lesen und bewusst entscheiden.

Pagination: Nicht anwendbar (Einzelressource oder Schreibantwort).

**Beispiel/Test:** Block `delete_api_cookbooks_id_invitations_userId` in requests.http; api_contract_smoke.py.

### `POST /api/cookbooks/{id}/leave`

**Erfolg:** 204.

**Wichtigste Fehler:** 400: Ungültige Eingabe, JSON oder Version; keine fachliche Änderung.; 401: Aktive Anmeldung fehlt oder Sitzung ist ungültig.; 403: Rolle/Aktion nicht erlaubt oder X-RecipeAtlas: 1 fehlt.; 404: Ressource fehlt oder ist für dieses Konto nicht zugänglich.; 409: Versions- oder Zustandskonflikt; code und aktuellen autorisierten Zustand prüfen.; 428: Erforderliche Version fehlt; zuerst aktuellen Stand lesen.; 500: Unerwarteter Serverfehler; Ausgang einer Schreibanfrage vor Wiederholung klären.; 503: Setup oder benötigte Provider-/Einladungskonfiguration fehlt.

Berechtigung: Owner für fremde Mitglieder; Nicht-Owner dürfen selbst austreten/sich entfernen. Owner darf nicht austreten.

Wiederholung: Keine Antwortwiederholung. Nach erfolgreicher Änderung ist die alte Version verbraucht: dieselbe Anfrage scheitert mit 409; bei inzwischen gelöschter/unzugänglicher Ressource 404 bzw. fehlender Berechtigung 403. Keine zweite Wirkung.

Gleichzeitige Änderung: expectedVersion im JSON ist erforderlich: fehlend 428, fehlerhaft 400, veraltet 409. Versionsvergleich und Änderung erfolgen atomar. Zwei Änderungen derselben Version können nicht beide erfolgreich sein. Danach autorisiert neu lesen und bewusst entscheiden.

Pagination: Nicht anwendbar (Einzelressource oder Schreibantwort).

**Beispiel/Test:** Block `post_api_cookbooks_id_leave` in requests.http; api_contract_smoke.py.

### `GET /api/cookbooks/{id}/members`

**Erfolg:** 200.

**Wichtigste Fehler:** 401: Aktive Anmeldung fehlt oder Sitzung ist ungültig.; 403: Rolle/Aktion nicht erlaubt oder X-RecipeAtlas: 1 fehlt.; 404: Ressource fehlt oder ist für dieses Konto nicht zugänglich.; 500: Unerwarteter Serverfehler; Ausgang einer Schreibanfrage vor Wiederholung klären.; 503: Setup oder benötigte Provider-/Einladungskonfiguration fehlt.

Berechtigung: Kochbuch-Owner.

Wiederholung: Lesend und ohne fachliche Änderung wiederholbar; der gelesene Zustand kann inzwischen neuer sein.

Gleichzeitige Änderung: Kein Schreibzugriff. Kein über mehrere Requests fixierter Snapshot.

Pagination: Derzeit vollständiges Array ohne Pagination. Grenze des Prototyps: für große Bestände nicht zugesagt; vor größerem Betrieb ist ein abgestimmter paginierter Vertrag erforderlich.

**Beispiel/Test:** Block `get_api_cookbooks_id_members` in requests.http; api_contract_smoke.py.

### `POST /api/cookbooks/{id}/members`

**Erfolg:** 200.

**Wichtigste Fehler:** 400: Ungültige Eingabe, JSON oder Version; keine fachliche Änderung.; 401: Aktive Anmeldung fehlt oder Sitzung ist ungültig.; 403: Rolle/Aktion nicht erlaubt oder X-RecipeAtlas: 1 fehlt.; 404: Ressource fehlt oder ist für dieses Konto nicht zugänglich.; 409: Versions- oder Zustandskonflikt; code und aktuellen autorisierten Zustand prüfen.; 428: Erforderliche Version fehlt; zuerst aktuellen Stand lesen.; 500: Unerwarteter Serverfehler; Ausgang einer Schreibanfrage vor Wiederholung klären.; 503: Setup oder benötigte Provider-/Einladungskonfiguration fehlt.

Berechtigung: Kochbuch-Owner.

Wiederholung: Keine Antwortwiederholung. Nach erfolgreicher Änderung ist die alte Version verbraucht: dieselbe Anfrage scheitert mit 409; bei inzwischen gelöschter/unzugänglicher Ressource 404 bzw. fehlender Berechtigung 403. Keine zweite Wirkung.

Gleichzeitige Änderung: expectedVersion im JSON ist erforderlich: fehlend 428, fehlerhaft 400, veraltet 409. Versionsvergleich und Änderung erfolgen atomar. Zwei Änderungen derselben Version können nicht beide erfolgreich sein. Danach autorisiert neu lesen und bewusst entscheiden.

Pagination: Nicht anwendbar (Einzelressource oder Schreibantwort).

**Beispiel/Test:** Block `post_api_cookbooks_id_members` in requests.http; api_contract_smoke.py.

### `DELETE /api/cookbooks/{id}/members/{userId}`

**Erfolg:** 200, 204.

**Wichtigste Fehler:** 400: Ungültige Eingabe, JSON oder Version; keine fachliche Änderung.; 401: Aktive Anmeldung fehlt oder Sitzung ist ungültig.; 403: Rolle/Aktion nicht erlaubt oder X-RecipeAtlas: 1 fehlt.; 404: Ressource fehlt oder ist für dieses Konto nicht zugänglich.; 412: If-Match stimmt nicht mit der aktuellen Version überein; keine Änderung.; 428: Erforderliche Version fehlt; zuerst aktuellen Stand lesen.; 500: Unerwarteter Serverfehler; Ausgang einer Schreibanfrage vor Wiederholung klären.; 503: Setup oder benötigte Provider-/Einladungskonfiguration fehlt.

Berechtigung: Owner für fremde Mitglieder; Nicht-Owner dürfen selbst austreten/sich entfernen. Owner darf nicht austreten.

Wiederholung: Keine Antwortwiederholung. Nach erfolgreicher Änderung ist die alte Version verbraucht: dieselbe Anfrage scheitert mit 412; bei inzwischen gelöschter/unzugänglicher Ressource 404 bzw. fehlender Berechtigung 403. Keine zweite Wirkung.

Gleichzeitige Änderung: If-Match als einzelne stark zitierte Versions-UUID ist erforderlich: fehlend 428, fehlerhaft 400, veraltet 412. Versionsvergleich und Änderung erfolgen atomar. Zwei Änderungen derselben Version können nicht beide erfolgreich sein. Danach autorisiert neu lesen und bewusst entscheiden.

Pagination: Nicht anwendbar (Einzelressource oder Schreibantwort).

**Beispiel/Test:** Block `delete_api_cookbooks_id_members_userId` in requests.http; api_contract_smoke.py.

### `PUT /api/cookbooks/{id}/members/{userId}`

**Erfolg:** 200.

**Wichtigste Fehler:** 400: Ungültige Eingabe, JSON oder Version; keine fachliche Änderung.; 401: Aktive Anmeldung fehlt oder Sitzung ist ungültig.; 403: Rolle/Aktion nicht erlaubt oder X-RecipeAtlas: 1 fehlt.; 404: Ressource fehlt oder ist für dieses Konto nicht zugänglich.; 409: Versions- oder Zustandskonflikt; code und aktuellen autorisierten Zustand prüfen.; 428: Erforderliche Version fehlt; zuerst aktuellen Stand lesen.; 500: Unerwarteter Serverfehler; Ausgang einer Schreibanfrage vor Wiederholung klären.; 503: Setup oder benötigte Provider-/Einladungskonfiguration fehlt.

Berechtigung: Kochbuch-Owner.

Wiederholung: Keine Antwortwiederholung. Nach erfolgreicher Änderung ist die alte Version verbraucht: dieselbe Anfrage scheitert mit 409; bei inzwischen gelöschter/unzugänglicher Ressource 404 bzw. fehlender Berechtigung 403. Keine zweite Wirkung.

Gleichzeitige Änderung: expectedVersion im JSON ist erforderlich: fehlend 428, fehlerhaft 400, veraltet 409. Versionsvergleich und Änderung erfolgen atomar. Zwei Änderungen derselben Version können nicht beide erfolgreich sein. Danach autorisiert neu lesen und bewusst entscheiden.

Pagination: Nicht anwendbar (Einzelressource oder Schreibantwort).

**Beispiel/Test:** Block `put_api_cookbooks_id_members_userId` in requests.http; api_contract_smoke.py.

### `POST /api/invitations/redeem`

**Erfolg:** 204.

**Wichtigste Fehler:** 400: Ungültige Eingabe, JSON oder Version; keine fachliche Änderung.; 403: Rolle/Aktion nicht erlaubt oder X-RecipeAtlas: 1 fehlt.; 429: Anfragelimit erreicht; später erneut versuchen.; 500: Unerwarteter Serverfehler; Ausgang einer Schreibanfrage vor Wiederholung klären.; 503: Setup oder benötigte Provider-/Einladungskonfiguration fehlt.

Berechtigung: Ohne Sitzung; bei Schreiben X-RecipeAtlas: 1. Login benötigt Zugangsdaten, Einladungsaufrufe den geheimen Einladungstoken.

Wiederholung: Ein Token wird einmal verbraucht. Erneute Einlösung: 400 invalid_invitation, kein zweites Konto.

Gleichzeitige Änderung: Einlösung und Kontoanlage in einer Transaktion; konkurrierende Einlösung desselben Tokens kann nicht zwei Konten erzeugen.

Pagination: Nicht anwendbar (Einzelressource oder Schreibantwort).

**Beispiel/Test:** Block `post_api_invitations_redeem` in requests.http; api_contract_smoke.py.

### `POST /api/invitations/validate`

**Erfolg:** 200.

**Wichtigste Fehler:** 400: Ungültige Eingabe, JSON oder Version; keine fachliche Änderung.; 403: Rolle/Aktion nicht erlaubt oder X-RecipeAtlas: 1 fehlt.; 429: Anfragelimit erreicht; später erneut versuchen.; 500: Unerwarteter Serverfehler; Ausgang einer Schreibanfrage vor Wiederholung klären.; 503: Setup oder benötigte Provider-/Einladungskonfiguration fehlt.

Berechtigung: Ohne Sitzung; bei Schreiben X-RecipeAtlas: 1. Login benötigt Zugangsdaten, Einladungsaufrufe den geheimen Einladungstoken.

Wiederholung: Lesender POST: derselbe Token ist wiederholt prüfbar; Status kann sich ändern.

Gleichzeitige Änderung: Keine Einlösung. Antwort Pending/Consumed/Revoked/Expired/Invalid ist nur der aktuelle Stand.

Pagination: Nicht anwendbar (Einzelressource oder Schreibantwort).

**Beispiel/Test:** Block `post_api_invitations_validate` in requests.http; api_contract_smoke.py.

### `POST /api/recipes/import`

**Erfolg:** 200.

**Wichtigste Fehler:** 400: Ungültige Eingabe, JSON oder Version; keine fachliche Änderung.; 401: Aktive Anmeldung fehlt oder Sitzung ist ungültig.; 403: Rolle/Aktion nicht erlaubt oder X-RecipeAtlas: 1 fehlt.; 422: Unprocessable Entity; 429: Anfragelimit erreicht; später erneut versuchen.; 500: Unerwarteter Serverfehler; Ausgang einer Schreibanfrage vor Wiederholung klären.; 502: Bad Gateway; 503: Setup oder benötigte Provider-/Einladungskonfiguration fehlt.; 504: Gateway Timeout

Berechtigung: Aktives Konto; nur eigene bzw. zugängliche Daten.

Wiederholung: Erzeugt nur einen Entwurf, speichert kein Rezept. Wiederholung kann Anbieter erneut aufrufen, Kosten verursachen und anderen Entwurf liefern.

Gleichzeitige Änderung: Unabhängige Entwürfe; keine Änderung gespeicherter Rezepte. Ohne Modellkonfiguration 503 ai_not_configured; externe Anbieter separat prüfen.

Pagination: Nicht anwendbar (Einzelressource oder Schreibantwort).

**Beispiel/Test:** Block `post_api_recipes_import` in requests.http; api_contract_smoke.py.

### `GET /api/shopping-list-invitations`

**Erfolg:** 200.

**Wichtigste Fehler:** 401: Aktive Anmeldung fehlt oder Sitzung ist ungültig.; 403: Rolle/Aktion nicht erlaubt oder X-RecipeAtlas: 1 fehlt.; 500: Unerwarteter Serverfehler; Ausgang einer Schreibanfrage vor Wiederholung klären.; 503: Setup oder benötigte Provider-/Einladungskonfiguration fehlt.

Berechtigung: Aktives Konto; nur eigene bzw. zugängliche Daten.

Wiederholung: Lesend und ohne fachliche Änderung wiederholbar; der gelesene Zustand kann inzwischen neuer sein.

Gleichzeitige Änderung: Kein Schreibzugriff. Kein über mehrere Requests fixierter Snapshot.

Pagination: Derzeit vollständiges Array ohne Pagination. Grenze des Prototyps: für große Bestände nicht zugesagt; vor größerem Betrieb ist ein abgestimmter paginierter Vertrag erforderlich.

**Beispiel/Test:** Block `get_api_shopping_list_invitations` in requests.http; api_contract_smoke.py.

### `GET /api/shopping-lists`

**Erfolg:** 200.

**Wichtigste Fehler:** 401: Aktive Anmeldung fehlt oder Sitzung ist ungültig.; 403: Rolle/Aktion nicht erlaubt oder X-RecipeAtlas: 1 fehlt.; 404: Ressource fehlt oder ist für dieses Konto nicht zugänglich.; 500: Unerwarteter Serverfehler; Ausgang einer Schreibanfrage vor Wiederholung klären.; 503: Setup oder benötigte Provider-/Einladungskonfiguration fehlt.

Berechtigung: Aktives Konto; bei bestehender Liste Owner oder Member.

Wiederholung: Lesend und ohne fachliche Änderung wiederholbar; der gelesene Zustand kann inzwischen neuer sein.

Gleichzeitige Änderung: Kein Schreibzugriff. Kein über mehrere Requests fixierter Snapshot.

Pagination: Derzeit vollständiges Array ohne Pagination. Grenze des Prototyps: für große Bestände nicht zugesagt; vor größerem Betrieb ist ein abgestimmter paginierter Vertrag erforderlich.

**Beispiel/Test:** Block `get_api_shopping_lists` in requests.http; api_contract_smoke.py.

### `POST /api/shopping-lists`

**Erfolg:** 200.

**Wichtigste Fehler:** 400: Ungültige Eingabe, JSON oder Version; keine fachliche Änderung.; 401: Aktive Anmeldung fehlt oder Sitzung ist ungültig.; 403: Rolle/Aktion nicht erlaubt oder X-RecipeAtlas: 1 fehlt.; 404: Ressource fehlt oder ist für dieses Konto nicht zugänglich.; 409: Versions- oder Zustandskonflikt; code und aktuellen autorisierten Zustand prüfen.; 500: Unerwarteter Serverfehler; Ausgang einer Schreibanfrage vor Wiederholung klären.; 503: Setup oder benötigte Provider-/Einladungskonfiguration fehlt.

Berechtigung: Aktives Konto; bei bestehender Liste Owner oder Member.

Wiederholung: Identische logische Aktion mit gleicher operationId (bei DELETE X-Operation-Id) und identischer Nutzlast wiederholen. Atomar gespeicherter Erfolgsbeleg verhindert doppelte Wirkung; abweichende Nutzlast unter gleicher ID ergibt 409 operation_id_reused. Aktuelle Berechtigung wird vor dem Beleg geprüft. Neue Aktion braucht neue UUID.

Gleichzeitige Änderung: Client liefert listId und operationId. Gleiche Anlage wird einmal wirksam; andere Aktion mit belegter Listen-ID ergibt 409, gelöschte ID 404.

Pagination: Nicht anwendbar (Einzelressource oder Schreibantwort).

**Beispiel/Test:** Block `post_api_shopping_lists` in requests.http; api_contract_smoke.py.

### `DELETE /api/shopping-lists/{listId}`

**Erfolg:** 204.

**Wichtigste Fehler:** 400: Ungültige Eingabe, JSON oder Version; keine fachliche Änderung.; 401: Aktive Anmeldung fehlt oder Sitzung ist ungültig.; 403: Rolle/Aktion nicht erlaubt oder X-RecipeAtlas: 1 fehlt.; 404: Ressource fehlt oder ist für dieses Konto nicht zugänglich.; 409: Versions- oder Zustandskonflikt; code und aktuellen autorisierten Zustand prüfen.; 412: If-Match stimmt nicht mit der aktuellen Version überein; keine Änderung.; 428: Erforderliche Version fehlt; zuerst aktuellen Stand lesen.; 500: Unerwarteter Serverfehler; Ausgang einer Schreibanfrage vor Wiederholung klären.; 503: Setup oder benötigte Provider-/Einladungskonfiguration fehlt.

Berechtigung: Listen-Owner.

Wiederholung: Nach erfolgreicher Gesamtlöschung liefert Wiederholung 404. Tombstone verhindert Neuanlage derselben Listen-ID. Kein Erfolgsbeleg bleibt nach Löschung erreichbar.

Gleichzeitige Änderung: If-Match als einzelne stark zitierte Versions-UUID ist erforderlich: fehlend 428, fehlerhaft 400, veraltet 412. Versionsvergleich und Änderung erfolgen atomar. Zwei Änderungen derselben Version können nicht beide erfolgreich sein. Danach autorisiert neu lesen und bewusst entscheiden.

Pagination: Nicht anwendbar (Einzelressource oder Schreibantwort).

**Beispiel/Test:** Block `delete_api_shopping_lists_listId` in requests.http; api_contract_smoke.py.

### `GET /api/shopping-lists/{listId}`

**Erfolg:** 200.

**Wichtigste Fehler:** 401: Aktive Anmeldung fehlt oder Sitzung ist ungültig.; 403: Rolle/Aktion nicht erlaubt oder X-RecipeAtlas: 1 fehlt.; 404: Ressource fehlt oder ist für dieses Konto nicht zugänglich.; 500: Unerwarteter Serverfehler; Ausgang einer Schreibanfrage vor Wiederholung klären.; 503: Setup oder benötigte Provider-/Einladungskonfiguration fehlt.

Berechtigung: Aktives Konto; bei bestehender Liste Owner oder Member.

Wiederholung: Lesend und ohne fachliche Änderung wiederholbar; der gelesene Zustand kann inzwischen neuer sein.

Gleichzeitige Änderung: Kein Schreibzugriff. Kein über mehrere Requests fixierter Snapshot.

Pagination: Vollständiger Listenstand; maximal 1000 aktive oder wiederherstellbare Artikel. Keine Pagination; Mitglieder/Einladungen ebenfalls vollständig.

**Beispiel/Test:** Block `get_api_shopping_lists_listId` in requests.http; api_contract_smoke.py.

### `PUT /api/shopping-lists/{listId}`

**Erfolg:** 200.

**Wichtigste Fehler:** 400: Ungültige Eingabe, JSON oder Version; keine fachliche Änderung.; 401: Aktive Anmeldung fehlt oder Sitzung ist ungültig.; 403: Rolle/Aktion nicht erlaubt oder X-RecipeAtlas: 1 fehlt.; 404: Ressource fehlt oder ist für dieses Konto nicht zugänglich.; 409: Versions- oder Zustandskonflikt; code und aktuellen autorisierten Zustand prüfen.; 428: Erforderliche Version fehlt; zuerst aktuellen Stand lesen.; 500: Unerwarteter Serverfehler; Ausgang einer Schreibanfrage vor Wiederholung klären.; 503: Setup oder benötigte Provider-/Einladungskonfiguration fehlt.

Berechtigung: Listen-Owner.

Wiederholung: Identische logische Aktion mit gleicher operationId (bei DELETE X-Operation-Id) und identischer Nutzlast wiederholen. Atomar gespeicherter Erfolgsbeleg verhindert doppelte Wirkung; abweichende Nutzlast unter gleicher ID ergibt 409 operation_id_reused. Aktuelle Berechtigung wird vor dem Beleg geprüft. Neue Aktion braucht neue UUID.

Gleichzeitige Änderung: expectedVersion im JSON ist erforderlich: fehlend 428, fehlerhaft 400, veraltet 409. Versionsvergleich und Änderung erfolgen atomar. Zwei Änderungen derselben Version können nicht beide erfolgreich sein. Danach autorisiert neu lesen und bewusst entscheiden.

Pagination: Nicht anwendbar (Einzelressource oder Schreibantwort).

**Beispiel/Test:** Block `put_api_shopping_lists_listId` in requests.http; api_contract_smoke.py.

### `POST /api/shopping-lists/{listId}/invitations`

**Erfolg:** 200.

**Wichtigste Fehler:** 400: Ungültige Eingabe, JSON oder Version; keine fachliche Änderung.; 401: Aktive Anmeldung fehlt oder Sitzung ist ungültig.; 403: Rolle/Aktion nicht erlaubt oder X-RecipeAtlas: 1 fehlt.; 404: Ressource fehlt oder ist für dieses Konto nicht zugänglich.; 409: Versions- oder Zustandskonflikt; code und aktuellen autorisierten Zustand prüfen.; 428: Erforderliche Version fehlt; zuerst aktuellen Stand lesen.; 500: Unerwarteter Serverfehler; Ausgang einer Schreibanfrage vor Wiederholung klären.; 503: Setup oder benötigte Provider-/Einladungskonfiguration fehlt.

Berechtigung: Listen-Owner.

Wiederholung: Identische logische Aktion mit gleicher operationId (bei DELETE X-Operation-Id) und identischer Nutzlast wiederholen. Atomar gespeicherter Erfolgsbeleg verhindert doppelte Wirkung; abweichende Nutzlast unter gleicher ID ergibt 409 operation_id_reused. Aktuelle Berechtigung wird vor dem Beleg geprüft. Neue Aktion braucht neue UUID.

Gleichzeitige Änderung: expectedVersion im JSON ist erforderlich: fehlend 428, fehlerhaft 400, veraltet 409. Versionsvergleich und Änderung erfolgen atomar. Zwei Änderungen derselben Version können nicht beide erfolgreich sein. Danach autorisiert neu lesen und bewusst entscheiden.

Pagination: Nicht anwendbar (Einzelressource oder Schreibantwort).

**Beispiel/Test:** Block `post_api_shopping_lists_listId_invitations` in requests.http; api_contract_smoke.py.

### `DELETE /api/shopping-lists/{listId}/invitations/{id}`

**Erfolg:** 200.

**Wichtigste Fehler:** 400: Ungültige Eingabe, JSON oder Version; keine fachliche Änderung.; 401: Aktive Anmeldung fehlt oder Sitzung ist ungültig.; 403: Rolle/Aktion nicht erlaubt oder X-RecipeAtlas: 1 fehlt.; 404: Ressource fehlt oder ist für dieses Konto nicht zugänglich.; 409: Versions- oder Zustandskonflikt; code und aktuellen autorisierten Zustand prüfen.; 412: If-Match stimmt nicht mit der aktuellen Version überein; keine Änderung.; 428: Erforderliche Version fehlt; zuerst aktuellen Stand lesen.; 500: Unerwarteter Serverfehler; Ausgang einer Schreibanfrage vor Wiederholung klären.; 503: Setup oder benötigte Provider-/Einladungskonfiguration fehlt.

Berechtigung: Listen-Owner.

Wiederholung: Identische logische Aktion mit gleicher operationId (bei DELETE X-Operation-Id) und identischer Nutzlast wiederholen. Atomar gespeicherter Erfolgsbeleg verhindert doppelte Wirkung; abweichende Nutzlast unter gleicher ID ergibt 409 operation_id_reused. Aktuelle Berechtigung wird vor dem Beleg geprüft. Neue Aktion braucht neue UUID.

Gleichzeitige Änderung: If-Match als einzelne stark zitierte Versions-UUID ist erforderlich: fehlend 428, fehlerhaft 400, veraltet 412. Versionsvergleich und Änderung erfolgen atomar. Zwei Änderungen derselben Version können nicht beide erfolgreich sein. Danach autorisiert neu lesen und bewusst entscheiden.

Pagination: Nicht anwendbar (Einzelressource oder Schreibantwort).

**Beispiel/Test:** Block `delete_api_shopping_lists_listId_invitations_id` in requests.http; api_contract_smoke.py.

### `POST /api/shopping-lists/{listId}/invitations/{id}/respond`

**Erfolg:** 200.

**Wichtigste Fehler:** 400: Ungültige Eingabe, JSON oder Version; keine fachliche Änderung.; 401: Aktive Anmeldung fehlt oder Sitzung ist ungültig.; 403: Rolle/Aktion nicht erlaubt oder X-RecipeAtlas: 1 fehlt.; 404: Ressource fehlt oder ist für dieses Konto nicht zugänglich.; 409: Versions- oder Zustandskonflikt; code und aktuellen autorisierten Zustand prüfen.; 428: Erforderliche Version fehlt; zuerst aktuellen Stand lesen.; 500: Unerwarteter Serverfehler; Ausgang einer Schreibanfrage vor Wiederholung klären.; 503: Setup oder benötigte Provider-/Einladungskonfiguration fehlt.

Berechtigung: Ausschließlich eingeladener Empfänger; Wiederholung nach Annahme nur mit noch bestehendem Zugriff.

Wiederholung: Identische logische Aktion mit gleicher operationId (bei DELETE X-Operation-Id) und identischer Nutzlast wiederholen. Atomar gespeicherter Erfolgsbeleg verhindert doppelte Wirkung; abweichende Nutzlast unter gleicher ID ergibt 409 operation_id_reused. Aktuelle Berechtigung wird vor dem Beleg geprüft. Neue Aktion braucht neue UUID. Nach eigenem Austritt, Ablehnung oder Rollen-/Eigentumsverlust kann die Wiederholung 403/404 ergeben; kein Beleg überbrückt entzogene Rechte.

Gleichzeitige Änderung: expectedVersion im JSON ist erforderlich: fehlend 428, fehlerhaft 400, veraltet 409. Versionsvergleich und Änderung erfolgen atomar. Zwei Änderungen derselben Version können nicht beide erfolgreich sein. Danach autorisiert neu lesen und bewusst entscheiden.

Pagination: Nicht anwendbar (Einzelressource oder Schreibantwort).

**Beispiel/Test:** Block `post_api_shopping_lists_listId_invitations_id_respond` in requests.http; api_contract_smoke.py.

### `POST /api/shopping-lists/{listId}/items`

**Erfolg:** 200.

**Wichtigste Fehler:** 400: Ungültige Eingabe, JSON oder Version; keine fachliche Änderung.; 401: Aktive Anmeldung fehlt oder Sitzung ist ungültig.; 403: Rolle/Aktion nicht erlaubt oder X-RecipeAtlas: 1 fehlt.; 404: Ressource fehlt oder ist für dieses Konto nicht zugänglich.; 409: Versions- oder Zustandskonflikt; code und aktuellen autorisierten Zustand prüfen.; 500: Unerwarteter Serverfehler; Ausgang einer Schreibanfrage vor Wiederholung klären.; 503: Setup oder benötigte Provider-/Einladungskonfiguration fehlt.

Berechtigung: Aktives Konto; bei bestehender Liste Owner oder Member.

Wiederholung: Identische logische Aktion mit gleicher operationId (bei DELETE X-Operation-Id) und identischer Nutzlast wiederholen. Atomar gespeicherter Erfolgsbeleg verhindert doppelte Wirkung; abweichende Nutzlast unter gleicher ID ergibt 409 operation_id_reused. Aktuelle Berechtigung wird vor dem Beleg geprüft. Neue Aktion braucht neue UUID.

Gleichzeitige Änderung: Client liefert neue Artikel-ID und operationId; keine Listen-Vorversion nötig. Parallele unabhängige Ergänzungen bleiben erhalten. Wiederverwendete Artikel-ID bzw. mehr als 1000 aktive/wiederherstellbare Artikel: 409.

Pagination: Nicht anwendbar (Einzelressource oder Schreibantwort).

**Beispiel/Test:** Block `post_api_shopping_lists_listId_items` in requests.http; api_contract_smoke.py.

### `DELETE /api/shopping-lists/{listId}/items/{id}`

**Erfolg:** 200.

**Wichtigste Fehler:** 400: Ungültige Eingabe, JSON oder Version; keine fachliche Änderung.; 401: Aktive Anmeldung fehlt oder Sitzung ist ungültig.; 403: Rolle/Aktion nicht erlaubt oder X-RecipeAtlas: 1 fehlt.; 404: Ressource fehlt oder ist für dieses Konto nicht zugänglich.; 409: Versions- oder Zustandskonflikt; code und aktuellen autorisierten Zustand prüfen.; 412: If-Match stimmt nicht mit der aktuellen Version überein; keine Änderung.; 428: Erforderliche Version fehlt; zuerst aktuellen Stand lesen.; 500: Unerwarteter Serverfehler; Ausgang einer Schreibanfrage vor Wiederholung klären.; 503: Setup oder benötigte Provider-/Einladungskonfiguration fehlt.

Berechtigung: Aktives Konto; bei bestehender Liste Owner oder Member.

Wiederholung: Identische logische Aktion mit gleicher operationId (bei DELETE X-Operation-Id) und identischer Nutzlast wiederholen. Atomar gespeicherter Erfolgsbeleg verhindert doppelte Wirkung; abweichende Nutzlast unter gleicher ID ergibt 409 operation_id_reused. Aktuelle Berechtigung wird vor dem Beleg geprüft. Neue Aktion braucht neue UUID.

Gleichzeitige Änderung: If-Match als einzelne stark zitierte Versions-UUID ist erforderlich: fehlend 428, fehlerhaft 400, veraltet 412. Versionsvergleich und Änderung erfolgen atomar. Zwei Änderungen derselben Version können nicht beide erfolgreich sein. Danach autorisiert neu lesen und bewusst entscheiden.

Pagination: Nicht anwendbar (Einzelressource oder Schreibantwort).

**Beispiel/Test:** Block `delete_api_shopping_lists_listId_items_id` in requests.http; api_contract_smoke.py.

### `PUT /api/shopping-lists/{listId}/items/{id}`

**Erfolg:** 200.

**Wichtigste Fehler:** 400: Ungültige Eingabe, JSON oder Version; keine fachliche Änderung.; 401: Aktive Anmeldung fehlt oder Sitzung ist ungültig.; 403: Rolle/Aktion nicht erlaubt oder X-RecipeAtlas: 1 fehlt.; 404: Ressource fehlt oder ist für dieses Konto nicht zugänglich.; 409: Versions- oder Zustandskonflikt; code und aktuellen autorisierten Zustand prüfen.; 428: Erforderliche Version fehlt; zuerst aktuellen Stand lesen.; 500: Unerwarteter Serverfehler; Ausgang einer Schreibanfrage vor Wiederholung klären.; 503: Setup oder benötigte Provider-/Einladungskonfiguration fehlt.

Berechtigung: Aktives Konto; bei bestehender Liste Owner oder Member.

Wiederholung: Identische logische Aktion mit gleicher operationId (bei DELETE X-Operation-Id) und identischer Nutzlast wiederholen. Atomar gespeicherter Erfolgsbeleg verhindert doppelte Wirkung; abweichende Nutzlast unter gleicher ID ergibt 409 operation_id_reused. Aktuelle Berechtigung wird vor dem Beleg geprüft. Neue Aktion braucht neue UUID.

Gleichzeitige Änderung: expectedVersion im JSON ist erforderlich: fehlend 428, fehlerhaft 400, veraltet 409. Versionsvergleich und Änderung erfolgen atomar. Zwei Änderungen derselben Version können nicht beide erfolgreich sein. Danach autorisiert neu lesen und bewusst entscheiden.

Pagination: Nicht anwendbar (Einzelressource oder Schreibantwort).

**Beispiel/Test:** Block `put_api_shopping_lists_listId_items_id` in requests.http; api_contract_smoke.py.

### `PUT /api/shopping-lists/{listId}/items/{id}/purchased`

**Erfolg:** 200.

**Wichtigste Fehler:** 400: Ungültige Eingabe, JSON oder Version; keine fachliche Änderung.; 401: Aktive Anmeldung fehlt oder Sitzung ist ungültig.; 403: Rolle/Aktion nicht erlaubt oder X-RecipeAtlas: 1 fehlt.; 404: Ressource fehlt oder ist für dieses Konto nicht zugänglich.; 409: Versions- oder Zustandskonflikt; code und aktuellen autorisierten Zustand prüfen.; 428: Erforderliche Version fehlt; zuerst aktuellen Stand lesen.; 500: Unerwarteter Serverfehler; Ausgang einer Schreibanfrage vor Wiederholung klären.; 503: Setup oder benötigte Provider-/Einladungskonfiguration fehlt.

Berechtigung: Aktives Konto; bei bestehender Liste Owner oder Member.

Wiederholung: Identische logische Aktion mit gleicher operationId (bei DELETE X-Operation-Id) und identischer Nutzlast wiederholen. Atomar gespeicherter Erfolgsbeleg verhindert doppelte Wirkung; abweichende Nutzlast unter gleicher ID ergibt 409 operation_id_reused. Aktuelle Berechtigung wird vor dem Beleg geprüft. Neue Aktion braucht neue UUID.

Gleichzeitige Änderung: expectedVersion im JSON ist erforderlich: fehlend 428, fehlerhaft 400, veraltet 409. Versionsvergleich und Änderung erfolgen atomar. Zwei Änderungen derselben Version können nicht beide erfolgreich sein. Danach autorisiert neu lesen und bewusst entscheiden.

Pagination: Nicht anwendbar (Einzelressource oder Schreibantwort).

**Beispiel/Test:** Block `put_api_shopping_lists_listId_items_id_purchased` in requests.http; api_contract_smoke.py.

### `DELETE /api/shopping-lists/{listId}/items/{id}/reservation`

**Erfolg:** 204.

**Wichtigste Fehler:** 400: Ungültige Eingabe, JSON oder Version; keine fachliche Änderung.; 401: Aktive Anmeldung fehlt oder Sitzung ist ungültig.; 403: Rolle/Aktion nicht erlaubt oder X-RecipeAtlas: 1 fehlt.; 404: Ressource fehlt oder ist für dieses Konto nicht zugänglich.; 409: Versions- oder Zustandskonflikt; code und aktuellen autorisierten Zustand prüfen.; 500: Unerwarteter Serverfehler; Ausgang einer Schreibanfrage vor Wiederholung klären.; 503: Setup oder benötigte Provider-/Einladungskonfiguration fehlt.

Berechtigung: Aktives Konto; bei bestehender Liste Owner oder Member.

Wiederholung: POST: gleicher Token bei noch gültiger eigener Reservierung liefert dieselbe Ablaufzeit, ohne Verlängerung. Abgelaufener/verwendeter Token oder fremde Reservierung: 409. DELETE: erneute Freigabe ergibt 409, keine zweite Wirkung.

Gleichzeitige Änderung: POST prüft expectedVersion des Artikels (428/400/409). Reservierung gilt 15 Sekunden; fremde Bearbeitung oder verlorene Reservierung ergibt 409. DELETE verlangt den eigenen gültigen Reservierungstoken.

Pagination: Nicht anwendbar (Einzelressource oder Schreibantwort).

**Beispiel/Test:** Block `delete_api_shopping_lists_listId_items_id_reservation` in requests.http; api_contract_smoke.py.

### `POST /api/shopping-lists/{listId}/items/{id}/reservation`

**Erfolg:** 200.

**Wichtigste Fehler:** 400: Ungültige Eingabe, JSON oder Version; keine fachliche Änderung.; 401: Aktive Anmeldung fehlt oder Sitzung ist ungültig.; 403: Rolle/Aktion nicht erlaubt oder X-RecipeAtlas: 1 fehlt.; 404: Ressource fehlt oder ist für dieses Konto nicht zugänglich.; 409: Versions- oder Zustandskonflikt; code und aktuellen autorisierten Zustand prüfen.; 428: Erforderliche Version fehlt; zuerst aktuellen Stand lesen.; 500: Unerwarteter Serverfehler; Ausgang einer Schreibanfrage vor Wiederholung klären.; 503: Setup oder benötigte Provider-/Einladungskonfiguration fehlt.

Berechtigung: Aktives Konto; bei bestehender Liste Owner oder Member.

Wiederholung: POST: gleicher Token bei noch gültiger eigener Reservierung liefert dieselbe Ablaufzeit, ohne Verlängerung. Abgelaufener/verwendeter Token oder fremde Reservierung: 409. DELETE: erneute Freigabe ergibt 409, keine zweite Wirkung.

Gleichzeitige Änderung: POST prüft expectedVersion des Artikels (428/400/409). Reservierung gilt 15 Sekunden; fremde Bearbeitung oder verlorene Reservierung ergibt 409. DELETE verlangt den eigenen gültigen Reservierungstoken.

Pagination: Nicht anwendbar (Einzelressource oder Schreibantwort).

**Beispiel/Test:** Block `post_api_shopping_lists_listId_items_id_reservation` in requests.http; api_contract_smoke.py.

### `POST /api/shopping-lists/{listId}/items/{id}/restore`

**Erfolg:** 200.

**Wichtigste Fehler:** 400: Ungültige Eingabe, JSON oder Version; keine fachliche Änderung.; 401: Aktive Anmeldung fehlt oder Sitzung ist ungültig.; 403: Rolle/Aktion nicht erlaubt oder X-RecipeAtlas: 1 fehlt.; 404: Ressource fehlt oder ist für dieses Konto nicht zugänglich.; 409: Versions- oder Zustandskonflikt; code und aktuellen autorisierten Zustand prüfen.; 500: Unerwarteter Serverfehler; Ausgang einer Schreibanfrage vor Wiederholung klären.; 503: Setup oder benötigte Provider-/Einladungskonfiguration fehlt.

Berechtigung: Aktives Konto; bei bestehender Liste Owner oder Member.

Wiederholung: Identische logische Aktion mit gleicher operationId (bei DELETE X-Operation-Id) und identischer Nutzlast wiederholen. Atomar gespeicherter Erfolgsbeleg verhindert doppelte Wirkung; abweichende Nutzlast unter gleicher ID ergibt 409 operation_id_reused. Aktuelle Berechtigung wird vor dem Beleg geprüft. Neue Aktion braucht neue UUID.

Gleichzeitige Änderung: Nur der löschende Nutzer, innerhalb von 5 Sekunden, mit deletionOperationId. Abgelaufene/ersetzte Löschung ergibt 409; keine spätere Änderung wird überschrieben.

Pagination: Nicht anwendbar (Einzelressource oder Schreibantwort).

**Beispiel/Test:** Block `post_api_shopping_lists_listId_items_id_restore` in requests.http; api_contract_smoke.py.

### `POST /api/shopping-lists/{listId}/leave`

**Erfolg:** 200.

**Wichtigste Fehler:** 400: Ungültige Eingabe, JSON oder Version; keine fachliche Änderung.; 401: Aktive Anmeldung fehlt oder Sitzung ist ungültig.; 403: Rolle/Aktion nicht erlaubt oder X-RecipeAtlas: 1 fehlt.; 404: Ressource fehlt oder ist für dieses Konto nicht zugänglich.; 409: Versions- oder Zustandskonflikt; code und aktuellen autorisierten Zustand prüfen.; 428: Erforderliche Version fehlt; zuerst aktuellen Stand lesen.; 500: Unerwarteter Serverfehler; Ausgang einer Schreibanfrage vor Wiederholung klären.; 503: Setup oder benötigte Provider-/Einladungskonfiguration fehlt.

Berechtigung: Owner für fremde Mitglieder; Member darf sich selbst entfernen/austreten. Owner muss vorher Eigentum übertragen.

Wiederholung: Identische logische Aktion mit gleicher operationId (bei DELETE X-Operation-Id) und identischer Nutzlast wiederholen. Atomar gespeicherter Erfolgsbeleg verhindert doppelte Wirkung; abweichende Nutzlast unter gleicher ID ergibt 409 operation_id_reused. Aktuelle Berechtigung wird vor dem Beleg geprüft. Neue Aktion braucht neue UUID. Nach eigenem Austritt, Ablehnung oder Rollen-/Eigentumsverlust kann die Wiederholung 403/404 ergeben; kein Beleg überbrückt entzogene Rechte.

Gleichzeitige Änderung: expectedVersion im JSON ist erforderlich: fehlend 428, fehlerhaft 400, veraltet 409. Versionsvergleich und Änderung erfolgen atomar. Zwei Änderungen derselben Version können nicht beide erfolgreich sein. Danach autorisiert neu lesen und bewusst entscheiden.

Pagination: Nicht anwendbar (Einzelressource oder Schreibantwort).

**Beispiel/Test:** Block `post_api_shopping_lists_listId_leave` in requests.http; api_contract_smoke.py.

### `DELETE /api/shopping-lists/{listId}/members/{userId}`

**Erfolg:** 200.

**Wichtigste Fehler:** 400: Ungültige Eingabe, JSON oder Version; keine fachliche Änderung.; 401: Aktive Anmeldung fehlt oder Sitzung ist ungültig.; 403: Rolle/Aktion nicht erlaubt oder X-RecipeAtlas: 1 fehlt.; 404: Ressource fehlt oder ist für dieses Konto nicht zugänglich.; 409: Versions- oder Zustandskonflikt; code und aktuellen autorisierten Zustand prüfen.; 412: If-Match stimmt nicht mit der aktuellen Version überein; keine Änderung.; 428: Erforderliche Version fehlt; zuerst aktuellen Stand lesen.; 500: Unerwarteter Serverfehler; Ausgang einer Schreibanfrage vor Wiederholung klären.; 503: Setup oder benötigte Provider-/Einladungskonfiguration fehlt.

Berechtigung: Owner für fremde Mitglieder; Member darf sich selbst entfernen/austreten. Owner muss vorher Eigentum übertragen.

Wiederholung: Identische logische Aktion mit gleicher operationId (bei DELETE X-Operation-Id) und identischer Nutzlast wiederholen. Atomar gespeicherter Erfolgsbeleg verhindert doppelte Wirkung; abweichende Nutzlast unter gleicher ID ergibt 409 operation_id_reused. Aktuelle Berechtigung wird vor dem Beleg geprüft. Neue Aktion braucht neue UUID. Nach eigenem Austritt, Ablehnung oder Rollen-/Eigentumsverlust kann die Wiederholung 403/404 ergeben; kein Beleg überbrückt entzogene Rechte.

Gleichzeitige Änderung: If-Match als einzelne stark zitierte Versions-UUID ist erforderlich: fehlend 428, fehlerhaft 400, veraltet 412. Versionsvergleich und Änderung erfolgen atomar. Zwei Änderungen derselben Version können nicht beide erfolgreich sein. Danach autorisiert neu lesen und bewusst entscheiden.

Pagination: Nicht anwendbar (Einzelressource oder Schreibantwort).

**Beispiel/Test:** Block `delete_api_shopping_lists_listId_members_userId` in requests.http; api_contract_smoke.py.

### `POST /api/shopping-lists/{listId}/transfer`

**Erfolg:** 200.

**Wichtigste Fehler:** 400: Ungültige Eingabe, JSON oder Version; keine fachliche Änderung.; 401: Aktive Anmeldung fehlt oder Sitzung ist ungültig.; 403: Rolle/Aktion nicht erlaubt oder X-RecipeAtlas: 1 fehlt.; 404: Ressource fehlt oder ist für dieses Konto nicht zugänglich.; 409: Versions- oder Zustandskonflikt; code und aktuellen autorisierten Zustand prüfen.; 428: Erforderliche Version fehlt; zuerst aktuellen Stand lesen.; 500: Unerwarteter Serverfehler; Ausgang einer Schreibanfrage vor Wiederholung klären.; 503: Setup oder benötigte Provider-/Einladungskonfiguration fehlt.

Berechtigung: Listen-Owner.

Wiederholung: Identische logische Aktion mit gleicher operationId (bei DELETE X-Operation-Id) und identischer Nutzlast wiederholen. Atomar gespeicherter Erfolgsbeleg verhindert doppelte Wirkung; abweichende Nutzlast unter gleicher ID ergibt 409 operation_id_reused. Aktuelle Berechtigung wird vor dem Beleg geprüft. Neue Aktion braucht neue UUID. Nach eigenem Austritt, Ablehnung oder Rollen-/Eigentumsverlust kann die Wiederholung 403/404 ergeben; kein Beleg überbrückt entzogene Rechte.

Gleichzeitige Änderung: expectedVersion im JSON ist erforderlich: fehlend 428, fehlerhaft 400, veraltet 409. Versionsvergleich und Änderung erfolgen atomar. Zwei Änderungen derselben Version können nicht beide erfolgreich sein. Danach autorisiert neu lesen und bewusst entscheiden.

Pagination: Nicht anwendbar (Einzelressource oder Schreibantwort).

**Beispiel/Test:** Block `post_api_shopping_lists_listId_transfer` in requests.http; api_contract_smoke.py.

### `GET /api/units`

**Erfolg:** 200.

**Wichtigste Fehler:** 401: Aktive Anmeldung fehlt oder Sitzung ist ungültig.; 403: Rolle/Aktion nicht erlaubt oder X-RecipeAtlas: 1 fehlt.; 500: Unerwarteter Serverfehler; Ausgang einer Schreibanfrage vor Wiederholung klären.; 503: Setup oder benötigte Provider-/Einladungskonfiguration fehlt.

Berechtigung: Aktives Konto; nur eigene bzw. zugängliche Daten.

Wiederholung: Lesend und ohne fachliche Änderung wiederholbar; der gelesene Zustand kann inzwischen neuer sein.

Gleichzeitige Änderung: Kein Schreibzugriff. Kein über mehrere Requests fixierter Snapshot.

Pagination: Kleine feste Einheitenliste vollständig; keine Pagination.

**Beispiel/Test:** Block `get_api_units` in requests.http; api_contract_smoke.py.

### `GET /health`

**Erfolg:** 200.

**Wichtigste Fehler:** 500: Unerwarteter Serverfehler; Ausgang einer Schreibanfrage vor Wiederholung klären.

Berechtigung: Öffentlich, auch vor abgeschlossenem Setup.

Wiederholung: Lesend und ohne fachliche Änderung wiederholbar; der gelesene Zustand kann inzwischen neuer sein.

Gleichzeitige Änderung: Kein Schreibzugriff. Kein über mehrere Requests fixierter Snapshot.

Pagination: Nicht anwendbar (Einzelressource oder Schreibantwort).

**Beispiel/Test:** Block `get_health` in requests.http; api_contract_smoke.py.

## Realtime und frühere Pfade

`/api/shopping-events` ist ein SignalR-Hub mit Transportaushandlung, keine zusätzliche CRUD-Operation. HTTP führt Änderungen aus; `Changed`/`AccessLost` invalidieren autorisiert. Keine Ereignis-Zustellgarantie; erneutes GET gleicht Verlust aus. Beispiel und automatisierter Protokolltest: `tests/shopping_events.mjs`. Stillgelegte ungebundene `/api/recipes/{id}`-Pfade bleiben 404 und werden nicht wiederverwendet.
