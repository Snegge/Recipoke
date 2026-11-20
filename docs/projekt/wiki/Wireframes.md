# Wireframes

Stand: 20.11.2026. **Entwurf zur Prüfung, noch nicht gemergt.** Fünf Core-Hauptansichten und zwei Dialogzustände decken US-01 bis US-08 ab; drei weitere Shopping-Ansichten ergänzen US-09 bis US-14. Grundlage der Core-Ansichten ist das lokale Angular-Frontend einschließlich der vorhandenen, noch nicht veröffentlichten Änderungen vom 19.11.2026. Die Shopping-Ansichten basieren auf dem geprüften Main-Stand vom 20.11.2026.

**D** = Backend-Daten in der Anzeige · **E** = Eingabe/Auftrag an das Backend (auch GET-Parameter) · **L** = nur lokal oder Navigation. Die Nummern gelten jeweils innerhalb eines Bildes. `*` kennzeichnet Pflichtfelder; Mengen sind bei `toTaste` leer zulässig.

Mobil: 390 px Inhaltsbreite mit Scrollen, Kochbücher zweispaltig; Desktop-Schema rechts. Synthetische Daten und Platzhalter, deutsche Beschriftung. Entwürfe, keine Anwendungs-Screenshots.

## WF-01 – Anmelden

**Story:** [US-01](../user-stories/CORE.md). Route: `/login`.

![WF-01: Anmeldeformular mit Benutzername, Passwort und markiertem Login-Auftrag](../wireframes/WF-01.png)

| Marker | Anzeige / Übertragung |
|---|---|
| D1 | Generischer Serverfehler; nach Erfolg bestätigt `GET /api/auth/me` die Sitzung. Die Identität erscheint erst im geschützten Bereich. |
| E1 | Anmelden → `POST /api/auth/login` mit `{username, password}`. Leere Pflichtfelder senden nichts. |
| L1 | Passwort anzeigen/verbergen. Erfolg führt zur Kochbuchauswahl oder zum erlaubten internen Rücksprungziel. |

Desktop: zentriertes Formular, maximal 440 px. Anmeldung ohne Registrierung oder Passwortreset. Beschäftigt: Submit gesperrt; Fehler bleibt am Formular.

## WF-02 – Kochbuch wählen

**Stories:** [US-02](../user-stories/CORE.md), [US-01](../user-stories/CORE.md) für Abmelden im Menü. Route: `/cookbooks`.

![WF-02: Zweispaltige Kochbuchauswahl und Ausschnitt des mobilen Menüs mit Logout](../wireframes/WF-02.png)

| Marker | Anzeige / Übertragung |
|---|---|
| D1 | `GET /api/cookbooks`: `id`, `name`, `role`, `recipeCount`, `imageUrl`; `description` nur in der Desktop-Karte. Cover optional über `/api/cookbooks/{cookbookId}/image`. |
| D2 | `GET /api/auth/me`: `displayName`, `username` im mobilen Menü. |
| E1 | Abmelden → `POST /api/auth/logout` mit `{}`. Netzfehler nicht als bestätigtes Sitzungsende ausgeben. |
| L1 | Karte öffnet `/cookbooks/{cookbookId}/recipes`; Zielguard liest `GET /api/cookbooks/{cookbookId}`. Kein Auswahl-Schreibzugriff. |

Desktop: vier Karten, bis 1000 px drei; mobil unter 600 px zwei. Fehlendes Bild → Platzhalter. Leere Sammlung und Ladefehler getrennt; letzterer mit „Erneut laden“. Erstellen, Einladungen und Mitgliedermenüs sind vorhandene Erweiterungen außerhalb dieses Core-Ausschnitts.

## WF-03 – Rezepte finden

**Stories:** [US-03](../user-stories/CORE.md), Kontext und Rechte aus [US-02](../user-stories/CORE.md). Route: `/cookbooks/:cookbookId/recipes`.

![WF-03: Rezeptsuche, Trefferkarte und Seitennavigation mit Daten- und Anfrage-Markern](../wireframes/WF-03.png)

| Marker | Anzeige / Übertragung |
|---|---|
| D1/D2 | `GET /api/cookbooks/{cookbookId}/recipes`: `total`, `items[].id/title/description/servings/imageUrl/updatedAtUtc`. Bilder optional über den Bildendpunkt. Kontextname/Rolle in der Desktop-Überschrift aus dem Kochbuch-GET. |
| E1/E2 | Derselbe GET mit `search`, `page`, `pageSize=12`. Suche nach 250 ms Pause, neue Suche setzt Seite 1. Blättern sendet neue Seite plus aktuelle Suche; nur bei mehr als zwölf Treffern. |
| L1/L2 | „Anlegen“ → WF-04, Karte → WF-05; kein Schreibzugriff. Viewer sehen keine Anlegen-Aktion. |

