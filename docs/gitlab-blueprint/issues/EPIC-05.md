# EPIC-05 – Die mobile Webanwendung installieren und sicher aktualisieren

**Ziel:** Nutzer öffnen Recipoke bequem vom Startbildschirm und erkennen, wann eine Verbindung oder Aktualisierung nötig ist.

**Priorität / Labels:** P3; `epic`, `extension`, `priority:P3`, `area:pwa`, `verification:pending`. Normales Issue mit Label `epic`.

**Grober Umfang:** Vorhandenes Manifest, Angular Service Worker, öffentliche Anwendungshülle, Installations-/Update-Hinweise und Schutz ungesicherter Arbeit vor bewusstem Reload.

**Abgrenzung:** Eine installierbare Shell ist keine offline verfügbare private Rezeptsammlung. API/Bilder bleiben geschützt und ohne privaten Offline-Cache. Offline-Synchronisation und Cooking Sessions sind geplant/zurückgestellt, ohne Detailausarbeitung oder neue API hier. Hosting-/Releasemaßnahmen sind keine Aufgabe dieses Blueprints.

**Entwicklungsstand:** im Code vorhanden für Shell/PWA; **teilweise vorhanden** bezogen auf eine allgemein offline nutzbare Anwendung, private Offline-Synchronisation fehlt. [PWA-Unterlagen Q-07](../nachweise/QUELLEN.md#q-07--erweiterungen). Prüfstatus: statisch geprüft; keine neue Geräte-/Installationsprüfung.

**Abhängigkeiten:** Bestehende App-Shell und authentifizierte Abläufe US-01 bis US-08. Die geplanten Core-Ansichten beziehen sich auf Online-Nutzung; kein zusätzlicher Installationsscreen.
