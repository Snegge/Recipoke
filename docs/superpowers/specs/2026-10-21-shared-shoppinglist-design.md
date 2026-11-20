# Einkaufslisten: freigegebener Entwurf vom 21.10.2026

Historische Entwurfsgrundlage der ursprünglichen Umsetzung. Die Fachentscheidungen sind in [ADR 015](../../architecture/adr/015-shared-shopping-lists.md) fortgeführt, der Ablauf in der [Betriebsanleitung](../../shared-shopping-lists.md), Routen und Felder im [API-Entwurf](../../projekt/SHARED-SHOPPING-API.md). Der damalige Entwurf ist kein neuer Implementierungsauftrag.

## Freigegebener Umfang

Unabhängige benannte Listen mit angenommenen Einladungen an aktive Konten. Owner und Member pflegen Textartikel; Owner verwalten Name, Einladungen, Mitglieder, Eigentum und Löschung. Übertragung macht den bisherigen Owner zum Member; danach darf er austreten. Keine Rechteableitung aus Kochbüchern/Administration.

Übersicht zeigt vier offene Vorschauartikel plus Restanzahl. Detail unterstützt schnelle Ergänzung, Speichern bei Enter/Fokusverlust, offen/gekauft, Entfernen und fünf Sekunden Rücknahme. Nicht enthalten: Rezeptimport, Mengen/Einheiten, Zusammenführung, Umordnung, Sammellöschung, Offline-Warteschlange oder Entwurfsrettung nach Neuladen. PWA war nicht Teil dieser Umsetzung.

## Unverzichtbare Konsistenzregeln

| Regel | Festlegung |
|---|---|
| Rechte und Transaktion | Schreibtransaktion vor aktueller Konto-/Listenprüfung; Version und Wirkung atomar, zusammengehörige Leseantwort kohärent |
| Versionen | Administrative Listenversion getrennt von jedem Artikel |
| Reservierung | Nutzer/Artikel/frischer Token, 15 Sekunden ohne Verlängerung; Erwerb verlangt geprüfte Artikelversion |
| Abgelaufener Token | Darf weder speichern, reaktivieren noch neue Reservierung freigeben; neuer Versuch mit neuem Token |
| Schreibschutz | Text, Gekauft-Zustand und Entfernen beachten Reservierung; Textspeichern und Freigabe atomar; andere Artikel unabhängig |
| Rücknahme | Nur löschender Nutzer, dieselbe ID/Text/Gekauft-Ausprägung, fünf Sekunden ab Originalcommit, Bezug zur ursprünglichen Löschoperation |
| Wiederholung | Nichtleere UUID pro Nutzer/Liste; gleicher Typ/Nutzlast bestätigt Beleg, abweichende Nutzlast scheitert; Fehler erzeugt keinen Erfolgsbeleg |
| Historische Belege | Rechte erneut prüfen; Ergebnis ist kein aktueller Stand. Maximal ein Artikeltext bis 500 Zeichen, niemals ganze Liste |
| Verbrauchte IDs | Listenmarker ohne Inhalt; Artikelmarker nach Ablauf ohne Wiederherstellungstext; verhindern verspätete Neuanlage |
| Gesamtlöschung | Nach Owner-Entscheidung auch während Reservierung; keine verspätete Wiederanlage |

## Transportgrenzen

UUIDs sind opake Strings, Zeitpunkte ISO-UTC. Alle JSON-Eigenschaften werden geliefert, nullable Werte ausdrücklich als null. `ShoppingMutationResponse` enthält `listId`, `version`, `item`, `undoUntilUtc`; administrative Version und Artikelversion nicht verwechseln. Austritt/Selbstentfernung/Ablehnung liefern keine geschützten Inhalte. Offene Einladungen in Listenantworten nur für Owner, für andere Mitglieder leeres Array. `editingBy` ist Anzeigename, niemals geheimer Token.

Name 1–100 und Artikeltext 1–500 getrimmte Zeichen; maximal 1000 aktive/wiederherstellbare Artikel. Pflicht-Booleans `accept` und `purchased`. Fehler unterscheiden `shopping_item_reserved`, `shopping_reservation_lost`, `shopping_undo_expired`, `operation_id_reused` sowie vorhandene Rechte-/Versionsfehler. Schreibheader und starke DELETE-Vorbedingungen bleiben erhalten; Reservierungs-DELETE trägt JSON `{ token }`.

SignalR `/api/shopping-events`: `Watch(listId)`/`Unwatch(listId)`, Meldungen `Changed(listId)`/`AccessLost(listId)` ohne Artikeltext oder Benutzernamen. LongPolling erhält den Schreibheader. Zustellung nach Commit und nach erneuter Aktivitäts-/Sitzungs-/Mitgliedschaftsprüfung; Benachrichtigungsfehler ändern keinen fachlichen Erfolg. Kein Broker oder Outbox.

## Ergänzende Clientregeln

Geladene Daten, Entwürfe, Reservierungen und unveränderliche ungewisse Aufträge bleiben seitenlokal. Antwortverlust identisch wiederholen, bekannten Konflikt prüfen und bewusst neu senden. Hintergrundantworten ersetzen keine Entwürfe oder neueren Daten. Öffnen/Fokus/Wiederverbindung und 30-Sekunden-Abgleich bei sichtbarer Seite lesen erneut. Bei Rechteverlust Text kopierbar; bei ausdrücklichem Logout/Kontowechsel private Zustände leeren. Vor Verlassen ungesicherter Arbeit warnen; keine Wiederherstellung nach Neuladen versprechen.

## Prüfung

Reale SQLite-Kontexte, kontrollierte Uhr, Barrieren und Fehler prüfen Rechte, atomare Belege, Reservierungs-/Löschkonflikte, Neustartwiederholung und Migration gefüllter Bestände. Clienttests ergänzen Speichertrigger, unveränderte Wiederholungsaufträge, Antwortalter, Entwurfserhalt und Fokus. Zwei isolierte Browserkontexte bei 390 × 844 prüfen Zusammenarbeit. Keine Benutzerdaten oder Live-KI. [Ausgeführte Ergebnisse](../../verification/shared-shoppinglist.md).