Mobil eine Karten-Spalte, ab 600 px zwei, ab 850 px drei. Leerer Bestand, keine Suchtreffer und Ladefehler erhalten jeweils passende Rückmeldungen; Suche leeren bzw. erneuter GET sind möglich.

## WF-04 – Rezept erfassen oder bearbeiten

**Stories:** [US-04](../user-stories/CORE.md), [US-06](../user-stories/CORE.md), [US-07](../user-stories/CORE.md). Routen: `/cookbooks/:cookbookId/recipes/new` und `/cookbooks/:cookbookId/recipes/:id/edit`.

![WF-04: Scrollbarer Rezepteditor mit Grunddaten, Foto, Zutaten, Schritten und Sticky-Speichern-Leiste](../wireframes/WF-04.png)

| Marker | Anzeige / Übertragung |
|---|---|
| D1/D2 | `GET /api/units` liefert `code/label/milliliters`. Bei Bearbeitung: Rezept-GET inklusive `version` und bestehendes Foto. Der gleiche Editor ist bei Neuanlage zunächst leer. |
| E1–E3 | `title`, `description`, `servings`, `sourceUrl`, `ingredients[{name,quantity,unit,note}]`, `steps[]`. Mengen sind Strings; Zutaten/Schritte behalten ihre Reihenfolge. |
| E4 | Speichern: `POST /api/cookbooks/{cookbookId}/recipes` für Neuanlage, sonst `PUT /api/cookbooks/{cookbookId}/recipes/{id}` mit zusätzlichem `expectedVersion`. |
| E4 + L1 | Erst nach erfolgreichem Textspeichern: ggf. `PUT /api/cookbooks/{cookbookId}/recipes/{id}/image` mit rohen Bildbytes und `Content-Type`, oder `DELETE` auf denselben Bildpfad. Beide mit `If-Match` der zuletzt bestätigten Version. |
| L1/L2 | Fotoauswahl, Größenanpassung, Entfernen vormerken, Zutaten-Schnelleingabe und Zeilenbearbeitung bleiben bis Speichern lokal. Kein Upload allein durch Dateiauswahl. |

Mobil: Felder untereinander, Portionen/Quelle nebeneinander; Speichern bleibt am unteren Viewportrand sichtbar. Die lange Zeichnung entfaltet den Scrollinhalt. Ab 850 px: Grunddaten plus 260-px-Fotospalte; Formular maximal 1040 px. Import-Einstieg ist als EPIC-01 ausgeblendet. Bei ungültigen Feldern ist Speichern gesperrt; bei Fehlern bleibt der Entwurf erhalten. Textteilerfolg mit Fotofehler erzeugt bei Wiederholung kein zweites Rezept. Konflikt → WF-06; Rechteverlust → Entwurf kopierbar, Speichern gesperrt.

## WF-05 – Rezept lesen und kochen

**Stories:** [US-05](../user-stories/CORE.md), Fotoanzeige [US-07](../user-stories/CORE.md); Einstiege für [US-06](../user-stories/CORE.md) und [US-08](../user-stories/CORE.md). Route: `/cookbooks/:cookbookId/recipes/:id`.

![WF-05: Rezeptdetail mit Foto, lokalen Portionen und Häkchen sowie geordneten Kochschritten](../wireframes/WF-05.png)

| Marker | Anzeige / Übertragung |
|---|---|
| D1–D4 | `GET /api/cookbooks/{cookbookId}/recipes/{id}`: `title`, `description`, `sourceUrl`, Basis-`servings`, `ingredients`, `steps`, `imageUrl`; `id/version` bleiben Aktionskontext. Optional Foto-GET auf `/image`. |
| L1–L3 | Quelle öffnet externen Tab. Bearbeiten navigiert zu WF-04; Löschen öffnet WF-07. Beide Schreib-Einstiege nur für Owner/Editor. Noch kein Schreibzugriff. |
| L4/L5 | Zielportionen 1–1000 und Zutatenhäkchen sind lokal. Mengen skalieren nur in der Ansicht; nicht skalierbare Mengen behalten den Originalwert. Keine Backend-Eingabe durch Kochen. |

Mobil: Kopf, optionale Quelle, Aktionen, optionales Foto, Zutaten, Schritte. Ab 850 px Kopf/Foto (42 %) und darunter Zutaten (35 %)/Schritte nebeneinander. Defektes Foto blockiert das Rezept nicht; ein nicht verfügbares Rezept zeigt Retry/Zugang.

