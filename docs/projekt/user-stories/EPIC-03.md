# EPIC-03 – Gemeinsam eine Einkaufsliste führen

**Vorgeschlagener Ersatztext für bestehendes Issue #12; erst nach Review veröffentlichen.** Labels und offener Status bleiben erhalten; keine automatische Schließung.

**Ziel:** Mehrere eingeladene Personen organisieren einen Einkauf anhand einer gemeinsamen Textliste. Listen sind unabhängig von Kochbüchern und besitzen eigene Owner-/Member-Rechte.

**Stand:** Die Shopping-Fachlogik des Feature-Branches ist in Backend- und Frontend-Main vorhanden. Die Backend-Transaktionsanbindung wurde danach für PostgreSQL erweitert. Aktuelle reproduzierbare Checks und ihre Grenzen: [Prüfbericht](../../verification/shared-shopping-main.md).

**Implementierter Umfang:** Listenübersicht und Vorschau, Erstellen, explizite Einladungsannahme, Textartikel, Purchased-Sektion, 15-Sekunden-Bearbeitungsschutz ohne Verlängerung, fünf Sekunden Undo, idempotente Wiederholungen, SignalR-Invalidierungen mit Refresh, Mitgliederverwaltung, Eigentumsübertragung und kontrolliertes Löschen.

**Story-Aufteilung zur Prüfung:** [SL-01 bis SL-06](SHARED-SHOPPING.md). Wireframes: [WF-08 bis WF-10](../wireframes/SHARED-SHOPPING.md). API: [vorhandene Routen](../SHARED-SHOPPING-API.md).

**Abgrenzung:** Rezeptzutatenübernahme, Mengen-/Einheitenaggregation, Offline-Schreiben, Entwurfswiederherstellung nach Reload und Betrieb mehrerer API-Instanzen sind nicht Teil des implementierten MVP. Vorhandene Cookbook-/Administratorrechte implizieren keine Listenrechte.

**Abnahme:** Offen bis zur Prüfung der Story-Kriterien, Dokumentationsentwürfe und Zwei-Personen-Geräteabnahme. Automatisierte Ergebnisse ersetzen keine vollständige Produktions- oder Gerätefreigabe. Bestehende Herkunftskommentare der Migration bleiben erhalten.

Bei Übernahme auch den vorhandenen Herkunftsmarker der Issue-Beschreibung erhalten:

```html
<!-- migrated:gitlab.ai.it.hs-worms.de:3630:issues:20 -->
```
