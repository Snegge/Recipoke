# Recipoke

Recipoke verwaltet private Rezepte, geteilte Kochbücher und unabhängige Einkaufslisten. ASP.NET Core 10, Identity und EF Core 10 bilden einen featureorientierten Monolithen mit eigener Domain-Assembly. SQLite dient der lokalen Entwicklung, PostgreSQL dem Cloud-Betrieb. Globale Kontoadministration gewährt keinen Zugriff auf fremde Inhalte.

## Einstieg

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

[OpenAPI-Datenstand](contracts/recipoke.openapi.json) und [API-Entwurf](docs/projekt/wiki/API-Entwurf.md) dokumentieren die Schnittstellen. `/openapi/v1.json` ist nur in Development verfügbar. Geschützte Aufrufe verwenden `Recipoke.Session`; schreibende Browseraufrufe zusätzlich `X-RecipeAtlas: 1`. API-Antworten sind `no-store`. JSON-Befehle nutzen `application/json`, Bild-Uploads rohe Binärdaten. Versionsregeln stehen im [Schreibvertrag](docs/shared-editing.md#mutationstabelle).

Rezept- und Bildrouten liegen unter `/api/cookbooks/{cookbookId}/recipes`; alte ungebundene Rezeptpfade sind stillgelegt. `/api/recipes/import` liefert ausschließlich einen Entwurf. Einkaufslisten haben eigene Mitgliedschaften und Operations-IDs; diese Wiederholungsregel gilt nicht für Rezept-POSTs.

## Prüfungen und Vertragssynchronisation

```sh
dotnet build --no-restore
dotnet run --no-build --project tests/Recipoke.Tests
python3 tests/integration.py
python3 tests/test_sqlite_cleanup.py
python3 tests/shopping_integration.py
python3 tests/test_contract_paths.py
dotnet ef migrations list --no-connect --no-build --context RecipeDb --project backend/RecipeAtlas.Api
dotnet ef migrations has-pending-model-changes --no-build --context RecipeDb --project backend/RecipeAtlas.Api
python3 scripts/export_openapi.py --check
python3 tests/check_shared_contracts.py ../RecipeAtlasFrontend
python3 scripts/sync_frontend_contracts.py ../RecipeAtlasFrontend --check
```

`dotnet test` ersetzt den eigenen Konsolenrunner nicht. Die Prüfungen verwenden synthetische, temporäre Daten. `test_sqlite_cleanup.py` führt Konten-, Profil- und Konkurrenztests einschließlich Verbindungsfreigabe aus. `--no-connect` ermittelt keinen angewendeten Migrationsstand. PostgreSQL-, Upgrade- und Browserprüfungen stehen in den jeweiligen Betriebsanleitungen.

Unter Windows gegebenenfalls `python` bzw. den installierten Interpreter und `npm.cmd` verwenden. `../RecipeAtlasFrontend` bezeichnet den tatsächlichen Checkout mit `package.json`. Bei beabsichtigten Vertragsänderungen `scripts/export_openapi.py` und `scripts/sync_frontend_contracts.py` ohne `--check` ausführen, beide Änderungen prüfen und die Vertragsprüfungen wiederholen. Mengenregeln und gemeinsame Testdaten stammen aus dem Backend.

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

## Lokaler Containerbetrieb

Eine API-Instanz, dauerhafter Datenträger und HTTPS über Caddy; SPA und API müssen dieselbe Origin verwenden:

```sh
cp .env.example .env
chmod 600 .env
# RECIPE_ATLAS_DOMAIN setzen, vorhandene Provider-Geheimnisse sicher übernehmen.
docker compose build
# Bei bestehender Installation vorher API stoppen und vollständiges Backup anlegen.
docker compose run --rm --no-deps api --bootstrap-admin
docker compose up -d
docker compose logs --tail=100 api caddy
```

Kein `down -v`: Es würde das Datenvolume entfernen. Der Backend-Caddyfile vermittelt API-Anfragen; die SPA-Bereitstellung beschreibt das Frontend-Repository. Für das gemeinsame Cloud-Image gilt der [Cloud-Ablauf](docs/cloud-deployment.md). Öffentliche Hülle und private API bleiben beim PWA-Caching getrennt ([ADR 016](docs/architecture/adr/016-installable-webapp.md)).

## Funktionsgrenzen

Nicht implementiert: Rezeptübernahme in Einkaufslisten, private Offline-Synchronisation, persistierte Kochsitzungen, Kochbuch-Eigentumsübertragung, Kontolöschung/-beförderung per API und Passwortreset per E-Mail. Einkaufslisten unterstützen dagegen bereits die Eigentumsübertragung. Live-Importanbieter und der konkrete Produktionsbetrieb benötigen eigene Prüfungen.
