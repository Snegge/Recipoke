# Gemeinsam eine Einkaufsliste führen

**Review-Entwurf, 20.11.2026.** Ergänzung zu [EPIC-03 / Issue #12](https://gitlab.rlp.net/mab-ws2026/recipoke/-/issues/12). Die gemeinsame Textliste ist bereits implementiert und in den aktuellen Main-Ständen enthalten. Diese Unterlagen erweitern die Beschreibung und die Abnahmekriterien; sie machen die Erweiterung nicht nachträglich zum verpflichtenden Rezept-Core.

## Nutzen und Umfang

Zwei oder mehr Personen planen einen Einkauf in einer gemeinsamen Liste. Beide sehen offene und gekaufte Einträge, können ergänzen und abhaken und vermeiden gegenseitiges Überschreiben beim Bearbeiten. Die Listen sind unabhängig von Kochbüchern: Ein Kochbuchzugriff oder ein Administratorkonto gewährt keine Listenrechte.

Vorhanden: Listenübersicht mit Vorschau, Liste erstellen, akzeptierte Einladungen, Bearbeiten/Abhaken/Entfernen von Freitext, kurze Rücknahme, Mitgliederverwaltung, Eigentumsübertragung und kontrolliertes Löschen. Nicht vorhanden: Übernahme aus Rezepten, Mengen-/Einheitenaggregation, dauerhafte Offline-Warteschlange, Wiederherstellung eines Entwurfs nach Neuladen und garantierte Echtzeit-Zustellung.

## Rollen und Ablauf

| Aktion | Owner | Angenommenes Member | Eingeladen / Außenstehend |
|---|---|---|---|
| Inhalt lesen, Eintrag hinzufügen/bearbeiten/abhaken/entfernen | Ja | Ja | Nein |
| Name ändern, einladen, Einladung widerrufen, Mitglied entfernen | Ja | Nein | Nein |
| Eigentum an bestehendes Mitglied übertragen | Ja | Nein | Nein |
| Gesamte Liste nach Bestätigung löschen | Ja | Nein | Nein |
| Eigene Einladung annehmen/ablehnen | Bei eigener Einladung | Bei eigener Einladung | Nur eigene Einladung |
| Liste verlassen | Erst Eigentum übertragen oder Liste löschen | Ja | Nicht Mitglied |

1. Unter `/shopping-lists` eine benannte Liste anlegen und öffnen.
2. Im Tab **Settings** ein vorhandenes aktives Konto per Benutzername einladen. Erst die Annahme gewährt Inhaltszugriff.
3. Im Tab **List** Einträge ergänzen. Enter oder Fokusverlust speichert die Textbearbeitung; gekaufte Einträge bleiben in einer eigenen Sektion sichtbar.
4. Eine Bearbeitungsreservierung schützt genau einen Eintrag für **15 Sekunden ohne Verlängerung**. Andere Einträge bleiben bearbeitbar. Nach Ablauf bleibt der lokale Text erhalten; aktuellen Stand prüfen und Schutz ausdrücklich neu erwerben.
5. Nach Entfernen bietet die Oberfläche **fünf Sekunden Undo**. Ein Retry derselben Aktion verwendet dieselbe Operations-ID und denselben Payload, damit eine verlorene Antwort keine zweite Wirkung auslöst.
6. Bei Rechteverlust oder Löschen der Liste werden weitere Schreibaktionen gesperrt. Nicht gespeicherter Text bleibt zum Kopieren sichtbar; daraus entsteht kein Offline-Modus.

## Ansichten, Stories und Daten

| Ansicht | Story-Entwürfe | Daten / Interaktion |
|---|---|---|
| [WF-08: Übersicht](wireframes/SHARED-SHOPPING.md#wf-08--übersicht-und-einladungen) | SL-01, SL-02 | Name, Rolle, offene/gekaufte Anzahl, Vorschau, eigene Einladungen |
| [WF-09: gemeinsame Liste](wireframes/SHARED-SHOPPING.md#wf-09--gemeinsame-liste) | SL-03, SL-04, SL-05 | Eintragstext, Purchased, Version, EditingBy, Ablaufzeit; lokale Entwürfe/Undo |
| [WF-10: Mitglieder und Einstellungen](wireframes/SHARED-SHOPPING.md#wf-10--mitglieder-und-einstellungen) | SL-02, SL-06 | Mitglieder und Rollen, offene Einladungen, Umbenennen, Übertragen, Verlassen/Löschen |

Die [sechs User-Story-Entwürfe](user-stories/SHARED-SHOPPING.md) enthalten prüfbare Akzeptanzkriterien. Sie besitzen bewusst noch keine erfundenen GitLab-Issue-IDs. [API-Zuordnung](SHARED-SHOPPING-API.md), [technischer Betriebsleitfaden](../shared-shopping-lists.md) und [aktueller Prüfbericht](../verification/shared-shopping-main.md) ergänzen diese Produktsicht.

## Aktualisierung und Betriebsgrenzen

Schreiben erfolgt über HTTP; SignalR mit LongPolling sendet nur Invalidierungen. Der Client liest autorisierte Daten neu bei Ereignissen, Öffnen, Fokus, Reconnect und alle 30 Sekunden, solange sichtbar. Eine Verbindungsanzeige garantiert nicht die Zustellung jedes Ereignisses. Ein veralteter Stand darf nicht durch blindes Wiederholen mit einer neuen Version überschrieben werden.

SQLite und PostgreSQL verwenden auf Main denselben fachlichen Shopping-Ablauf. PostgreSQL erhält die spätere zentrale Schreibtransaktion mit Advisory Lock; das ist eine Implementierungsweiterentwicklung gegenüber dem Feature-Branch, keine neue Shopping-Funktion. Die neuen Laufzeitnachweise betreffen lokale SQLite-Instanzen. PostgreSQL/Produktionsdeployment, echte Telefone und horizontale Skalierung wurden dabei nicht neu abgenommen. Die In-Memory-Abonnements unterstützen weiterhin eine API-Instanz.

## Review und spätere Veröffentlichung

- [ ] Umfang und Formulierungen mit dem Modulauftrag abgleichen; EPIC-03 bleibt Erweiterung.
- [ ] Stories/Abnahmekriterien ergänzen und gegebenenfalls als Unter-Issues zu #12 anlegen.
- [ ] Wireframes einschließlich Konflikt-/Zugriffsverlustzuständen prüfen.
- [ ] Nach Review die vorbereiteten [Wiki-Seiten](wiki/README.md) und den [Issue-#12-Entwurf](user-stories/EPIC-03.md) veröffentlichen.
- [ ] Manuelle Zwei-Personen-Abnahme auf echten Geräten durchführen, bevor eine Gerätefreigabe behauptet wird.

Dieser Branch und sein Draft-MR werden nicht automatisch gemergt. Wiki und bestehende Issues bleiben bis zur gesonderten Veröffentlichung unverändert.
