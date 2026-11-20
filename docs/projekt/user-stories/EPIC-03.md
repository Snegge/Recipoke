# EPIC-03 – Gemeinsam eine Einkaufsliste führen

Stand: 20.11.2026. Aktualisierte Beschreibung von Issue #12.

**Ziel:** Haushaltsmitglieder sehen, was noch eingekauft werden muss, und vermeiden widersprüchliche Bearbeitungen.

**Priorität / Labels:** P2; `epic`, `extension`, `priority:P2`, `area:shopping`, `verification:pending`. Normales Issue mit Label `epic`.

**Grober Umfang:** Unabhängige Einkaufslisten, Textpositionen, Abhaken, Bearbeitungsreservierungen, Autosave, Einladungen, eigene Owner/Member-Rechte, Eigentumsübertragung, Rücknahme und Live-Aktualisierung. Operations-IDs und Operationsbelege schützen Wiederholungen von Shopping-Aufträgen. [US-09 bis US-14](SHARED-SHOPPING.md) konkretisieren diese Abläufe; [WF-08 bis WF-10](../wireframes/SHARED-SHOPPING.md) zeigen die Ansichten und ihre [API-Zuordnung](../SHARED-SHOPPING-API.md).

**Abgrenzung:** Keine Gleichsetzung mit dem lokalen Zutatenabhaken in US-05. Rezeptübernahme, Mengenaggregation, Offline-Schreiben und Entwurfswiederherstellung nach Neuladen sind nicht implementiert. Keine Übertragung der Shopping-Idempotenzgarantie auf Rezept-POSTs. Kochbuch- oder Administratorrechte gewähren keinen Listeninhalt.

**Entwicklungsstand:** Gemeinsame Textlisten sind in Backend- und Frontend-Main vorhanden; die Backend-Transaktionsanbindung wurde für PostgreSQL erweitert. [Q-09 und aktueller Prüfbericht](../../verification/shared-shopping-main.md) belegen den Vergleich und die lokalen Laufzeitprüfungen. Prüfstatus: automatisiert geprüft; Review, echte Geräte und PostgreSQL-Deployment nicht neu abgenommen.

**Abhängigkeiten:** US-01 und EPIC-04 für bestehende aktive Konten; US-09 bis US-14 innerhalb der Erweiterung. Keine fachliche Abhängigkeit von Kochbuchmitgliedschaft oder US-04. Vorhandene Herkunftskommentare und der folgende Beschreibungsmarker bleiben bei der späteren Übernahme erhalten.

<!-- migrated:gitlab.ai.it.hs-worms.de:3630:issues:20 -->
