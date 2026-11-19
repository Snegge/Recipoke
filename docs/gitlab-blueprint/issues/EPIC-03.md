# EPIC-03 – Gemeinsam eine Einkaufsliste führen

**Ziel:** Haushaltsmitglieder sehen, was noch eingekauft werden muss, und vermeiden widersprüchliche Bearbeitungen.

**Priorität / Labels:** P2; `epic`, `extension`, `priority:P2`, `area:shopping`, `verification:pending`. Normales Issue mit Label `epic`.

**Grober Umfang:** Unabhängige Einkaufslisten, Textpositionen, Abhaken, Bearbeitungsreservierungen, Autosave, Einladungen, eigene Owner/Member-Rechte, Übertragung der Ownership, Undo und Live-Aktualisierung. Vorhandene Operation-IDs und Receipts schützen Wiederholungen von Shopping-Aufträgen.

**Abgrenzung:** Keine Gleichsetzung mit dem lokalen Zutatenabhaken in US-05. Rezeptzutaten automatisch übernehmen und Offline-Synchronisation sind laut vorhandener README **geplant/zurückgestellt**, nicht umgesetzt. Keine Übertragung der Shopping-Idempotenzgarantie auf Rezept-POSTs.

**Entwicklungsstand:** im Code vorhanden für gemeinsame Textlisten; geplant für Rezeptübernahme/Offline-Sync. [Shopping-Endpunkte und Runbook Q-07](../nachweise/QUELLEN.md#q-07--erweiterungen). Prüfstatus: statisch geprüft; historische Berichte vorhanden, aktuelle Abnahme offen.

**Abhängigkeiten:** US-01, EPIC-04 für Konten. Keine fachliche Abhängigkeit von Kochbuchmitgliedschaft oder US-04. Keine Detailstories oder Core-Wireframes für diesen unabhängigen Produktbereich.
