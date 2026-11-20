# Cloud-Deployment: lokale Nachweise

Historischer Stand: 29.10.2026. Beide Repositories lagen auf dem Branch `feature/cloud-deployment`. Kein Merge, Rebase, Push oder Cloud-Release wurde ausgeführt.

## Ausgangspunkt

| Repository | Pfad | Audit-HEAD |
|---|---|---|
| Backend | `D:/Programmier Umgebung/RecipeAtlas` | `15dd02b7d46ae9c457caca688fda678738ec97da` |
| Frontend | `D:/Programmier Umgebung/RecipeAtlasFrontend` | `e141187a6be8e1494391982c89f366ebe9b61eae` |

Keine produktiven Daten oder `.env.local` für Tests verwendet. Bestehende lokale Konfigurations-/Skilldateien blieben außerhalb der geprüften Änderungen.

## Ausgeführte Prüfungen

Die Befehle stehen im [Betriebsanleitung](../cloud-deployment.md). Unter Windows wurde der installierte Python-3.12-Pfad statt des nicht funktionierenden python-Alias verwendet, npm über npm.cmd. Ein laufender Benutzer-Debugprozess sperrte dessen DLL; deshalb prüfen die HTTP-Runner die frisch gebaute Release-DLL über RECIPOKE_DLL, ohne diesen Prozess zu stoppen.

| Befehl / Nachweis | Ergebnis |
|---|---|
| `dotnet restore --locked-mode`, `dotnet build -c Release --no-restore` | Erfolgreich, Build ohne Warnungen/Fehler |
| `dotnet run -c Release --no-build --project tests/Recipoke.Tests` | 703 Prüfungen; Domain, Operationen, Imports, Prozesse, SQLite, Architektur |
| `python tests/integration.py` | 63 HTTP-Prüfungen einschließlich Neustart |
| `python tests/accounts_integration.py` | 159 HTTP-Prüfungen |
| `python tests/concurrency_integration.py` | 111 HTTP-Prüfungen |
| `python tests/shopping_integration.py` | 73 HTTP-Prüfungen |
| `python scripts/export_openapi.py --check` | Vertrag unverändert, OpenAPI nur in Development |
| EF `has-pending-model-changes` für RecipeDb und PostgresRecipeDb, Release | Beide ohne Modellabweichung |
| `python scripts/test_cloud_env.py` | 4 Tests: URL-Escaping/TLS, abgewiesene Eingaben, keine Shellauswertung/fremden Konfigurationseinträge, geschützter Runtime-Export ohne Überschreiben |
| `python scripts/test_build_cloud.py` | Staging-Test schließt Secrets, Datenbanken, Sidecars und Build-Caches aus |
| Frontend `npm test` | 257 Tests erfolgreich, einschließlich unveränderter PWA-/Unsaved-Work-Logik |
| Frontend `npm run check:contracts` | 266 Vertragschecks erfolgreich |
| Frontend `npm run build` | Produktionsbuild samt Angular-Worker erfolgreich |
| `python scripts/build_cloud.py --frontend ../RecipeAtlasFrontend --tag recipoke:cloud-test` | Gemeinsames linux/amd64-Image erfolgreich gebaut |
| `python tests/cloud_integration.py --image recipoke:cloud-test --frontend ../RecipeAtlasFrontend --chromium "C:/Program Files/Google/Chrome/Application/chrome.exe"` | 45 HTTP-Prüfungen plus Konfigurations-, SQL-, Event-, Image- und Browserassertions erfolgreich |
| Workflow-YAML mit installiertem Prettier-YAML-Parser | Beide geänderten Workflows syntaktisch gültig |
| Git diff --check | Keine Whitespacefehler |

Der PostgreSQL-Test erzeugt einen lokalen PostgreSQL-18-Container und neue synthetische Konten. Geprüft wurden parallele initiale Migrationen, erneutes No-op-Upgrade, Status, Startup-Abbruch ohne Schema, fehlertolerante Konfigurationsgrenzen ohne Secret-Ausgabe, Administrator/Login, Einladungen und Kochbuchrechte, Rezeptversionen/409, Foto-Bytes, Rechteänderung gegen gleichzeitiges Speichern, atomare identische Shopping-Wiederholungen und abgewiesene Operation-ID-Wiederverwendung. Ein echter SignalR-Long-Poll-Client erhielt genau eine Invalidation pro Commit, keine für Replay/abgewiesene Anfragen und nach Wiederverbindung wieder Events.

Frische App-Container teilen ausschließlich PostgreSQL und übergebene Schutzkonfiguration. Daten und vorhandener Cookie blieben nach Ersatz erhalten. Keyring-XML enthielt verschlüsseltes Schlüsselmaterial. Ein weiteres frisches Image konnte nach Zertifikatsrotation mit altem Entschlüsselungszertifikat denselben Cookie verwenden. Passwortwechsel widerrief die alte Sitzung auch nach einem weiteren Neustart. Das Image läuft nicht als root; im Anwendungsverzeichnis lagen keine lokalen Datenbanken, PFX, .env.local oder Git-Dateien.

Die Chromium-Prüfung verwendet separate Profile/Contexts bei 1280 und 390 Pixeln. Sie besucht das echte kombinierte Produktionsimage, wartet auf Worker-Kontrolle und inspiziert tatsächliche Cache-Einträge. Offline-Deep-Link-Navigation rendert die Verbindung-erforderlich-UI; API-/Foto-/Hub-Anfragen erhalten kein Shell-HTML, Offline-POSTs keinen Erfolg. Die HTTP-Prüfungen bestätigen MIME-Typen, immutable Hash-Bundles, revalidierende Worker-/Indexdateien, no-store-APIs und 404 statt HTML für unbekannte Serverrouten.

## Bewusst nicht ausgeführt / Grenzen

- Keine Neon-Verbindung, Migration, Datenübertragung, Administratoranlage oder sonstige Produktionsänderung; die vorhandene Neon-Konfiguration ist nicht als getestete Verbindung zu verstehen.
- Kein GitHub-gehosteter Workflow, GHCR-Push, Render-Service, Deploy-Hook oder öffentliches TLS. Die Workflow-YAML-/lokalen Tests ersetzen keinen ersten kontrollierten Cloud-Release.
- Kein reales Android-/iOS-Gerät, installierter App-Modus oder neuer Build-A/Build-B-Updateversuch. Die vorhandene Update-/Unsaved-Work-Implementierung blieb unverändert und ihre Unit-Tests bestanden.
- Kein Lasttest, kein realer Neon-Pooler/Scale-to-zero-Test und keine bezahlten Importprovider. Transaktionsgebundene Advisory Locks sind für den Pooler ausgelegt; der Prototyp serialisiert alle fachlichen Schreibzugriffe.
- Kein erneuter historischer Alt-Binär-Upgrade-Lauf; SQLite-Migrationen und Datenstand sind unverändert, aktuelle SQLite-Regressionssuiten bestanden.
- Render Free behält keine alten Chunk-Dateien nach Imagewechsel. Vorab gecachte Shellversionen funktionieren weiter; nach Cacheverlust kann ein bewusst bestätigter Neuladen nötig sein.

Das lokale Image wurde nach den damaligen Commits erneut mit SHA-Labels gebaut. Dieser Bericht enthält keine veröffentlichten Registry-Digests und belegt keinen Cloud-Release.
