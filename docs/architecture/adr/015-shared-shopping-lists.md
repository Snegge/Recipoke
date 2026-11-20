# ADR 015: Unabhängige gemeinsame Einkaufslisten

## Status und Kontext

Angenommen für den Online-Funktionsumfang: eigenständige Listen, Textartikel, Einladungen, Eigentumsübertragung, 15 Sekunden Bearbeitungsschutz **ohne Verlängerung**, fünf Sekunden Wiederherstellung und Benachrichtigungen. Offline-Speicherung und Entwurfswiederherstellung nach Neuladen sind zurückgestellt. ADR 003/009/011/014 gelten weiter; die gesamte Liste wird bewusst nicht wie ein einzelnes Rezept versioniert.

## Alternativen und Entscheidung

**Rechte:** Kochbuchgebundene Listen würden Einkaufs- und Rezeptfreigaben koppeln; eine zusätzliche Haushaltseinheit hätte noch keinen weiteren Anwendungsfall. Deshalb eigene benannte Listen mit `Owner`/`Member` und angenommenen Einladungen an bestehende aktive Konten. Beide Rollen pflegen Artikel, nur Owner verwalten/löschen/übertragen die Liste. Vor Austritt muss ein Owner übertragen. Administration gewährt keine Inhaltsrechte.

**Versionen:** Eine Gesamtversion würde unabhängige Artikeländerungen blockieren. Getrennte Text-/Gekauft-Versionen würden dagegen den vereinbarten Schutz während Bearbeitung unterlaufen. Deshalb eine administrative Listenversion und eine Version je Artikel; Artikeländerungen erhöhen die administrative Version nicht. EF-Versionsvergleich, Rechteprüfung und Wirkung liegen in der anwendungseigenen Schreibtransaktion. Domain bleibt frei von HTTP/EF.

**Reservierung:** Eigener Datensatz mit Nutzer, Artikel, neuem Bearbeitungstoken und Serverablaufzeit. Er gilt 15 Sekunden; Wiederholung desselben aktiven Tokens liefert die ursprüngliche Frist. Abgelaufene/freigegebene Tokens werden nie wieder aktiv und können keine neuere Reservierung lösen. Andere Bearbeitungen, Abhaken und Entfernen werden gesperrt, auch aus einem zweiten Tab desselben Kontos. Textspeichern verlangt Version und Reservierung und gibt diese atomar frei. Nach Ablauf braucht es geprüften aktuellen Stand und neuen Token. Gesamtlöschung überstimmt Reservierungen.

**Zustand und Wiederherstellung:** Gekauft-Aufträge benennen einen Zielwert; bereits erfüllte Werte sind wirkungslos, tatsächliche Änderung verlangt aktuelle Version. Entfernen blendet den Artikel aus; ausschließlich der löschende Nutzer kann dieselbe ID samt Inhalt binnen fünf Sekunden ab ursprünglichem Commit zurückholen. Wiederholung verlängert die Frist nicht, eine alte Wiederherstellung hebt keine neuere Löschung auf. Keine Sammellöschung oder Umordnung.

**Wiederholungen:** Eine clientseitige UUID bezeichnet eine fachliche Aktion pro Nutzer/Liste. Eindeutiger Datenbankschlüssel, typisierter Nutzlasthash und minimaler Erfolgsbeleg werden mit der Wirkung atomar gespeichert. Identische Wiederholung liefert den historischen Beleg; andere Nutzlast unter derselben ID ergibt `409 operation_id_reused`. Fehlgeschlagene/zurückgerollte Aktionen haben keinen Erfolgsbeleg. Aktuelle Rechte werden vor jeder Wiederholung geprüft. Belege sind weder aktueller Datenstand noch Zugriffsberechtigung; neue bewusste Aktion erhält neue Operations-ID, neue Artikel zusätzlich neue Artikel-ID.

