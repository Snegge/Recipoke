# Shared Shopping List

Review-Entwurf. Gemeinsame Textlisten besitzen eigene Owner-/Member-Rechte und einen vom Kochbuch unabhängigen Lebenszyklus. Die bestehenden Konten werden ausdrücklich eingeladen; erst Annahme gewährt Zugriff.

- [Umfang, Rollen und Benutzerablauf](https://gitlab.rlp.net/mab-ws2026/recipoke/-/blob/docs/shared-shopping-list-review/docs/projekt/SHARED-SHOPPING-LISTE.md)
- [Sechs User Stories mit Akzeptanzkriterien](https://gitlab.rlp.net/mab-ws2026/recipoke/-/blob/docs/shared-shopping-list-review/docs/projekt/user-stories/SHARED-SHOPPING.md)
- [Wireframes WF-08 bis WF-10](https://gitlab.rlp.net/mab-ws2026/recipoke/-/blob/docs/shared-shopping-list-review/docs/projekt/wireframes/SHARED-SHOPPING.md)
- [Bestehende API](https://gitlab.rlp.net/mab-ws2026/recipoke/-/blob/docs/shared-shopping-list-review/docs/projekt/SHARED-SHOPPING-API.md)

Bearbeitungsschutz: 15 Sekunden ohne Verlängerung; Undo: fünf Sekunden. Ungewisse Aktionen werden mit identischer Operations-ID/Payload wiederholt. HTTP schreibt, SignalR/LongPolling invalidiert; Fokus/Reconnect und sichtbarer 30-Sekunden-Refresh reparieren verpasste Benachrichtigungen. Rezeptübernahme, Mengenaggregation und Offline-Schreiben sind nicht implementiert.

Die Main-Übernahme ist im [aktuellen Prüfbericht](https://gitlab.rlp.net/mab-ws2026/recipoke/-/blob/docs/shared-shopping-list-review/docs/verification/shared-shopping-main.md) belegt. Ein API-Prozess wird unterstützt; PostgreSQL und echte Geräte wurden nicht neu abgenommen.
