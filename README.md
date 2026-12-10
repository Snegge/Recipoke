# Recipoke

Recipoke verwaltet private Rezepte, geteilte Kochbücher und unabhängige Einkaufslisten. ASP.NET Core 10, Identity und EF Core 10 bilden einen featureorientierten Monolithen mit eigener Domain-Assembly. SQLite dient der lokalen Entwicklung, PostgreSQL dem Cloud-Betrieb. Globale Kontoadministration gewährt keinen Zugriff auf fremde Inhalte.

## Einstieg

**Lokal mit Docker:** Docker Desktop starten; dieses Repository und `RecipeAtlasFrontend` müssen nebeneinander liegen. Im Backend-Verzeichnis genügt:

```sh
docker compose up -d --build
```

Die Oberfläche läuft unter **http://localhost:4200**, das Backend unter `http://localhost:5080`. Ein separater npm-Start ist nicht nötig. Nur bei einer frischen Datenbank einmal ein Konto einrichten:

```sh
docker compose run --rm api --bootstrap-admin
```

Benutzername, Anzeigename und eigenes Passwort eingeben, danach in der Oberfläche anmelden. Spätere Starts: `docker compose up -d`; Stoppen: `docker compose down` (Daten bleiben erhalten, kein `-v`). Frühere Kursdaten im Volume `recipoke-classroom_coursework_data` werden weiterverwendet. Eine bestehende HTTPS-Installation verwendet jetzt ausdrücklich `compose.production.yaml` mit ihrem bisherigen Projektnamen; siehe [HTTPS-Containerbetrieb](#https-containerbetrieb).

**Alternativ ohne Docker:**

Voraussetzungen: .NET SDK 10.0.401 (bisheriger Prüfstand; kein `global.json` im Repository), Python 3 für Prüfungen. Befehle im Backend-Verzeichnis ausführen:

```sh
dotnet restore --locked-mode
dotnet tool restore
dotnet build --no-restore
dotnet user-secrets set 'Accounts:PublicAppUrl' 'http://localhost:4200' --project backend/RecipeAtlas.Api
dotnet run --no-build --project backend/RecipeAtlas.Api -- --bootstrap-admin
dotnet run --project backend/RecipeAtlas.Api --launch-profile http
```

Bootstrap fragt Benutzername, Anzeigename und Passwort verdeckt ab und beendet sich danach. Passwörter haben 12–256 Zeichen; keine Standardzugänge oder öffentliche Registrierung. Ein abgeschlossenes Setup wird nicht wiederholt. Wiederherstellung: [Administratorzugang](docs/accounts-and-cookbooks.md#administrator-recovery).

`http://localhost:5080/health` prüft den laufenden Prozess. Bis zum abgeschlossenen Setup antwortet `/api` mit 503. Das passende Frontend läuft mit `npm ci` und `npm start` unter `http://localhost:4200`; sein Proxy leitet `/api` an Port 5080 weiter. Eine Cloud-Aktivierungsdatei wie `/workspace/.setup/env.sh` ist lokal nicht erforderlich.

**Bestehende Installation:** Vor dem Start Schreibzugriffe stoppen und Daten, Schlüssel und Konfiguration sichern. SQLite wendet ausstehende Migrationen beim Start an; PostgreSQL verlangt einen ausdrücklichen Migrationsschritt. Siehe [Konten-/Kochbuch-Upgrade](docs/accounts-and-cookbooks.md#upgrade-an-existing-installation) und [Cloud-Betrieb](docs/cloud-deployment.md).

## Dokumentation

| Thema | Maßgebliche Unterlage |
|---|---|
| Komponenten, Abhängigkeiten, Erweiterungspunkte | [Architektur und ADRs](docs/architecture/README.md) |
| Anmeldung, Einladungen, Rollen, Bootstrap und Upgrade | [Konten und Kochbücher](docs/accounts-and-cookbooks.md) |
| Versionen, Konflikte und getrennte Bildspeicherung | [Gemeinsames Bearbeiten](docs/shared-editing.md) |
| Einkaufslisten, Reservierungen und wiederholbare Aktionen | [Gemeinsame Einkaufslisten](docs/shared-shopping-lists.md) |
| Mengenstrings und Einheiten | [Mengenregeln](docs/quantity-strings.md) |
| Website-, Social- und Textimport | [Importanleitung](docs/social-description-import.md) |
| Render-/Neon-Prototyp, Sicherung und Wiederherstellung | [Cloud-Betrieb](docs/cloud-deployment.md) |
| Vision, Backlog, User Stories, API-Entwurf und Wireframes | [Projektunterlagen](docs/projekt/README.md) |
| Ausgeführte Prüfungen und verbleibende Grenzen | [Prüfnachweise](docs/verification/README.md) |
| GitLab-Übertragung und ID-Zuordnung | [Migrationsbericht](docs/migration/README.md) |

## API und Verträge

Der verbindliche Vertrag liegt in [docs/api/openapi.yaml](docs/api/openapi.yaml). Änderungen werden dort gepflegt; der [API-Entwurf](docs/projekt/wiki/API-Entwurf.md) bleibt als überarbeiteter Wiki-Zwischenstand erhalten. Der [vorherige Live-Wiki-Stand](docs/api/history/API-Entwurf-2026-12-10.md) wurde vor der Änderung gesichert. `/openapi/v1.json` ist nur in Development verfügbar und dient dem Abgleich der Implementierung, nicht als Ersatz für den gepflegten Vertrag. Geschützte Aufrufe verwenden `Recipoke.Session`; schreibende Browseraufrufe zusätzlich `X-RecipeAtlas: 1`. API-Antworten sind `no-store`. JSON-Befehle nutzen `application/json`, Bild-Uploads rohe Binärdaten. Versionsregeln stehen im [Schreibvertrag](docs/shared-editing.md#mutationstabelle).

Rezept- und Bildrouten liegen unter `/api/cookbooks/{cookbookId}/recipes`; alte ungebundene Rezeptpfade sind stillgelegt. `/api/recipes/import` liefert ausschließlich einen Entwurf. Einkaufslisten haben eigene Mitgliedschaften und Operations-IDs; diese Wiederholungsregel gilt nicht für Rezept-POSTs.

## Prüfungen und Vertragssynchronisation

```sh
python3 -m pip install -r tools/requirements-api.txt
dotnet build --no-restore
dotnet run --no-build --project tests/Recipoke.Tests
python3 tests/integration.py
python3 tests/test_sqlite_cleanup.py
python3 tests/shopping_integration.py
python3 tests/test_contract_paths.py
dotnet ef migrations list --no-connect --no-build --context RecipeDb --project backend/RecipeAtlas.Api
dotnet ef migrations has-pending-model-changes --no-build --context RecipeDb --project backend/RecipeAtlas.Api
python3 scripts/export_openapi.py --check
python3 scripts/api_contract.py
python3 tests/api_contract_smoke.py
python3 scripts/render_api_docs.py --check
python3 tests/check_shared_contracts.py ../RecipeAtlasFrontend
python3 scripts/sync_frontend_contracts.py ../RecipeAtlasFrontend --check
```

`dotnet test` ersetzt den eigenen Konsolenrunner nicht. Die Prüfungen verwenden synthetische, temporäre Daten. `test_sqlite_cleanup.py` führt Konten-, Profil- und Konkurrenztests einschließlich Verbindungsfreigabe aus. `--no-connect` ermittelt keinen angewendeten Migrationsstand. PostgreSQL-, Upgrade- und Browserprüfungen stehen in den jeweiligen Betriebsanleitungen.

Unter Windows gegebenenfalls `python` bzw. den installierten Interpreter und `npm.cmd` verwenden. `../RecipeAtlasFrontend` bezeichnet den tatsächlichen Checkout mit `package.json`. Bei beabsichtigten Vertragsänderungen zuerst `docs/api/openapi.yaml` bearbeiten, dann `scripts/export_openapi.py --check` ausführen. Dieser Vergleich überschreibt den Vertrag nicht. `scripts/sync_frontend_contracts.py ../RecipeAtlasFrontend` erzeugt die JSON-Kopie für bestehende Frontend-Werkzeuge; dort nicht separat editieren. Beide Änderungen prüfen und Vertragsprüfungen wiederholen. `scripts/render_api_docs.py` aktualisiert Beispiele und den lokalen Wiki-Zwischenstand nur bei bewusstem Dokumentationsupdate; Veröffentlichung separat. Mengenregeln und gemeinsame Testdaten stammen aus dem Backend.

## API-Abgabe und Prüfbarkeit

Die Standard-Konfiguration `compose.yaml` startet Backend und Oberfläche ohne Domain oder HTTPS-Zertifikat, nur lokal erreichbar. Voraussetzungen: Docker mit laufendem Linux-Daemon und Compose v2 sowie der benachbarte Frontend-Checkout; für automatisierte Prüfungen zusätzlich Python 3.10+ und die oben genannten Prüfabhängigkeiten. Im Repository-Hauptverzeichnis:

```sh
docker compose up -d --build
docker compose run --rm api --bootstrap-admin
# Interaktiv course-admin, Anzeigename und eigenes Passwort (mindestens 12 Zeichen) eingeben.
curl http://localhost:5080/health
# Erwartet: HTTP 200 und {"status":"ok"}
```

Die API läuft unter `http://localhost:5080`, die Oberfläche unter `http://localhost:4200`. Das eigene Volume `coursework_data` enthält nur die lokalen Kursdaten. Die zusätzliche `compose.classroom.yaml` bleibt als reine Backend-Prüfumgebung ohne Frontend-Checkout erhalten. Für einen belegten Container-Test aller HTTP-Operationen mit zufälligen Kontozugangsdaten und eigenem temporärem Compose-Projekt:

```sh
python3 scripts/verify_compose.py
```

Der Runner baut das Image, führt Bootstrap und `docker compose up` aus, prüft alle 61 dokumentierten HTTP-Operationen und entfernt anschließend nur sein eigens erzeugtes Testprojekt samt Testvolume. Er benötigt keine lokale .NET-Installation. `tests/api_contract_smoke.py` prüft alternativ ein lokal gebautes Backend mit temporärer SQLite-Datenbank. [Beispielanfragen](docs/api/requests.http) liegen für jede Operation vor; Platzhalter für Cookie, IDs und Versionen aus vorherigen Antworten übernehmen. Ein gültiges [Beispielbild](docs/api/example.png) liegt bei. Die [Endpunktmatrix](docs/api/endpoint-checks.md) ordnet jede Operation ihrem Beispiel und HTTP-Test zu. Schemafehler und nicht auflösbare Verweise prüft `scripts/api_contract.py` mit openapi-spec-validator; Redocly ist optional.

| Vertragszusage | Umsetzung / Nachweis / Grenze |
|---|---|
| Lesen und Schreiben der Kern-Stories; Erfolgscodes und Antwortinhalt | Implementiert; jede dokumentierte HTTP-Operation wird im vollständigen Smoke-Test erfasst, sonst schlägt er fehl. JSON-Schemas, fachliche Werte, Bildbytes und leere 204-Antworten werden geprüft. |
| Einheitliches Fehlerformat | Problem Details mit `application/problem+json`; Status und Titel werden geprüft. `code` ist bei Anwendungsfehlern optional, `errors` bei Feldvalidierung. |
| Berechtigungen | Aktive Konten, Kochbuch- und Shopping-Mitgliedschaften; keine fremden Inhalte allein durch Administratorrolle. Vertiefende Rechteprüfungen: `tests/accounts_integration.py`, `tests/shopping_integration.py`. |
| Rezept-/Kochbuch-Konfliktschutz | `expectedVersion` bzw. starkes `If-Match`; fehlend 428, fehlerhaft 400, veraltet 409/412. `tests/concurrency_integration.py` prüft auch tatsächlich gleichzeitige Anfragen. |
| Verlorene Rezept-PUT-Antwort | Erster PUT 200, identische Wiederholung mit alter Version 409, kein zweiter Schreibeffekt; anschließend GET zur Klärung. Kein Wiedergeben der ursprünglichen Erfolgsantwort. |
| Rezept-/Kochbuch-/Kontoeinladungs-Anlage | Kein Idempotenzschlüssel; erneuter POST kann weitere Ressourcen erzeugen. Das ist eine explizite Vertragsgrenze, keine Exactly-once-Zusage. |
| Shopping-Wiederholung | Operations-ID und atomarer Erfolgsbeleg; neue Nutzlast mit gleicher ID 409. Nach Entzug von Rechten bzw. Gesamtlöschung kann Wiederholung 403/404 ergeben. |
| Pagination | Rezeptlisten: page/pageSize/search, stabile Sortierung innerhalb eines Leseaufrufs. Kein Snapshot über mehrere Seiten. Andere Übersichtslisten noch ohne Pagination; Kochbucheinladungen als Fünfer-Warteschlange, Shopping-Liste auf 1000 Artikel begrenzt. Ausbau für große Bestände offen. |
| Neue optionale Antwortfelder | Vertrag verlangt tolerante Clients; eingefrorene Lesefeld-Fixture und Frontend-Service-Test prüfen ein zusätzliches Feld. Ein historisches App-Binary wird dabei nicht ausgeführt. Änderungen/Entfernung bestehender Felder sind davon nicht gedeckt. |
| Profile und Kontostatus | Keine öffentliche Versionsvorbedingung; bei paralleler Profilbearbeitung letzte gespeicherte Änderung maßgeblich. |
| Import | Lokal deterministischer 503-Problem-Details-Test bei fehlendem Modell; erfolgreicher Live-Import und externe Anbieter nicht Teil dieses Nachweises. |
| SignalR | Separater Transport statt weiterer CRUD-Route. `node tests/shopping_events.mjs ../RecipeAtlasFrontend` prüft autorisierte Ereignisse; keine Zustell-/Offline-Garantie. |
| Containerstart | Reproduzierbar mit obigen Compose-Befehlen; datierter Ausführungsnachweis unter [API-Vertragsprüfung](docs/verification/api-contract-coursework.md). |

Die drei als Issues veröffentlichten Prüffälle und die Wiki-Sicherung sind im [Veröffentlichungsnachweis](docs/api/publication.json) verlinkt; ihre vollständigen Beschreibungen liegen zusätzlich unter [docs/api/issues](docs/api/issues).

## Persistenz, Kompatibilität und Upgrade

Standardpfad: `backend/RecipeAtlas.Api/data/`, darin `recipes.db` und `keys/`; `DataDirectory` kann ihn ersetzen. Bilder liegen in der Datenbank. Bestehende Verzeichnisse, Compose-Projektnamen und Volumes beibehalten.

| Bezeichner | Bedeutung |
|---|---|
| `Recipoke.slnx`, `Recipoke.Api`, `Recipoke.Domain`, `tests/Recipoke.Tests` | Aktuelle Projektbezeichnungen |
| `backend/RecipeAtlas.Api`, Repository-Namen | Bestehender Content Root und Checkout-Konventionen |
| `RecipeAtlas`, `RecipeAtlas.LocalDevelopment` | Data-Protection-Anwendungsname und User-Secrets-ID |
| `DataDirectory`, `recipes.db`, `recipe_data`, `/app/data` | Bestehende Speicherorte |
| `RecipeText`, `SocialImport`, `RECIPE_ATLAS_DOMAIN` | Weiter gültige Konfiguration |
| `Owner:PasswordHash`, `Owner__PasswordHash`, `RECIPE_ATLAS_PASSWORD_HASH` | Veraltet und ignoriert; keine Übernahme als Identity-Passwort |
| `RecipeAtlas.Session` | Altes, absichtlich ungültiges Cookie |
| `Recipoke.Session` | Identity-Cookie: HttpOnly, SameSite Strict, Secure in Production, Pfad `/api`, 14 Tage ohne Verlängerung |
| `RECIPOKE_DOTNET`, `RECIPE_ATLAS_DOTNET` | Interpreterwahl der Integrationstests; erster Wert hat Vorrang, keine Serverkonfiguration |

<a id="lokaler-containerbetrieb"></a>
## HTTPS-Containerbetrieb

Die bisherige HTTPS-Konfiguration liegt in `compose.production.yaml`. Sie verwendet weiterhin `recipe_data` und standardmäßig den ursprünglichen Projektnamen `recipeatlas`; bei einer Installation mit eigenem `-p` diesen Namen ausdrücklich beibehalten. Eine API-Instanz, dauerhafter Datenträger und HTTPS über Caddy; SPA und API müssen dieselbe Origin verwenden:

```sh
cp .env.example .env
chmod 600 .env
# RECIPE_ATLAS_DOMAIN setzen, vorhandene Provider-Geheimnisse sicher übernehmen.
docker compose -f compose.production.yaml build
# Bei bestehender Installation vorher API stoppen und vollständiges Backup anlegen.
docker compose -f compose.production.yaml run --rm --no-deps api --bootstrap-admin
docker compose -f compose.production.yaml up -d
docker compose -f compose.production.yaml logs --tail=100 api caddy
```

Kein `down -v`: Es würde das Datenvolume entfernen. Der Backend-Caddyfile vermittelt API-Anfragen; die SPA-Bereitstellung beschreibt das Frontend-Repository. Für das gemeinsame Cloud-Image gilt der [Cloud-Ablauf](docs/cloud-deployment.md). Öffentliche Hülle und private API bleiben beim PWA-Caching getrennt ([ADR 016](docs/architecture/adr/016-installable-webapp.md)).

## Funktionsgrenzen

Nicht implementiert: Rezeptübernahme in Einkaufslisten, private Offline-Synchronisation, persistierte Kochsitzungen, Kochbuch-Eigentumsübertragung, Kontolöschung/-beförderung per API und Passwortreset per E-Mail. Einkaufslisten unterstützen dagegen bereits die Eigentumsübertragung. Live-Importanbieter und der konkrete Produktionsbetrieb benötigen eigene Prüfungen.
