# Wireframes – Gemeinsame Einkaufsliste

Stand: 20.11.2026. **Entwurf zur Prüfung, noch nicht gemergt.** Drei zusätzliche Ansichten decken US-09 bis US-14 der Erweiterung EPIC-03 ab. Grundlage ist der geprüfte Main-Stand; Anwendungscode wurde nicht verändert.

**D** = Backend-Daten in der Anzeige · **E** = Eingabe/Auftrag an das Backend · **L** = nur lokal oder Navigation. Die Nummern gelten jeweils innerhalb eines Bildes. `*` kennzeichnet Pflichtfelder.

Mobil: 390 px Inhaltsbreite mit Scrollen; Desktop-Schema rechts. Synthetische Daten, deutsche Beschriftung und Gestaltung wie WF-01 bis WF-07. Entwürfe, keine Anwendungs-Screenshots.

## WF-08 – Einkaufslisten wählen

**Stories:** [US-09, US-10](../user-stories/SHARED-SHOPPING.md). Route: `/shopping-lists`.

![WF-08: Listenübersicht mit Vorschau, eigenen Einladungen und Formular zur Listenanlage](WF-08.png)

| Marker | Anzeige / Übertragung |
|---|---|
| D1 | `GET /api/shopping-lists` (API-16): `id`, `name`, `role`, `version`, `preview`, `activeCount`, `purchasedCount`. Keine Inhalte fremder Listen. |
| D2 | `GET /api/shopping-list-invitations` (API-18): eigene Einladungen mit `id`, `listId`, `listName`, `ownerDisplayName`, `listVersion`. |
| E1 | Einladung beantworten → API-20 mit `accept`, `expectedVersion`, `operationId`. Annahme schafft Mitgliedschaft; davor kein Inhaltszugriff. |
| E2 | Liste anlegen → API-17 mit `listId`, `name`, `operationId`. Name maximal 100 Zeichen; leere Eingaben senden keinen erfolgreichen Auftrag. |
| L1 | Karte öffnet `/shopping-lists/{listId}`; Ziel lädt API-22. Die Auswahl selbst ist kein Schreibzugriff. |

Desktop: Übersicht mit Vorschaukarten und Einladungen; neue Liste unter dem Bestand. Leerer Bestand, Ladefehler und ungewisse Anlage werden getrennt dargestellt. Ein Wiederholung behält dieselbe Operations-ID und denselben Nutzlast.

## WF-09 – Gemeinsam einkaufen

**Stories:** [US-11, US-12, US-13](../user-stories/SHARED-SHOPPING.md). Route: `/shopping-lists/:listId`, Tab **List**.

![WF-09: Gemeinsame Artikelliste mit Reservierungsanzeige, Purchased-Sektion und Rücknahme](WF-09.png)

| Marker | Anzeige / Übertragung |
|---|---|
| D1 | API-22: `name`, `role`, `version`, `items[]`, `members[]`; Artikel mit `id`, `text`, `purchased`, `version`. Offene und gekaufte Einträge bleiben getrennt sichtbar. |
| D2 | `items[].editingBy` und `reservationExpiresAtUtc`: 15 Sekunden Schutz ohne automatische Verlängerung. Andere Einträge bleiben bearbeitbar. |
| E1 | Artikel ergänzen → API-23 mit `id`, `text` (maximal 500 Zeichen), `operationId`. |
| E2 | Reservieren → API-24 mit `token`, `expectedVersion`; Text speichern → API-25 mit Text, Token, Version und Operations-ID; freigeben → API-26. Enter/Fokusverlust speichert. |
| E3 | Gekauft umschalten → API-27 mit `purchased`, `expectedVersion`, `operationId`. Kein Löschen des Artikels. |
| E4 | Entfernen → API-28 mit `If-Match`, `X-Operation-Id`; fünf Sekunden Rücknahme → API-29 mit `deletionOperationId`, neuer `operationId`. |
| L1 | Liste / Einstellungen wechseln innerhalb derselben Route. Die reine Tabwahl ist kein Schreibauftrag. |

Desktop: dieselben Tabs mit breiterer Listenfläche. Bei Ablauf/Versionskonflikt bleibt der Entwurf erhalten; erst Stand prüfen und Schutz ausdrücklich neu erwerben. Bei Rechteverlust oder entfernter Liste keine weiteren Schreibzugriffe, Text kopierbar halten. Fokus nach Abhaken/Entfernen bleibt erreichbar. Kein Offline-Schreiben.

## WF-10 – Mitglieder verwalten

**Stories:** [US-10, US-14](../user-stories/SHARED-SHOPPING.md). Route: `/shopping-lists/:listId`, Tab **Settings**.

![WF-10: Owner-Einstellungen mit Mitgliedern, offenen Einladungen und Löschbestätigung](WF-10.png)

| Marker | Anzeige / Übertragung |
|---|---|
| D1 | API-22: `members[].userId`, `username`, `displayName`, `role`. Owner und Member sehen ihre zugängliche Liste. |
| D2 | API-22: offene `invitations[]` nur für den Owner. Noch keine angenommene Mitgliedschaft. |
| E1 | Name ändern → API-30 mit `name`, `expectedVersion`, `operationId`. |
| E2 | Einladen → API-19 mit `username`, `expectedVersion`, `operationId`; nur vorhandene aktive Konten. |
| E3 | Mitglied entfernen → API-31 mit Versions-/Operationsheader; Eigentum übertragen → API-33 mit `newOwnerUserId`, Version und Operations-ID. Member-Austritt über API-32. |
| E4 | Offene Einladung widerrufen → API-21 mit `If-Match`, `X-Operation-Id`. |
| E5 | Gesamtlöschen nach Bestätigung → API-34 mit `If-Match`, `X-Operation-Id`; aktive Artikelreservierungen verhindern diese Owner-Aktion nicht. |
| L1 | Tab und Bestätigungsdialog öffnen/abbrechen; kein Löschen vor Bestätigung. |

Desktop: dieselben Einstellungen in breiterer Fläche; Löschbestätigung als Dialog. Member sehen keine Owner-Verwaltung, können selbst austreten. Owner übertragen vorher Eigentum oder löschen die Liste. Nach Entzug stoppen andere Clients weitere Zugriffe; ungespeicherter Text bleibt kopierbar. Abbrechen und bestätigende Aktion müssen per Tastatur erreichbar bleiben.

## Quellen und editierbare Dateien

Die SVGs neben den PNGs sind die editierbaren Originale. Keine externen Fonts, Bilder oder Skripte sind eingebettet. PNGs wurden mit installiertem Chrome aus den SVGs gerendert und visuell geprüft. Das Zeichnungsschema bleibt unverändert.

[API-Entwurf](../SHARED-SHOPPING-API.md) · [Priorisierter Backlog](../BACKLOG.md) · [Main-Prüfbericht](../../verification/shared-shopping-main.md)