## WF-06 – Änderungskonflikt prüfen

**Stories:** [US-06](../user-stories/CORE.md), [US-07](../user-stories/CORE.md). Dialogzustand von WF-04, keine eigene Route.

![WF-06: Vergleich zwischen lokalem Entwurf und Serverstand mit expliziter Auswahl ohne sofortiges Speichern](../wireframes/WF-06.png)

| Marker | Anzeige / Übertragung |
|---|---|
| D1 | Nach Versionskonflikt aktuelles Rezept per GET laden: Felder, Zutaten, Schritte, Foto und `version`. Lokaler Entwurf bleibt erhalten. |
| L1/L2 | Auswahl lokal/Server je Feld; Zutaten und Schritte jeweils als vollständiger geordneter Abschnitt. Übernehmen ändert nur den Entwurf; Abbrechen erhält ihn ebenfalls. |
| E1 | Kein Schreibzugriff im Dialog. Erst erneutes Speichern in WF-04 sendet die Auswahl mit geprüfter `expectedVersion`; anschließende Fotoaktion nutzt `If-Match`. |

Mobil bis 600 px Vergleich untereinander; darüber nebeneinander. Nur der Titelvergleich ist vollständig gezeichnet, die übrigen Vergleiche sind platzsparende Platzhalter für denselben Aufbau, keine neue Accordion-Funktion. Dialoginhalt scrollt. Ohne Berechtigung bleibt der lokale Entwurf kopierbar, Speichern ist gesperrt.

## WF-07 – Löschen bestätigen

**Story:** [US-08](../user-stories/CORE.md). Dialogzustand von WF-05, keine eigene Route.

![WF-07: Löschdialog mit Rezeptname, Abbrechen und explizitem versionierten Delete-Auftrag](../wireframes/WF-07.png)

| Marker | Anzeige / Übertragung |
|---|---|
| D1 | Rezepttitel aus dem geladenen Stand; Hinweis auf dauerhafte Entfernung einschließlich Foto, Zutaten und Schritten. |
| E1 | Erst bestätigen: `DELETE /api/cookbooks/{cookbookId}/recipes/{id}`; `If-Match` aus angezeigter `version`, kein Body. |
| L1 | Öffnen/Abbrechen senden nichts. Erfolg → Liste. Versionskonflikt → Rezept erneut laden und vor einem weiteren Versuch erneut bestätigen. |

Dialog: Viewport minus 32 px, maximal 420 px breit; zentrale Warnung, getrennte Abbruch-/Löschaktionen. 401/403/404 sperren weitere Mutationen; andere Fehler bleiben sichtbar.

## Entwurfsvorschläge

Die bestehenden Vorschläge bleiben offen und sind **nicht als bereits vorhandene Funktionen eingezeichnet**:

| ID | Noch offene Ergänzung |
|---|---|
| UX-01 | Permanenter verständlicher Rollenhinweis auch in der mobilen Rezeptliste. |
| UX-02 | Feldnahe Fehlermeldung für ungültige Zielportionen und Hinweis „nur Anzeige“. |
| UX-03 | Getrennt sichtbare Text-/Foto-Speicherphasen und dauerhafter Teilerfolgsstatus. |

## Quellen und Bearbeitung

Kernansichten: Frontend `20e3b64` mit lokalen Änderungen vom 19.11.2026; Templates, Styles, Services, Modelle und vorhandene Screenshots geprüft ([Quellen](../nachweise/QUELLEN.md)). Einkaufslisten: geprüfter Main-Stand vom 20.11.2026. SVGs sind editierbare Originale ohne externe Schriften/Bilder/Skripte; PNGs wurden mit Chrome gerendert und visuell geprüft. Keine neue Funktionsabnahme.

## WF-08 – Einkaufslisten wählen

**Stories:** [US-09, US-10](../user-stories/SHARED-SHOPPING.md). Route: `/shopping-lists`.

![WF-08: Listenübersicht mit Vorschau, eigenen Einladungen und Formular zur Listenanlage](../wireframes/WF-08.png)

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

![WF-09: Gemeinsame Artikelliste mit Reservierungsanzeige, Purchased-Sektion und Rücknahme](../wireframes/WF-09.png)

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

![WF-10: Owner-Einstellungen mit Mitgliedern, offenen Einladungen und Löschbestätigung](../wireframes/WF-10.png)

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

Die zusätzlichen SVG-/PNG-Dateien liegen neben den vorhandenen [Core-Wireframes](../wireframes/README.md). Shopping-API: [API-16 bis API-35](API-Entwurf.md).
