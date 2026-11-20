# Gemeinsame Einkaufsliste

Mehrere angenommene Mitglieder pflegen Textartikel einer unabhängigen Liste. Kochbuchrechte und Kontoadministration gewähren keinen Listeninhalt; eine offene Einladung ebenfalls nicht.

| Aspekt | Regel |
|---|---|
| Owner und Member | Artikel lesen, ergänzen, bearbeiten, als gekauft markieren und entfernen |
| Owner | Liste umbenennen/löschen, Mitglieder und Einladungen verwalten, Eigentum übertragen |
| Schutz | Eintragsversion und 15 Sekunden Reservierung ohne Verlängerung |
| Wiederherstellung | Fünf Sekunden für den ursprünglichen löschenden Nutzer |
| Wiederholung | Gleiche Operations-ID und Nutzlast; aktuelle Rechte weiterhin erforderlich |
| Aktualisierung | HTTP-Datenstand; SignalR-Invalidierung mit erneutem autorisiertem Lesen |

Keine Rezeptübernahme, Mengenaggregation, Offline-Warteschlange oder Wiederherstellung lokaler Entwürfe nach Neuladen. Gesamtlöschung überstimmt Reservierungen und ist dauerhaft.

## Anforderungen und Nachweise

[UC-05 in der Vision](Vision.md) · [US-09 bis US-14](../user-stories/SHARED-SHOPPING.md) · [API-16 bis API-35](API-Entwurf.md) · [WF-08 bis WF-10](Wireframes.md) · [QS-06 bis QS-08](Utility-Tree.md).

[Produktumfang und Rollen](../SHARED-SHOPPING-LISTE.md), [Betriebsregeln](../../shared-shopping-lists.md) und [Main-Prüfung](../../verification/shared-shopping-main.md) enthalten Details. Automatisierte lokale Nachweise ersetzen keine Geräte- oder Produktionsabnahme.
