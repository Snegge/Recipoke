# User Stories: gemeinsame Einkaufsliste

**Entwürfe für Review und spätere Issue-Anlage**, keine bereits abgenommenen Stories. Parent: [EPIC-03 / #12](https://gitlab.rlp.net/mab-ws2026/recipoke/-/issues/12). Vorschlagslabels: `story`, `extension`, `priority:P2`, `area:shopping`, `verification:pending`. SL-IDs sind stabile Dokumentations-IDs, keine GitLab-IIDs. Tests und Grenzen stehen im [Prüfbericht](../../verification/shared-shopping-main.md).

## SL-01 – Eine eigene Einkaufsliste anlegen und wiederfinden

Als angemeldete Person möchte ich benannte Listen mit einer Vorschau sehen und eine eigene Liste anlegen, damit ich Einkäufe getrennt organisieren kann. **WF-08**, Voraussetzung: aktives Konto.

- [ ] Eine gültige neue Liste erscheint mit mir als Owner in der Übersicht.
- [ ] Leerer Name oder mehr als 100 Zeichen wird nicht gespeichert; der eingegebene Text bleibt korrigierbar.
- [ ] Die Übersicht zeigt nur zugängliche Listen mit offenen/gekauften Anzahlen und Vorschau; fremde Listen sind nicht sichtbar.
- [ ] Öffnen führt zu `/shopping-lists/{id}`; eine ungewisse Anlage kann ohne Duplikat mit derselben Operations-ID wiederholt werden.

## SL-02 – Eine Einladung bewusst annehmen

Als Owner möchte ich ein vorhandenes aktives Konto einladen; als eingeladene Person möchte ich zustimmen oder ablehnen, damit gemeinsamer Zugriff bewusst entsteht. **WF-08/WF-10**, benötigt SL-01.

- [ ] Nur der Owner kann per Benutzername einladen und eine offene Einladung widerrufen.
- [ ] Eine offene Einladung allein erlaubt keinen Inhaltszugriff.
- [ ] Annahme macht die Person zum Member; Ablehnung gewährt keinen Zugriff.
- [ ] Eine fremde oder widerrufene Einladung kann nicht angenommen werden; Cookbook- oder Administratorrechte umgehen diese Grenze nicht.

## SL-03 – Gemeinsam Einträge ergänzen und abhaken

Als Mitglied möchte ich Textartikel ergänzen und als gekauft markieren, damit alle wissen, was noch fehlt. **WF-09**, benötigt SL-01/SL-02.

- [ ] Owner und Member können gültigen Freitext bis 500 Zeichen ergänzen; leere Eingaben werden abgewiesen.
- [ ] Gleichzeitig neu angelegte unterschiedliche Einträge bleiben beide erhalten.
- [ ] Abhaken verschiebt den Eintrag in „Gekauft“, erneutes Umschalten macht ihn wieder offen; er wird nicht gelöscht.
- [ ] Andere Mitglieder sehen Änderungen nach Invalidierung/Refresh; Fokus bleibt bei Tastaturbedienung an einer erreichbaren Aktion.
- [ ] Dieselbe ungewisse Aktion erzeugt beim Retry keine zweite Wirkung. Bewusst erneut eingegebener gleicher Text ist dagegen ein neuer Artikel.

## SL-04 – Einen Artikel ohne stilles Überschreiben bearbeiten

Als Mitglied möchte ich einen Artikel kurz für meine Bearbeitung schützen, damit parallele Änderungen nicht verloren gehen. **WF-09**, benötigt SL-03.

- [ ] Textbearbeitung reserviert nur den betroffenen Eintrag; andere Einträge bleiben nutzbar.
- [ ] Andere Personen sehen Bearbeitung/Ablaufzeit und können diesen Eintrag während des Schutzes nicht bearbeiten, abhaken oder entfernen.
- [ ] Enter oder Fokusverlust speichert mit passender Version und Reservierung.
- [ ] Nach 15 Sekunden läuft der Schutz ohne automatische Verlängerung ab. Mein Text bleibt erhalten; vor erneutem Schutz prüfe ich den aktuellen Stand.
- [ ] Konflikt, Rechteverlust oder entfernte Liste überschreibt den Server nicht; nicht gespeicherter Text bleibt kopierbar. Neuladen ist keine Entwurfs-Wiederherstellung.

## SL-05 – Entfernen kurz rückgängig machen

Als Mitglied möchte ich einen versehentlich entfernten Artikel kurz wiederherstellen, damit ein Fehlklick korrigierbar ist. **WF-09**, benötigt SL-03.

- [ ] Ein autorisiertes Entfernen berücksichtigt Version und fremde Reservierung.
- [ ] Die Oberfläche bietet fünf Sekunden Rücknahme; Wiederherstellung referenziert die ursprüngliche Löschoperation.
- [ ] Ein verspäteter Retry des Löschens entfernt einen bereits wiederhergestellten Eintrag nicht erneut.
- [ ] Nach Ablauf wird kein dauerhafter Papierkorb versprochen; die gelöschte Gesamtliste wird durch Artikel-Undo nicht wieder angelegt.

## SL-06 – Mitglieder und Lebenszyklus verwalten

Als Owner möchte ich Name, Mitglieder und Eigentum verwalten; als Member möchte ich austreten können. **WF-10**, benötigt SL-02.

- [ ] Nur der Owner benennt um, entfernt andere Mitglieder oder überträgt Eigentum an ein bestehendes Mitglied.
- [ ] Ein Member kann selbst austreten. Der Owner überträgt vorher das Eigentum oder löscht die Liste bewusst.
- [ ] Gesamtlöschen verlangt eine abbrechbare Bestätigung; eine aktive Artikelreservierung verhindert diese Owner-Aktion nicht.
- [ ] Nach Entzug/Löschen können Betroffene weder lesen noch schreiben. Die Oberfläche erhält ungespeicherten Text zum Kopieren und erklärt den Zugriffsverlust.
- [ ] Tastaturfokus, beschriftete Aktionen, lange Texte und mobile Breite werden in der manuellen Abnahme geprüft; physische Geräte sind noch offen.

## Noch gemeinsam zu entscheiden

Formulierungen und Priorisierung im Modul, endgültige Story-Aufteilung, manuelle Abnahmeverantwortliche und gewünschte Produkttexte. Rezeptübernahme, Mengenaggregation und Offline-Schreiben sind getrennte spätere Anforderungen und keine unerfüllten Kriterien dieser vorhandenen Textlisten-Stories.
