# ADR 016: Installierbare öffentliche Anwendungshülle

Angenommen am 29.10.2026. Angulars Service Worker speichert ausschließlich öffentliche Anwendungsdateien. Vorladen aller versionierten Bundles erlaubt Offline-Navigation der Hülle. Explizite Navigationsfreigaben und fehlende Datengruppen halten APIs, private Bilder, Einladungsantworten und SignalR außerhalb des Caches. Keine Domain-, Anwendungs- oder Schemaänderung.

Versionswechsel erfolgt durch vollständiges Neuladen nach Nutzerentscheidung; ungesicherte Änderungen und aktive Schreibaufrufe sperren ihn. Keine Aktivierung neuer Angular-Versionen innerhalb einer laufenden Seite. Browser-Netzstatus ist nur ein Hinweis: Requestfehler beweisen keinen Logout. Sitzungsbereinigung, Versionsregeln und Einkaufslisten-Wiederholungen gelten unverändert.

Im ursprünglichen Deployment verantwortet Frontend-Caddy statische MIME-/Cache-Regeln; die API setzt bereits `no-store`, auch für Fehler/Bilder. Der reine API-Proxy hostet keine PWA. Der spätere gemeinsame Host folgt [ADR 017](017-cloud-deployment.md). Frontend-`docs/pwa.md` beschreibt Same-Origin-HTTPS, Chunk-Aufbewahrung, Update, Wiederherstellung und Installation.

Verworfen: eigener Worker/Workbox wegen doppeltem Lebenszyklus, API-Caching wegen Rechte-/Sitzungslecks, erzwungenes Neuladen wegen Entwurfsverlust und pauschales Löschen fremden Origin-Speichers. Keine bestehende private Workerablage war zu migrieren. Private Offline-Persistenz und Wiederholung brauchen eine gesonderte Entscheidung. [Historische Prüfung](../../verification/installable-webapp.md).
