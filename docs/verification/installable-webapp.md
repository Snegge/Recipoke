# Installierbare Anwendungshülle: Prüfung vom 29.10.2026

Historischer Stand auf `feature/Installable-WebApp`: Backend `15dd02b7d46ae9c457caca688fda678738ec97da`, Frontend `98603a0e2ec418c778a954c5879dad715cf77952`; spätere Frontend-Umsetzung `6797608`. Geprüft wurde öffentliche Hülle gegenüber privaten API-Inhalten, nicht private Offline-Synchronisation.

## Ausgeführte Nachweise

| Prüfung | Ergebnis |
|---|---|
| Backend Build / Konsolenrunner | Ohne Warnungen/Fehler; 703 Prüfungen |
| `tests/accounts_integration.py`; `tests/concurrency_integration.py` | 159 bzw. 111 HTTP-Prüfungen samt Einladungs-/Hash-/Atomaritätsfällen |
| Frontend Tests / Build / Verträge | 257 Tests in 22 Dateien; 771,87 kB initial, Worker erzeugt; 266 Vertragsprüfungen |
| Frontend `tests/browser-accounts-smoke.mjs BACKEND CHROMIUM` | 78 Prüfungen bei 320/390/899/900/1280 px |
| Backend `tests/pwa_browser.mjs FRONTEND CHROMIUM` | Echter Produktionsworker, temporäres SQLite; Cachegrenzen, Offline-Hülle und A/B-Update geprüft |
| `tests/shopping_browser.mjs FRONTEND CHROMIUM` | 14 Prüfungen in zwei 390 × 844-Kontexten; veraltete Testselektoren an Tabs/Rücknahme angepasst, keine Produktänderung |

Die PWA-Prüfung kontrollierte Manifest, 192-/512-/Maskable-/Apple-Bilder und Chromium-Installierbarkeitsdiagnostik. Simulierte Installationsereignisse erreichten den Browser-Prompt-Handler und entfernten danach die Installationsaktion. Authentifizierte GETs lagen nicht im Cache; Cache-Schlüssel enthielten keine API-Routen/Querystrings. Offline-API-, Bild- und Hub-Aufrufe lieferten kein HTML; Offline-POST scheiterte und wurde nach Wiederverbindung nicht wiederholt.

Offline-Navigation wurde sowohl mit Browser-Netzemulation als auch getrennten Serversockets geprüft, da CDP allein Workerabrufe nicht zuverlässig sperrt. A/B-Test änderte Index und passendes Hashmanifest bei gleichen Anwendungsbundles: neue Worker-Version meldet Verfügbarkeit ohne automatisches Neuladen; bewusster Neuladen wählt B. Das belegt keine zwei unabhängig gebauten Releases oder produktive Asset-Aufbewahrung.

## Ergänzung: Installation in Einstellungen

Installationsaktion in die vorhandene Einstellungsseite verschoben; `PwaService` wiederverwendet. Manuelle Anleitung und Installationsstatus geprüft; Verbindungs-/Updatehinweise bleiben in der Hülle. 257 Tests, Build und Produktionsbrowserprüfung bestanden erneut. Kein horizontaler Seitenüberlauf bei 320/390/1280 px; mobile Screenshots angesehen.

Ein bestehender fremder `app.component.scss`-Arbeitsstand entfernte den mobilen 62-px-Abstand und verursachte Headerüberlappung; unverändert belassen und nicht in diese Umsetzung aufgenommen. Der große Routentest erhielt nach isoliert erfolgreicher Wiederholung ein 15-s-Zeitlimit statt 5 s; er prüft weiterhin Schutz ungesicherter Änderungen beim Update.

## Grenzen

Keine Betriebssysteminstallation, physischen Android-/iOS-Geräte oder vollständige Gerätegestaltung geprüft. Damals kein Docker-Daemon/Caddy: Container, öffentlicher HTTPS-Proxy, Header zur Laufzeit und Release-/Rollback-Aufbewahrung blieben offen. Spätere lokale Containerprüfung: [Cloud-Bericht](cloud-deployment.md). Keine Live-Importe, Benutzerdaten oder beobachtete gehostete CI.

Die damalige Backend-API benötigte keine PWA-Laufzeitänderung und setzte bereits `no-store`. Der spätere gemeinsame Cloud-Host ergänzt statische Auslieferung ([ADR 017](../architecture/adr/017-cloud-deployment.md)); Cachegrenze aus [ADR 016](../architecture/adr/016-installable-webapp.md) bleibt gültig.
