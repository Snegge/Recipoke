# Einkaufslisten: abgeschlossener Umsetzungsplan

Historischer Plan vom 21.10.2026, kein aktueller Arbeitsauftrag. Grundlage: [freigegebener Entwurf](../specs/2026-10-21-shared-shoppinglist-design.md). Umsetzung auf `feature/shared-shoppinglist`, damals ohne Commit/Push oder Änderung echter Daten.

| Repository | Ausgangscommit |
|---|---|
| Backend | `5e798cfd4ffea616d36cca884e9e3b9fac6c6130` |
| Frontend | `dcac417973ee6fee6f38b40d7a5c5be997c7580b` |

## Abgeschlossene Arbeitspakete

- [x] Domain-/Persistenztypen, `ShoppingAccess`, Artikel-/Listen-/Einladungsoperationen und additive Migration; echte SQLite-Tests mit kontrollierter Uhr, getrennten Kontexten und Rollback.
- [x] Dünne HTTP-Endpunkte, Pflicht-/Fehlerverträge und autorisierte SignalR-Zustellung; isolierte HTTP-Tests und Vertragssynchronisation.
- [x] Clientservice und seitenlokaler Zustand für Entwürfe, unveränderliche ungewisse Aufträge, Reservierungen und Aktualisierung; Tests für Antwortalter, Rechteverlust und Wiederholung.
- [x] Zwei-Browser-Prüfung, unabhängiger Review, Regressionen, Betriebsanleitung und [Nachweis](../../verification/shared-shoppinglist.md).

## Entscheidende Prüffälle

Reservierung 15 Sekunden ohne Verlängerung, Rücknahme fünf Sekunden, sichtbarer Abgleich alle 30 Sekunden. Verlorene Speicherantwort bestätigt Beleg ohne zweiten Schreibzugriff; alter Löschauftrag nach Rücknahme bleibt wirkungslos. Alte Rücknahme hebt keine neue Löschung auf. Rechteentzug sperrt auch Belege und Ereignisse. Alte Reservierungstokens beeinflussen keine neue Bearbeitung.

Verbrauchte Listen-UUIDs bleiben ohne Inhalt erhalten, damit verspätete Anlage nichts wiederherstellt. LongPolling erhält den bestehenden Schreibheader. Rücknahme gilt nur für den löschenden Nutzer; keine Umordnung oder Sammellöschung. Vor Implementierung scheiterten isolierte HTTP-Tests erwartungsgemäß mit 404 für Anlage und Hub-Aushandlung.

## Abschlussnachweis

703 Konsolen-, 73 Shopping-HTTP-, 8 SignalR- plus 29 Begleit-HTTP-Prüfungen; bestehende Suiten und gefüllte Upgrades erfolgreich. Frontend: 240 Tests, Build, 266 Vertragsprüfungen. Chromium: 14 Prüfungen mit zwei Kontexten bei 390 × 844. Kein verbleibender Blocker im damaligen Review; temporäre Testressourcen entfernt. Grenzen und genaue Verfahren stehen im verlinkten Bericht.
