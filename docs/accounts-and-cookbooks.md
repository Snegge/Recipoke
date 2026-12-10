# Konten und Kochbücher: Betrieb und Rechte

Identity-Konten ersetzen das frühere gemeinsame Passwort. Rezepte gehören genau einem Kochbuch; globale Administratoren verwalten Konten, erhalten aber keine fremden Inhaltsrechte. Entscheidungen: ADR [009](architecture/adr/009-identity-sessions.md) bis [013](architecture/adr/013-cookbook-consent-and-profiles.md).

## Neue Installation

Die [README](../README.md#einstieg) enthält Einrichtung und Start. `Accounts:PublicAppUrl` muss ausdrücklich auf die vertrauenswürdige Anwendungsadresse zeigen: HTTPS außer lokalem Loopback, keine Zugangsdaten, Query oder Fragmente. Einladungslinks werden daraus erzeugt, niemals aus dem Anfrage-Host.

Bootstrap fragt Benutzername, Anzeigename und Passwort (12–256 Zeichen) ab. Verdeckte Terminaleingabe oder geschütztes stdin mit drei Zeilen sind möglich; keine Passwörter in Argumenten, Dateien im Repository oder Shell-Historie. Es gibt keinen öffentlichen Setup-Endpunkt und keine Übernahme alter Owner-Hashes.

<a id="upgrade-an-existing-installation"></a>
## Bestehende Installation aktualisieren

Die folgenden Schritte betreffen das Upgrade einer **alten SQLite-Installation ohne individuelle Konten**. Die bisherige HTTPS-Konfiguration hei?t jetzt `compose.production.yaml`; einen bisher benutzten eigenen Compose-Projektnamen weiterhin mit `-p` angeben. F?r lokale Kurskonten stattdessen die Standarddatei ohne `-f` verwenden. PostgreSQL: [Cloud-Anleitung](cloud-deployment.md). Bereits eingerichtete Kontoinstallationen brauchen keinen erneuten Bootstrap.

1. Schreibzugriffe und API stoppen. Alte Backend-/Frontend-Versionen, Konfiguration, absolutes `DataDirectory`, Compose-Projekt und Volumes erfassen.
2. Gesamtes Datenverzeichnis einschließlich Journals/WAL und `keys/` sowie Konfiguration geschützt sichern. Keine einzelne laufende SQLite-Datei kopieren:

   ```sh
   mkdir -p backups
   docker compose -f compose.production.yaml stop api
   docker compose -f compose.production.yaml cp api:/app/data backups/pre-accounts-data
   chmod -R go-rwx backups
   ```

3. Passende neue Versionen bauen, alte Images behalten. `recipe_data:/app/data` und Projektnamen erhalten; kein `down -v`. `Accounts__PublicAppUrl` setzen. Provider-Geheimnisse sicher übernehmen, alte Passwort-Hash-Konfiguration erst nach Sicherung entfernen.
4. Migration und Bootstrap bei gestoppter API ausführen:

   ```sh
   docker compose -f compose.production.yaml build
   docker compose -f compose.production.yaml run --rm --no-deps api --bootstrap-admin
   ```

   Alternativ mit lokalem SDK und **tatsächlichem Bestandspfad**:

   ```sh
   dotnet ef database update --context RecipeDb --project backend/RecipeAtlas.Api --connection 'Data Source=/absolute/existing/data/recipes.db;Foreign Keys=True'
   dotnet run --no-build --project backend/RecipeAtlas.Api -- --bootstrap-admin
   ```

   CLI und API müssen dasselbe `DataDirectory` verwenden; die Design-Time-Datenbank ist kein Ziel für den Bestand.
5. `AccountsAndCookbooks` ordnet alte Rezepte einer deaktivierten, passwortlosen Übergangsidentität und deren Kochbuch zu. IDs, Mengen, Reihenfolge, Zeitstempel und Bildbytes bleiben erhalten. Bis zum `AccountSetups`-Marker antwortet `/api` mit 503; `/health` bleibt reine Prozessprüfung.
6. Bootstrap aktiviert diese Identität, setzt das Identity-Passwort, benennt das vorhandene Kochbuch `Personal cookbook` und schreibt den Setup-Marker atomar. Unterbrechung rollt zurück; Wiederholung nach Abschluss verändert keine Zugangsdaten.
7. Zusammengehörige Versionen mit `docker compose -f compose.production.yaml up -d` starten, neu anmelden und Rezeptanzahl, Mengen, Reihenfolgen sowie Bilder vergleichen. Alte `RecipeAtlas.Session`-Cookies sind ungültig. `/api/auth/me` und `/api/cookbooks` prüfen; Bildantworten nutzen nun kochbuchgebundene URLs.

### Schema prüfen

```sh
dotnet ef migrations list --no-connect --no-build --context RecipeDb --project backend/RecipeAtlas.Api
dotnet ef migrations has-pending-model-changes --no-build --context RecipeDb --project backend/RecipeAtlas.Api
```

Historische Schritte: `20261008161847_InitialCreate`, `20261010112715_StringIngredientQuantities`, `20261016082127_AccountsAndCookbooks`, `20261018100818_CookbookInvitationsAndProfiles`. `--no-connect` zeigt keinen angewendeten Datenbankstand. Am gestoppten Bestand/Backup prüfen: gültige Kochbuch-Fremdschlüssel, unveränderte Altanzahlen/Bildbytes, leeres `PRAGMA foreign_key_check` und Setup-Singleton. Keine Passwort-Hashes, Security Stamps oder Einladungshashes ausgeben.

### Wiederherstellung

`Down` verweigert den verlustbehafteten Schemarückbau. API stoppen, aktuellen Stand separat sichern, vollständiges Vor-Upgrade-Verzeichnis samt Konfiguration/Schlüsseln wiederherstellen und **beide** alten Anwendungsversionen bereitstellen. Spätere Inhalte fehlen in diesem Backup und müssen gesondert behandelt werden. Keine Datenbank löschen, um einen Start zu erzwingen.

<a id="administrator-recovery"></a>
## Administratorzugang wiederherstellen

Nur mit vertrauenswürdigem Serverzugriff und gestoppter API:

```sh
dotnet run --no-build --project backend/RecipeAtlas.Api -- --recover-admin
# Alternativ im Container mit denselben Volumes und derselben Konfiguration:
docker compose -f compose.production.yaml run --rm --no-deps api --recover-admin
```

Bestehenden Administrator und neues Passwort verdeckt eingeben. Recovery aktiviert das Konto, setzt Passwort und Sperrstatus zurück und widerruft frühere Sitzungen atomar. Sie legt keinen Administrator an und befördert keine normalen Konten. Danach API starten und neu anmelden.

## Berechtigungen und Sitzungen

| Aktion im Kochbuch | Owner | Editor | Viewer | Außenstehender / Administrator ohne Mitgliedschaft |
|---|---|---|---|---|
| Rezepte, Suche und Bilder lesen | Ja | Ja | Ja | Nein |
| Rezepte und Bilder ändern/löschen | Ja | Ja | Nein | Nein |
| Kochbuch und Mitglieder verwalten/löschen | Ja | Nein | Nein | Nein |
| Austreten | Nein | Ja | Ja | — |

Jedes aktive Konto darf ein eigenes Kochbuch erstellen. Nur globale Administratoren listen Konten, erstellen/widerrufen Kontoeinladungen und deaktivieren gewöhnliche Konten. `OwnerUserId` ist die einzige Eigentumsquelle; Mitgliedschaften enthalten nur `Editor`/`Viewer`. Keine Kochbuch-Eigentumsübertragung oder Kontobeförderung/-löschung per API.

`CookbookAccess` prüft jeden Rezept-, Bild- und Mitgliederzugriff, zusätzlich zum Kochbuchfilter der Abfrage. Ohne Sitzung: 401; außerhalb zugänglicher Ressourcen: 404; fehlende Fähigkeit innerhalb eines zugänglichen Kochbuchs: 403. API-Antworten sind `no-store`; bedingte Bildanfragen umgehen die Autorisierung nicht. Keine CORS-Freigabe; SameSite Strict und `X-RecipeAtlas: 1` schützen Schreibaufrufe.

Schreibtransaktion und aktuelle Rechteprüfung bilden eine Einheit ([Architektur](architecture/README.md#persistenz-und-transaktionen)). Deaktivierung erhält Inhalte und Mitgliederrechte, widerruft aber alte Sitzungen; Reaktivierung verlangt eine neue Anmeldung. Passwortwechsel erneuert nur die aufrufende Sitzung. Aktivität und Security Stamp werden bei jeder geschützten Anfrage geprüft.

Fünf fehlgeschlagene Logins sperren ein Konto 15 Minuten; zusätzlich gilt ein gemeinsames Budget von zehn Versuchen pro 15 Minuten. Einladungsprüfung/-einlösung teilen 30 Anfragen pro Minute. Diese prozesslokalen Grenzen werden beim Neustart zurückgesetzt und können andere Nutzer mitbetreffen.

## Einladungen, Profile und Bilder

Kontoeinladungen sind einmalig, standardmäßig 72 Stunden gültig (`Accounts:InvitationHours`: 1–720). Nur ihr Hash wird gespeichert; der Link ist nach Erstellung nicht abrufbar. Das Fragment wird clientseitig entfernt, der Token im POST-Body übertragen. Keine Body-Protokollierung oder Analysewerkzeuge in diesem Ablauf. Einlösung erzeugt ein gewöhnliches Konto und persönliches Kochbuch atomar; sie gewährt keine fremde Mitgliedschaft.

Kochbucheinladungen richten sich per normalisiertem Benutzernamen an bestehende aktive Konten. Erst Annahme erzeugt eine Mitgliedschaft. Die Eingangsabfrage liefert höchstens fünf offene Einträge und wird nach einer Antwort erneut gelesen. Owner können widerrufen; nach Ablehnung ist eine neue Einladung möglich. Erstellung eines Kochbuchs und initiale Einladungen sind atomar, Cover-Upload ist separat. Offene Einladungen erlauben nur die vorgesehene Vorschau samt Cover, keine Rezepte.

Profile unterstützen Anzeigename, eindeutige Kontakt-E-Mail und Avatar. E-Mail ist kein Loginmerkmal; Versand und Verifikation fehlen. Neue Kontoeinlösungen benötigen E-Mail, alte Konten und Bootstrap dürfen zunächst null behalten. Avatarzugriff: selbst, Kontoadministration, gemeinsame Mitgliedschaft oder konkrete Owner-/Einladungsbeziehung. Bilder bleiben begrenzte JPEG/PNG/WebP-Datenbankblobs mit Signaturprüfung.

Kochbuchlöschung entfernt Rezepte, Zutaten, Schritte, Bilder, Mitgliedschaften und Einladungen in einer Owner-geprüften Transaktion. Kein Papierkorb; clientseitige Bestätigung benennt den Verlustumfang. Versionen für Änderungen: [Schreibvertrag](shared-editing.md#mutationstabelle).

## Kontoinstallation um Profile und Zustimmung erweitern

Vollständiges Backup erstellen, Schreiben stoppen und zusammengehörige Versionen bereitstellen. SQLite wendet `20261018100818_CookbookInvitationsAndProfiles` beim Start an. Bestehende Sitzungen und akzeptierte Mitgliedschaften bleiben gültig; neue Profilfelder dürfen null sein. Kein erneuter Bootstrap. Neue Mitglieder-POSTs erzeugen offene Einladungen statt sofortigem Zugriff. PostgreSQL wird ausdrücklich nach der Cloud-Anleitung migriert.

<a id="two-user-demonstration"></a>
## Prüfung mit zwei Konten

Mit synthetischen Konten und getrennten Sitzungen prüfen:

1. Administrator erstellt Kontoeinladung; Einlösung erzeugt genau ein gewöhnliches Konto samt persönlichem Kochbuch. Keine private Sammlung anderer Konten ist lesbar.
2. Owner lädt als Viewer ein. Vor Annahme kein Rezeptzugriff, danach Lesen erlaubt und direkter Schreibaufruf 403.
3. Änderung zu Editor erlaubt Schreiben. Entzug/Herabstufung vor dem nächsten Speichern verhindert es; ein Importentwurf umgeht die erneute Rechteprüfung nicht.
4. Deaktivieren/reaktivieren verlangt neue Anmeldung. Passwortwechsel widerruft andere Sitzungen. Ein globaler Administrator kann ein fremdes privates Kochbuch nicht lesen.
5. Client ergänzend prüfen: lokale Entwürfe bei Rechteverlust kopierbar, private Zustände bei Kontowechsel verworfen; Netzwerkfehler sind keine bestätigten Erfolge.

Das sind Prüfschritte, keine neu ausgeführte Abnahme. Historische Ergebnisse: [Verification](verification/README.md).

## Prüfungen und Fehlerdiagnose

Regulär: Konsolenrunner, `accounts_integration.py`, `ui_support_integration.py` bzw. deren gemeinsamer Ressourcencheck `test_sqlite_cleanup.py`. Optionale echte Vorversions-Upgrades:

```sh
python3 tests/upgrade_compatibility.py /path/to/old-publish/Recipoke.Api.dll
python3 tests/ui_upgrade.py /path/to/pre-ui-publish/Recipoke.Api.dll
```

Vollständige historische Publish-Verzeichnisse erforderlich; ausschließlich temporäre synthetische Daten. Der Frontend-Browserrunner `node tests/browser-accounts-smoke.mjs BACKEND CHROMIUM` ergänzt Rollen-/Sitzungsabläufe bei 320/390/1280 px. Er benötigt beide Checkouts, Node 24+, installierte Frontend-Abhängigkeiten, Chromium und gebautes Backend.

Bei 404 auf `/api/cookbook-invitations` nach einem Pull API **mit Build** neu starten. `--no-build` führt sonst die alte DLL aus, deren Mitglieder-POST gegebenenfalls noch sofort freigibt. Kein Rückfall auf diesen alten Vertrag. Ohne Sitzung liefert die aktuelle eingerichtete API 401, vor Bootstrap 503; angemeldet 200 mit Array. Bereits akzeptierte Mitgliedschaften werden durch das Update nicht rückwirkend entzogen.