Belege bleiben bis Listenlöschung und können einen früheren Artikeltext enthalten. Gesamtlöschung entfernt Inhalte/Belege, behält aber die verbrauchte Listen-UUID ohne Inhalt. Nach Ablauf der Rücknahme bleiben von entfernten Artikeln nur ID, Version und Reihenfolge; Inhaltsbereinigung erfolgt bei späteren Änderungen. Verbrauchte Reservierungstokens verhindern verspätete Reaktivierung. Diese Marker schützen Identität, sind kein Offline-Änderungsprotokoll oder vollständiges Audit. Garantiert wird eine Wirkung pro aufbewahrter Operationsidentität, keine einmalige Netzwerkzustellung.

**Benachrichtigungen:** Nach Commit sendet SignalR `Changed(listId)` bzw. `AccessLost(listId)`; HTTP-GET bleibt maßgeblich. Vor Zustellung werden Aktivität, Security Stamp und Mitgliedschaft geprüft. Fehlgeschlagene Benachrichtigung macht einen Commit nicht rückgängig. Öffnen, Fokus, Wiederverbindung und ein 30-Sekunden-Abgleich bei sichtbarer Seite gleichen Ausfälle aus.

LongPolling erhält den bestehenden Browser-Schreibheader, den WebSockets nicht mitsenden können. Keine zusätzliche Origin-Ausnahme, kein Broker/Outbox und keine allgemeine Synchronisationsplattform. Abonnements liegen im Prozess; eine API-Instanz bleibt die Grenze.

## Vertrag und Clientverantwortung

Vorbedingungen gemäß ADR 014: JSON `expectedVersion`, starkes `If-Match` für fachliche DELETEs; fehlend 428, ungültig 400, veraltet JSON 409/Header 412. Fachliche DELETEs tragen `X-Operation-Id`; Reservierungsfreigabe verwendet stattdessen ihren Token. JSON-Booleans sind Pflichtfelder. Name 1–100, Text 1–500 Zeichen, höchstens 1000 aktive oder wiederherstellbare Artikel. Routen/Antwortfelder: [API-Entwurf](../../projekt/SHARED-SHOPPING-API.md), vollständige Typen: [OpenAPI](../../../contracts/recipoke.openapi.json).

Clientzustand bleibt seitenlokal: geladene Daten, Entwürfe, Reservierungen und unveränderliche ungewisse Aufträge. Antwortverlust bedeutet unbekanntes Ergebnis; identisch wiederholen und danach aktuellen Stand lesen. Bekannter Konflikt benötigt bewussten neuen Versuch, niemals blind neueren Token. Hintergrundantworten dürfen Entwürfe und geprüfte Ausgangsversion nicht ersetzen. Zugriffsverlust sperrt Schreiben und erhält kopierbaren Text; ausdrücklicher Kontowechsel leert private Zustände.

Die Darstellung verwendet Vorschaukarten, Inline-Texteingabe mit Enter/Fokusverlust, getrennte gekaufte Artikel und ausstehende/fehlgeschlagene Zustände. Gesamtlöschung verlangt Bestätigung. Diese Interaktionen ändern weder Serverrechte noch Commit-Semantik.

## Konsequenzen und Verifikation

Additive Migration `SharedShoppingLists` erhält bestehende Tabellen. `Down` verweigert Datenverlust; Wiederherstellung benötigt Backup und passende Binärversionen. Gefüllte Altbestände, unabhängige SQLite-Verbindungen, Barrieren, Rollback, Uhrsteuerung, Neustartwiederholung, Rechte und zwei Browsersitzungen werden geprüft ([Nachweis](../../verification/shared-shoppinglist.md)). PostgreSQL erweitert später die Transaktionsimplementierung ([ADR 017](017-cloud-deployment.md)), nicht diese Fachregeln.

Belegwachstum erfordert gegebenenfalls eine ausdrücklich begrenzte Wiederholungsfrist. Mehrere API-Instanzen benötigen eine neue Zustell-/Abonnemententscheidung. Dauerhafte Clientwarteschlangen, Änderungscursor, Rezeptübernahme, Portionsberechnung und Offline-Synchronisation bleiben eigene Anforderungen. [Betriebsanleitung](../../shared-shopping-lists.md).
