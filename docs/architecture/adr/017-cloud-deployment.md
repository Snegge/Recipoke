# ADR 017: PostgreSQL und gemeinsames Render-Image

Status: für den Prototyp angenommen. SQLite bleibt lokaler Standard; Neon hält Daten und Data-Protection-Schlüssel dauerhaft, da Render Free lokale Dateien verliert. Keine neue Domain-Abhängigkeit oder Authentifizierung.

## Persistenz und Transaktionen

`Database:Provider` wählt `Sqlite` oder `PostgreSql`; Render ohne PostgreSQL-Konfiguration bricht ab. `PostgresRecipeDb` übernimmt das gemeinsame Modell, ergänzt Keyring und PostgreSQL-Constraints sowie eigene Migrationen/Snapshot. SQLite-Historie bleibt unverändert. Bestehende long-Zeitkonverter nutzen bigint, Rezeptzeiten/Identity-Sperrzeit timestamptz, Bilder bytea, IDs uuid, Mengen Strings. Die reservierte Setup-Identität startet inaktiv.

`WriteTransaction` verwendet PostgreSQL-`Read Committed` mit transaktionsgebundener Advisory Lock **vor** fachlichen Abfragen und 15 Sekunden Sperrzeitlimit. Rechte, Versionen, Kinder und Operationsbeleg werden dadurch wie beim einzelnen SQLite-Schreiber geordnet. Identische Wiederholung sieht nach Sperrerwerb den gespeicherten Beleg; kein transparenter Retry oder doppeltes Ereignis. Der globale Lock begrenzt Durchsatz. Lesesnapshots verwenden `Repeatable Read`.

Transaktionslocks sind mit Neons Transaction-Pooler vereinbar; Administration/Migration nutzt direkte Verbindung und EF/Npgsql-Migrationssperre. SQLite migriert beim Start. PostgreSQL verlangt `--migrate`; Start prüft begrenzt auf ausstehendes Schema und bricht sonst ab. `--migration-status` liest nur. Migration vor Deployment, nicht im Build oder Render-Start; kein bezahlter Pre-Deploy-Schritt nötig.

## Schlüssel und Auslieferung

Data Protection behält ApplicationName `RecipeAtlas`. EF-Keyprovider schreibt nach PostgreSQL; `ProtectKeysWithCertificate` verschlüsselt mit X.509. Zertifikat/Passwort ausschließlich zur Laufzeit. `UnprotectKeysWithAnyCertificate` erlaubt alte Entschlüsselungszertifikate nach Rotation; kein automatischer Transfer alter SQLite-Cookies.

ASP.NET Core liefert die Angular-Dateien aus. Öffentliche Cachebehandlung liegt vor API-Middleware; API/Hub erhalten keinen SPA-Fallback. Render terminiert HTTPS. Keine erweiterte Forwarded-Header-Vertrauensstellung oder HTTPS-Redirectschleife: Production-Cookies ausdrücklich Secure, absolute Links ausschließlich aus validierter HTTPS-`PublicAppUrl`. Client-IP/Host sind keine Autoritätsquelle.

## Build und Freigabe

Expliziter Build-Kontext beider Checkouts schließt Dotenv, Schlüssel, Daten, Git und Build-Caches aus. Manueller Workflow prüft konkrete Revisionen gegen vertrauenswürdige Referenzen, testet ohne Deployment-Geheimnisse und veröffentlicht nach Freigabe. Separater Deploymentjob übergibt exakt den geprüften Digest. Standardbranch-Aufnahme und Cloud-Initialisierung sind ausdrückliche Betreiberaktionen.

Grenzen: eine API-Instanz, serialisierte fachliche Schreibzugriffe und begrenzte alte Asset-Aufbewahrung. [Betriebsanleitung](../../cloud-deployment.md) beschreibt Migration, Sicherung, Rotation und Wiederherstellung; [lokale Nachweise](../../verification/cloud-deployment.md) sind kein erfolgter Cloud-Release.
