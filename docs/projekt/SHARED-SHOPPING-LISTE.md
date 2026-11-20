# Gemeinsam eine Einkaufsliste führen

Lokaler Entwurf für [EPIC-03 / Issue #12](https://gitlab.rlp.net/mab-ws2026/recipoke/-/issues/12), Stand 20.11.2026. Der Funktionsumfang ist auf Main enthalten; die Einordnung als Erweiterung bleibt bestehen.

## Nutzen und Umfang

Mehrere Personen pflegen offene und gekaufte Textartikel einer gemeinsamen Liste. Zugriffsrechte entstehen unabhängig von Kochbüchern und globaler Kontoadministration. Versionen, kurze Reservierungen und wiederholbare Aufträge verhindern unbeabsichtigte Überschreibungen und Doppelwirkungen.

Vorhanden: Anlage/Übersicht, Einladungsannahme, Artikelpflege, Rücknahme, Mitgliederverwaltung, Eigentumsübertragung und Löschung. Nicht vorhanden: Rezeptübernahme, Mengenaggregation, Offline-Schreiben, Entwurfswiederherstellung nach Neuladen oder garantierte Ereigniszustellung.

## Rollen und Ablauf

| Aktion | Owner | Angenommenes Member | Eingeladen / Außenstehend |
|---|---|---|---|
| Inhalt lesen und Artikel pflegen | Ja | Ja | Nein |
| Name, Einladungen und Mitglieder verwalten | Ja | Nein | Nein |
| Eigentum an bestehendes Mitglied übertragen | Ja | Nein | Nein |
| Gesamte Liste löschen | Ja | Nein | Nein |
| Eigene Einladung beantworten | Nur eigene | Nur eigene | Nur eigene |
| Liste verlassen | Erst Eigentum übertragen oder löschen | Ja | Nicht Mitglied |

Anlage erzeugt eine Liste mit Owner. Einladung allein gewährt keinen Inhalt; Annahme erzeugt Mitgliedschaft. Artikel werden unabhängig versioniert, Listenverwaltung verwendet die administrative Version. Textschutz gilt 15 Sekunden ohne Verlängerung; Wiederherstellung fünf Sekunden ab ursprünglicher Löschung. Identische Wiederholungen behalten Operations-ID und Nutzlast. Nach Rechteentzug werden auch Wiederholungen abgewiesen.

## Ansichten, Stories und Daten

| Ansicht | Story-Entwürfe | Daten / Interaktion |
|---|---|---|
| [WF-08](wireframes/SHARED-SHOPPING.md#wf-08--einkaufslisten-wählen) | US-09, US-10 | Listenname, Rolle, Anzahl, Vorschau und eigene Einladungen |
| [WF-09](wireframes/SHARED-SHOPPING.md#wf-09--gemeinsam-einkaufen) | US-11 bis US-13 | Artikeltext, gekauft, Version, Bearbeiter und Ablaufzeit |
| [WF-10](wireframes/SHARED-SHOPPING.md#wf-10--mitglieder-verwalten) | US-10, US-14 | Mitglieder, Einladungen und administrative Aktionen |

[Story-Kriterien](user-stories/SHARED-SHOPPING.md) · [API-Zuordnung](SHARED-SHOPPING-API.md) · [Betrieb und Konsistenz](../shared-shopping-lists.md) · [Main-Prüfbericht](../verification/shared-shopping-main.md).

## Prüfung und Veröffentlichung

Lokale SQLite-, HTTP-, SignalR- und Browsernachweise liegen vor. PostgreSQL-Produktivbetrieb, physische Geräte und endgültige Story-Abnahme wurden dabei nicht neu geprüft. Eine API-Instanz; Benachrichtigungen werden durch autorisierte Leseabfragen ergänzt.

- [ ] Umfang, Prioritäten und Kriterien prüfen.
- [ ] Manuelle Zwei-Konten-Abnahme und Geräteprüfung ergänzen.
- [ ] Wiki-/Issue-Entwürfe vor späterer Veröffentlichung mit dem Live-Stand abgleichen ([Ablauf](wiki/README.md)).
