# User Stories: persönlicher Rezeptkreislauf

Überarbeitung von US-01 bis US-08 für RLP-Issues #1–#8, vor Veröffentlichung mit dem Live-Stand abgeglichen. Schema und IDs bleiben erhalten. Die Kriterien sind Abnahmevorgaben, kein neuer Laufzeitnachweis.


## US-01 – Persönlichen Zugang öffnen und beenden

**Story:** Ein Nutzer kann sich mit seinem bestehenden Konto anmelden und seine Sitzung wieder beenden.

**Nutzen:** Die persönliche Rezeptsammlung bleibt zugriffsgeschützt, auch an gemeinsam genutzten Geräten.

| Feld | Inhalt |
|---|---|
| Use-Case | [UC-01](../wiki/Vision.md) |
| Priorität / Labels | P0; `core`, `story`, `priority:P0`, `area:auth`, `verification:pending` |
| Entwicklungsstand | Fachlicher Implementierungspfad vorhanden; ergänzende UX-Vorschläge siehe unten |
| Prüfstatus | Statisch eingeordnet; aktuelle fachliche Abnahme offen |
| Geplante Ansichten / API | [WF-01, WF-02](../wireframes/README.md); API-01 bis API-03 |
| Voraussetzungen | Aktives eingeladenes Testkonto, fertiges Administrator-Setup; keine externe API und keine neuen Grafiken erforderlich |
| Abhängigkeiten | Keine andere Core-Story; Kontobereitstellung ist betriebliche Voraussetzung, erweitert in EPIC-04 |

### Umfang und Abgrenzung

Anmeldung, Sitzungsprüfung und Abmeldung eines bestehenden Kontos. Keine öffentliche Registrierung oder Passwortreset-Zustellung.

### Akzeptanzkriterien

- AK1: Gültige Zugangsdaten eines aktiven Kontos erzeugen eine Sitzung; `GET /api/auth/me` bestätigt die Identität.
- AK2: Leere/ungültige Anmeldedaten werden serverseitig abgewiesen; Benutzername höchstens 32 Zeichen. Clientvalidierung ersetzt diese Prüfung nicht.
- AK3: Falsches Passwort, unbekanntes oder deaktiviertes Konto erzeugen keine Sitzung und keine kontenverratende Fehlermeldung. Limit-/Netzfehler sind kein Erfolg.
- AK4: Geschützte Rezept-/Bildabfragen ohne gültige Sitzung liefern keine privaten Inhalte. Der Client verwendet ausschließlich erlaubte interne Rücksprungziele.
- AK5: Bestätigtes Logout beendet die aufrufende Sitzung; nachfolgende geschützte Anfragen scheitern. Eine verlorene Antwort belegt kein serverseitiges Ende.

### Anmerkungen: Details und Testfälle

| Eingaben / Ausgangslage | Aktion | Erwartetes Ergebnis |
|---|---|---|
| Aktives Testkonto | Login, danach me | 204; Identität in me |
| Leere Daten, falsches Passwort, unbekanntes/deaktiviertes Konto | Login direkt aufrufen | Ablehnung, keine Sitzung; generische Zugangsmeldung |
| Ohne Sitzung | Privates Rezept/Bild lesen | 401, keine Inhalte |
| Angemeldet | Logout, anschließend geschützten GET | Sitzung beendet, Zugriff abgewiesen |
| Unterbrochene Logout-Antwort | Zustand erneut prüfen | Kein bestätigter Erfolg behauptet |

**Ergänzende Clientreferenz:** Verdeckte Passworteingabe; leere Pflichtfelder verhindern den normalen Submit. Nach Login `/cookbooks` bzw. erlaubtes internes Ziel; fremde `returnUrl` wie `https://example.invalid/` nicht öffnen. Private Anzeige nach Logout leeren, Netzfehler sichtbar halten.

### Entwicklungsaufgaben

Sitzungs-, Fehler- und Widerrufsfälle mit synthetischen Konten prüfen; bestehende Authentifizierung wiederverwenden.

### Definition of Done

Abgeschlossen, wenn AK1–AK5 mit synthetischen Daten einschließlich Rechte-/Fehlerfällen belegt und fachlich freigegeben sind. Ergänzende Clientanforderungen separat prüfen. Abnahme offen.

### Offene Fragen

Testkonten und Laufzeitabnahme bereitstellen; keine echten Passwörter in Issues.

## US-02 – Das passende Kochbuch wählen

**Story:** Ein Nutzer kann seine zugänglichen Kochbücher überblicken und eines als Rezeptkontext öffnen.

**Nutzen:** Er findet seine Sammlung und erkennt, ob er darin lesen oder schreiben darf.

| Feld | Inhalt |
|---|---|
| Use-Case | [UC-02](../wiki/Vision.md) |
| Priorität / Labels | P0; `core`, `story`, `priority:P0`, `area:cookbooks`, `verification:pending` |
| Entwicklungsstand | Fachlicher Implementierungspfad vorhanden; ergänzende UX-Vorschläge siehe unten |
| Prüfstatus | Statisch eingeordnet; aktuelle fachliche Abnahme offen |
| Geplante Ansichten / API | [WF-02, WF-03](../wireframes/README.md); API-04, API-05, API-13; Sitzung API-02 |
| Voraussetzungen | Aktives Konto, persönliches Kochbuch aus bestehender Einladungsannahme; optionale Cover stammen aus vorhandener API |
| Abhängigkeiten | [US-01](https://gitlab.rlp.net/mab-ws2026/recipoke/-/work_items/1) |

### Umfang und Abgrenzung

Zugängliche Kochbücher mit Name, Beschreibung, Cover, Rezeptanzahl und Rolle abrufen. Erstellung, Teilen, Austritt und Löschung gehören zu EPIC-02.

### Akzeptanzkriterien

- AK1: Liste und Detail liefern nur eigene bzw. über angenommene Mitgliedschaft zugängliche Kochbücher. Globale Administration gewährt keinen Sonderzugriff.
- AK2: Detailabfrage verwendet die gewählte `cookbookId` und aktuelle Rechte. Owner/Editor dürfen schreiben, Viewer nur lesen.
- AK3: Ohne Cover bleibt das Kochbuch lesbar; ohne zugängliche Kochbücher liefert die Übersicht eine leere Sammlung statt eines erfundenen Kontexts.
- AK4: Nach Entzug liefert auch ein direkter Aufruf keine privaten Rezeptdaten. Fehlerantwort und erfolgreiche leere Sammlung bleiben unterscheidbar.

### Anmerkungen: Details und Testfälle

| Eingaben / Ausgangslage | Aktion | Erwartetes Ergebnis |
|---|---|---|
| A besitzt Alltag, B besitzt Privat ohne Freigabe | Übersicht als A lesen | Nur Alltag |
| Viewer im geteilten Kochbuch | Lesen und Schreiben direkt versuchen | Lesen erlaubt, Schreiben verweigert |
| Kein zugängliches Kochbuch / kein Cover | Übersicht lesen | Leeres Array bzw. null-Bild, kein erfundener Inhalt |
| Mitgliedschaft entzogen | Alte ID erneut abrufen | Kein privater Inhalt |

**Ergänzende Clientreferenz:** Platzhalter bei fehlendem/defektem Cover; Leerzustand und Ladefehler getrennt, Wiederholen lädt neu. Rechteverlust führt zur neuen Auswahl. UX-01: dauerhafter verständlicher Rollenhinweis in der mobilen Rezeptliste bleibt Vorschlag; kein neuer Endpunkt.

### Entwicklungsaufgaben

Kochbuchfilter, aktuelle Rollen und Bildzugriff prüfen; Anzeige verwendet vorhandene Antwortfelder.

### Definition of Done

Abgeschlossen, wenn AK1–AK4 mit synthetischen Daten einschließlich Rechte-/Fehlerfällen belegt und fachlich freigegeben sind. Ergänzende Clientanforderungen separat prüfen. Abnahme offen.

### Offene Fragen

UX-01 bleibt ergänzender Clientvorschlag; funktionale Abnahme offen.

## US-03 – Rezepte über Titel oder Zutat finden

**Story:** Ein Nutzer kann die Rezepte eines Kochbuchs durchsehen und über Titel oder Zutatenname suchen.

**Nutzen:** Er findet ein bekanntes Gericht oder eine Verwendung für eine vorhandene Zutat.

| Feld | Inhalt |
|---|---|
| Use-Case | [UC-02](../wiki/Vision.md) |
| Priorität / Labels | P0; `core`, `story`, `priority:P0`, `area:recipes`, `verification:pending` |
| Entwicklungsstand | Fachlicher Implementierungspfad vorhanden; ergänzende UX-Vorschläge siehe unten |
| Prüfstatus | Statisch eingeordnet; aktuelle fachliche Abnahme offen |
| Geplante Ansichten / API | [WF-03](../wireframes/README.md); API-06, API-09, Kontext API-02/API-05 |
| Voraussetzungen | Zugängliches Kochbuch; synthetische Rezepte für Such-/Seitenfälle; keine Drittanbieter |
| Abhängigkeiten | [US-02](https://gitlab.rlp.net/mab-ws2026/recipoke/-/work_items/2); Testdaten können über US-04 bereitgestellt werden |

### Umfang und Abgrenzung

Suche innerhalb eines Kochbuchs, sortiert nach Aktualisierung absteigend und bei Gleichstand ID. Keine globale Suche, Schritt-Volltextsuche, Kategorien oder neue Sortieroption.

### Akzeptanzkriterien

- AK1: Ergebnis und Gesamtzahl gehören ausschließlich zum angefragten zugänglichen Kochbuch.
- AK2: `search` bis 200 Zeichen findet Teiltreffer in Titel oder Zutatenname. `%` und `_` bleiben literale Zeichen; providerübergreifende Groß-/Kleinschreibungsfreiheit ist nicht zugesagt.
- AK3: `page` 1–100000 und `pageSize` 1–100 begrenzen die Abfrage; Gesamtzahl und Reihenfolge bleiben nachvollziehbar. Der Client verwendet 12 je Seite.
- AK4: Leere Sammlung und Suche ohne Treffer liefern erfolgreiche leere Ergebnisse; fehlende Suche liefert den ungefilterten Bestand. Transport-/Serverfehler sind keine leere Erfolgsliste.
- AK5: Ungültige Querywerte werden abgewiesen; Nichtberechtigte erhalten weder Karten noch Bildbytes.

### Anmerkungen: Details und Testfälle

| Eingaben / Ausgangslage | Aktion | Erwartetes Ergebnis |
|---|---|---|
| Tomatensuppe mit Tomate; Reisrezept | Tomate suchen | Nur passender Titel-/Zutatentreffer |
| 13 Rezepte | pageSize=12; Seiten 1 und 2 | 12 und 1 Eintrag, total=13 |
| Kein Prozentzeichen in Daten | % suchen | Keine Wildcard-Gesamtliste |
| Leerer Bestand / Suche ohne Treffer | GET | Leere items, korrekte Gesamtzahl |
| page=0, pageSize=101, search mit 201 Zeichen | Direkter GET | Validierungsfehler |

**Ergänzende Clientreferenz:** 250 ms Eingabepause vor Suche; neue Suche beginnt auf Seite 1. Karten zeigen Titel, Beschreibung, Bild und Basisportionen. Leerbestand, keine Treffer, Laden und Fehler unterscheidbar; Filter leeren und Wiederholen bleiben möglich.

### Entwicklungsaufgaben

Suchgrenzen, Literalbehandlung, Sortierung und Kochbuchfilter prüfen; Providerunterschiede dokumentieren.

### Definition of Done

Abgeschlossen, wenn AK1–AK5 mit synthetischen Daten einschließlich Rechte-/Fehlerfällen belegt und fachlich freigegeben sind. Ergänzende Clientanforderungen separat prüfen. Abnahme offen.

### Offene Fragen

Einheitlich case-insensitive Suche wäre ein gesonderter Auftrag.

## US-04 – Ein eigenes Rezept erfassen

**Story:** Ein Nutzer mit Schreibrecht kann ein Rezept mit Zutaten und geordneten Zubereitungsschritten speichern.

**Nutzen:** Ein bewährtes Gericht bleibt vollständig in seiner persönlichen Sammlung erhalten.

| Feld | Inhalt |
|---|---|
| Use-Case | [UC-03](../wiki/Vision.md) |
| Priorität / Labels | P0; `core`, `story`, `priority:P0`, `area:recipes`, `verification:pending` |
| Entwicklungsstand | Fachlicher Implementierungspfad vorhanden; ergänzende UX-Vorschläge siehe unten |
| Prüfstatus | Statisch eingeordnet; aktuelle fachliche Abnahme offen |
| Geplante Ansichten / API | [WF-04](../wireframes/README.md); API-07, API-10; Kontext API-02/API-05 |
| Voraussetzungen | Owner oder Editor eines bestehenden Kochbuchs; Einheitenliste aus vorhandener API; keine Drittanbieter |
| Abhängigkeiten | [US-02](https://gitlab.rlp.net/mab-ws2026/recipoke/-/work_items/2); optional Foto über US-07 |

### Umfang und Abgrenzung

Manuelle atomare Rezeptanlage mit `title`, `description`, `sourceUrl`, `servings`, `ingredients[]` und `steps[]`. Kochbuch kommt aus dem Pfad; kein Verschieben. Foto: US-07; Import: EPIC-01.

### Akzeptanzkriterien

- AK1: Titel 1–200 Zeichen, nicht nur Leerraum; ganze Portionen 1–1000; jeweils 1–100 Zutaten und Schritte. Jeder Schritt 1–4000 Zeichen, nicht leer.
- AK2: Beschreibung optional bis 4000 Zeichen; Quelle optional als absolute HTTP(S)-URL ohne Zugangsdaten, bis 2048 Zeichen.
- AK3: Zutat: Name 1–200, Notiz bis 300 Zeichen, gültiger Code aus `/api/units`. Menge als String bis 64 Zeichen: positive Zahl, Bruch oder aufsteigender Bereich 0.001–100000. `toTaste` verlangt exakt `quantity: ""`.
- AK4: Gültiger POST speichert Rezept und geordnete Zutaten/Schritte atomar und liefert ID/Version mit 201.
- AK5: Ungültige Werte, Viewer und Nichtmitglieder erzeugen auch bei direkten Anfragen kein Rezept und keine Teilanlage.
- AK6: Rezept-POST besitzt keinen Idempotenzschlüssel. Geht die Erfolgsantwort verloren, kann ein erneuter POST ein Duplikat erzeugen; vor Wiederholung Bestand prüfen.

### Anmerkungen: Details und Testfälle

| Eingaben / Ausgangslage | Aktion | Erwartetes Ergebnis |
|---|---|---|
| Tomatensuppe, servings=2, Tomate 200 g, Salz toTaste mit leerer Menge, zwei Schritte | POST als Owner | 201; ID/Version und Reihenfolge erhalten |
| Leerraumtitel, servings=0 oder keine Zutaten | POST | Ablehnung ohne Teilanlage |
| Mengen 1/2 und 3-4 | Speichern/Lesen | Strings erhalten |
| 4-3, unbekannte Einheit oder toTaste mit Menge 1 | POST | Validierungsfehler |
| Quelle https://name:pass@example.invalid/rezept | POST | Ablehnung |
| Viewer | POST | Kein Schreibzugriff |

**Ergänzende Clientreferenz:** Explizites Speichern; Felder bei Fehler erhalten, laufenden Doppelsubmit sperren und vor Verlassen eines Entwurfs nachfragen. Erfolg öffnet Detail. Lokale Validierung ergänzt die Serverprüfung.

### Entwicklungsaufgaben

Feldgrenzen, Reihenfolge, atomaren Fehlerfall und Rechte prüfen; keinen nicht vorhandenen Wiederholungsschutz zusagen.

### Definition of Done

Abgeschlossen, wenn AK1–AK6 mit synthetischen Daten einschließlich Rechte-/Fehlerfällen belegt und fachlich freigegeben sind. Ergänzende Clientanforderungen separat prüfen. Abnahme offen.

### Offene Fragen

Duplikatrisiko bei verlorener POST-Antwort bleibt; aktuelle Abnahme offen.

## US-05 – Nach Rezept kochen und Portionen anpassen

**Story:** Ein Nutzer kann ein gespeichertes Rezept lesen, die angezeigten Mengen auf seine Portionenzahl abstimmen und Zutaten lokal abhaken.

**Nutzen:** Er kann mit dem Smartphone kochen, ohne das gespeicherte Grundrezept zu verändern.

| Feld | Inhalt |
|---|---|
| Use-Case | [UC-04](../wiki/Vision.md) |
| Priorität / Labels | P0; `core`, `story`, `priority:P0`, `area:recipes`, `verification:pending` |
| Entwicklungsstand | Fachlicher Implementierungspfad vorhanden; ergänzende UX-Vorschläge siehe unten |
| Prüfstatus | Statisch eingeordnet; aktuelle fachliche Abnahme offen |
| Geplante Ansichten / API | [WF-05](../wireframes/README.md); API-08/API-09, Kontext API-02/API-05 |
| Voraussetzungen | Leserecht und vorhandenes Rezept; keine Drittanbieter. Quellenlink wird nur auf ausdrücklichen Klick extern geöffnet |
| Abhängigkeiten | [US-02](https://gitlab.rlp.net/mab-ws2026/recipoke/-/work_items/2), üblicher Einstieg [US-03](https://gitlab.rlp.net/mab-ws2026/recipoke/-/work_items/3) |

### Umfang und Abgrenzung

Vollständige Rezeptrepräsentation samt Mengenstrings, geordneten Schritten, optionalem Foto und Quelle bereitstellen. Zielportionen und Häkchen sind nicht persistiert; keine Kochsitzung oder Einkaufslistenübernahme.

### Akzeptanzkriterien

- AK1: Autorisierter GET liefert vollständige Rezeptdaten; fehlendes Foto verhindert das Lesen nicht. Fremde oder nicht mehr vorhandene Rezepte geben keinen privaten Altbestand aus.
- AK2: Gespeicherte Basisportionen und Originalmengen bleiben durch reine Anzeigeanpassung unverändert. Mengenstrings, Brüche, Bereiche und `toTaste` werden erhalten.
- AK3: Zielportionen 1–1000 sind eine lokale Eingabe, kein neuer API-Vertrag. Ungültige Ziele verändern keine gespeicherten Daten; ergänzender Hinweis UX-02 bleibt Vorschlag.
- AK4: Portionswahl und Zutatenhäkchen senden keine Schreiboperation; erneuter GET liefert den unveränderten Bestand.
- AK5: Viewer dürfen Rezept/Bild lesen, Nichtmitglieder nicht. Nicht skalierbare Altwerte werden nicht durch einen erfundenen Nullwert ersetzt.

### Anmerkungen: Details und Testfälle

| Eingaben / Ausgangslage | Aktion | Erwartetes Ergebnis |
|---|---|---|
| Basis 2, 200 g; Client zeigt Ziel 4 | Danach Rezept erneut lesen | Weiterhin 2 Portionen und 200 g gespeichert |
| 1/2, 3-4 und toTaste | Lesen und lokal skalieren | Vertrag bleibt unverändert; Anzeige 1, 6–8 bzw. nach Geschmack |
| Zutaten lokal abgehakt | Erneuter GET | Kein persistierter Haken |
| Viewer, danach Nichtmitglied | Detail/Bild lesen | Viewer erlaubt, Nichtmitglied abgewiesen |

**Ergänzende Clientreferenz:** Skalierung immer vom Original mit Ziel/Basis; Neuladen setzt Basisportionen und leere Häkchen zurück. Nicht skalierbare Menge unverändert mit Hinweis zeigen. UX-02: bei leerem, gebrochenem oder ungültigem Ziel „Ganze Zahl von 1 bis 1000“, letzte gültige Berechnung erkennbar halten. Quelle nur auf Nutzeraktion extern öffnen.

### Entwicklungsaufgaben

Lesevertrag, Originalerhalt und Bildrechte prüfen; Skalierung ergänzend über gemeinsame Mengenfixtures und Clienttests abgleichen. Keine Mengen-Schreib-API.

### Definition of Done

Abgeschlossen, wenn AK1–AK5 mit synthetischen Daten einschließlich Rechte-/Fehlerfällen belegt und fachlich freigegeben sind. Ergänzende Clientanforderungen separat prüfen. Abnahme offen.

### Offene Fragen

UX-02 und mobile Lesbarkeit separat abnehmen; keine Offline-Zusage.

## US-06 – Ein Rezept ohne stillen Datenverlust korrigieren

**Story:** Ein schreibberechtigter Nutzer kann ein Rezept ändern und bei einer zwischenzeitlichen fremden Änderung bewusst entscheiden, welche Angaben übernommen werden.

**Nutzen:** Eigene Korrekturen gehen nicht unbemerkt verloren und überschreiben keine ungesehenen Änderungen.

| Feld | Inhalt |
|---|---|
| Use-Case | [UC-03](../wiki/Vision.md) |
| Priorität / Labels | P0; `core`, `story`, `priority:P0`, `area:recipes`, `verification:pending` |
| Entwicklungsstand | Fachlicher Implementierungspfad vorhanden; ergänzende UX-Vorschläge siehe unten |
| Prüfstatus | Statisch eingeordnet; aktuelle fachliche Abnahme offen |
| Geplante Ansichten / API | [WF-04](../wireframes/README.md), Rückkehr WF-05; API-07/API-08/API-11, Kontext API-02/API-05 |
| Voraussetzungen | Bestehendes Rezept, Owner-/Editor-Recht; zweites synthetisches Konto für Konfliktfall; keine externe API |
| Abhängigkeiten | [US-04](https://gitlab.rlp.net/mab-ws2026/recipoke/-/work_items/4) für Feldregeln; [US-05](https://gitlab.rlp.net/mab-ws2026/recipoke/-/work_items/5) als Einstieg; optional US-07 |

### Umfang und Abgrenzung

Rezeptänderung innerhalb desselben Kochbuchs; Feldregeln aus US-04. `expectedVersion` muss den geprüften Ausgangsstand bezeichnen. Kein automatischer Feld-/Zutatenmerge.

### Akzeptanzkriterien

- AK1: Detail liefert Inhalt und Version kohärent; gültiger PUT mit passender `expectedVersion` speichert atomar und liefert eine neue Version.
- AK2: Veraltete Version verändert weder Metadaten noch Zutaten/Schritte/Bild. Der Fehler enthält keine aktuelle private Repräsentation; diese erfordert autorisierten GET.
- AK3: Ein neuer Schreibversuch benötigt die bewusst geprüfte aktuelle Version. Vergleich/Übernahme im Client löst selbst keinen PUT aus; erneute Fremdänderung erzeugt erneut Konflikt.
- AK4: Fehlgeschlagenes Lesen/Validieren erzeugt keine Schreibwirkung. Ein Client verwirft lokale Änderungen nur nach ausdrücklicher Entscheidung.
- AK5: Aktuelle Sitzung und Rechte werden auch beim Speichern geprüft; Entzug oder Ablauf verhindert Änderung. Kein Versionswert umgeht diese Prüfung.

### Anmerkungen: Details und Testfälle

| Eingaben / Ausgangslage | Aktion | Erwartetes Ergebnis |
|---|---|---|
| v1, Titel Suppe | PUT Tomatensuppe mit v1 | Neue Version v2 |
| A/B lesen v1; A speichert | B schreibt v1 | 409; Gewinner und Kinder bleiben erhalten |
| B lädt v2, A schreibt erneut | B schreibt v2 | Erneuter Konflikt |
| Owner entzieht Schreibrecht | PUT mit bekanntem Token | 403/404; keine privaten Konfliktdetails |
| Ungültige Rezeptfelder | PUT | Keine Teiländerung |

**Ergänzende Clientreferenz:** Felder und ausstehendes Foto erhalten. Lokale/Serverwerte je Feldgruppe wählen, Zutaten und Schritte jeweils als ganzen geordneten Abschnitt. Übernehmen bleibt ungespeichert; Serverladen verlangt Verwerfbestätigung. Fehler beim Vergleich erhält Entwurf. Bei Rechteverlust Text kopierbar, bei ausdrücklichem Kontowechsel private Zustände löschen.

### Entwicklungsaufgaben

Versionsprädikat, Rollback, geordnete Kinder und Rechte-Recheck prüfen; historische Konflikttests mit aktuellem Stand abgleichen.

### Definition of Done

Abgeschlossen, wenn AK1–AK5 mit synthetischen Daten einschließlich Rechte-/Fehlerfällen belegt und fachlich freigegeben sind. Ergänzende Clientanforderungen separat prüfen. Abnahme offen.

### Offene Fragen

Foto-Teilerfolg zusätzlich US-07; historische Berichte allein sind keine aktuelle Abnahme.

## US-07 – Ein Rezept mit einem eigenen Foto wiedererkennen

**Story:** Ein schreibberechtigter Nutzer kann einem Rezept ein Foto hinzufügen, es ersetzen oder entfernen.

**Nutzen:** Das Gericht ist in der Sammlung leichter wiederzuerkennen und persönlich dokumentiert.

| Feld | Inhalt |
|---|---|
| Use-Case | [UC-03](../wiki/Vision.md) |
| Priorität / Labels | P1; `core`, `story`, `priority:P1`, `area:recipes`, `verification:pending` |
| Entwicklungsstand | Fachlicher Implementierungspfad vorhanden; ergänzende UX-Vorschläge siehe unten |
| Prüfstatus | Statisch eingeordnet; aktuelle fachliche Abnahme offen |
| Geplante Ansichten / API | [WF-04, WF-05](../wireframes/README.md), Bildanzeige WF-03; API-09/API-12/API-14, Textspeichern API-10/API-11 |
| Voraussetzungen | Testbilder JPEG/PNG/WebP aus synthetischer eigener Quelle; keine externen Bilddienste erforderlich |
| Abhängigkeiten | [US-04](https://gitlab.rlp.net/mab-ws2026/recipoke/-/work_items/4), bei vorhandenem Rezept [US-06](https://gitlab.rlp.net/mab-ws2026/recipoke/-/work_items/6) |

### Umfang und Abgrenzung

Ein optionales Rezeptbild als geschützter DB-Blob. Backend akzeptiert JPEG/PNG/WebP nach Signatur bis 5 MiB. Kein Album, HEIC-Konverter oder externe Bildsuche.

### Akzeptanzkriterien

- AK1: Bild-GET verlangt Rezeptleserecht; Bildänderung/-entfernung verlangt aktuelle Schreibrechte. Lokale Auswahl/Vorschau bewirkt keinen Upload.
- AK2: Bild-PUT nutzt vorhandene Rezept-ID und starkes `If-Match`. Erfolg aktualisiert Bild und Rezeptversion atomar; Textanlage/-änderung ist ein vorheriger eigener Anfrage.
- AK3: Ungültige Signatur oder Body über 5 MiB wird abgewiesen; bestehendes Bild bleibt erhalten. Clientaufbereitung ersetzt diese Grenzen nicht.
- AK4: Scheitert Bildspeicherung nach erfolgreichem Textspeichern, bleibt der Text gespeichert. Wiederholung verwendet dieselbe Rezept-ID und geprüfte Version, ohne zweite Rezeptanlage.
- AK5: Antworten erlauben die Unterscheidung beider Speicherphasen; es gibt keine gemeinsame Text-/Bildtransaktion. UX-03 ergänzt nur deren sichtbare Darstellung.
- AK6: Bild-DELETE mit passender Version liefert `imageUrl=null` und neue Version; Rezept bleibt. Veraltete Version oder fehlende Rechte ändern keine Bilddaten.

### Anmerkungen: Details und Testfälle

| Eingaben / Ausgangslage | Aktion | Erwartetes Ergebnis |
|---|---|---|
| Rezept gespeichert, gültiges JPEG 1 MiB | Bild-PUT mit aktueller Version | Bild und neue Version |
| Textbytes als image/jpeg | Direkter PUT | Signaturfehler; altes Bild bleibt |
| Gültige Signatur, Body über 5 MiB | PUT | Ablehnung ohne Austausch |
| Textspeichern erfolgreich, Bildrequest scheitert | Nur Bild erneut senden | Keine zweite Rezeptanlage |
| Vorhandenes Bild | DELETE mit aktuellem / altem Token | Entfernung / 412 ohne Veränderung |
| Viewer/Nichtmitglied | Bild schreiben/lesen | Kein unberechtigter Zugriff |

**Ergänzende Clientreferenz:** Quelldatei höchstens 20 MiB, dekodierbar und unterstützter MIME-Typ; Aufbereitung auf höchstens 1600 px längste Seite/JPEG und 5 MiB. Vorschau und Entfernen lokaler Auswahl ohne Schreibzugriff. Ungespeichertes Bild bei Fehler behalten; geänderten Text weiterhin speichern können. UX-03: „Rezeptdaten speichern“, „Foto speichern“, „Rezept gespeichert – Foto noch ausstehend“ bleibt Vorschlag.

### Entwicklungsaufgaben

Signatur/Größe, private Leseantworten, Versionskonflikte und getrennte Speicherwirkungen prüfen.

### Definition of Done

Abgeschlossen, wenn AK1–AK6 mit synthetischen Daten einschließlich Rechte-/Fehlerfällen belegt und fachlich freigegeben sind. Ergänzende Clientanforderungen separat prüfen. Abnahme offen.

### Offene Fragen

Text/Bild sind getrennte Anfragen; UX-03 und Geräteabnahme offen.

## US-08 – Ein nicht mehr benötigtes Rezept bewusst löschen

**Story:** Ein schreibberechtigter Nutzer kann ein Rezept nach eindeutiger Bestätigung dauerhaft entfernen.

**Nutzen:** Die Sammlung bleibt übersichtlich, ohne dass ein versehentlicher Klick oder ein veralteter Stand unbemerkt Daten löscht.

| Feld | Inhalt |
|---|---|
| Use-Case | [UC-03](../wiki/Vision.md) |
| Priorität / Labels | P1; `core`, `story`, `priority:P1`, `area:recipes`, `verification:pending` |
| Entwicklungsstand | Fachlicher Implementierungspfad vorhanden; ergänzende UX-Vorschläge siehe unten |
| Prüfstatus | Statisch eingeordnet; aktuelle fachliche Abnahme offen |
| Geplante Ansichten / API | [WF-05](../wireframes/README.md), danach WF-03; API-15, bei Konflikt API-08 |
| Voraussetzungen | Synthetisches entbehrliches Rezept; Owner-/Editor-Recht; keine Drittanbieter |
| Abhängigkeiten | [US-05](https://gitlab.rlp.net/mab-ws2026/recipoke/-/work_items/5); [US-06](https://gitlab.rlp.net/mab-ws2026/recipoke/-/work_items/6) für Versionsverständnis |

### Umfang und Abgrenzung

Ein Rezept einschließlich Zutaten, Schritten und Bild dauerhaft löschen. Kein Papierkorb, keine Rücknahme und keine Kochbuchlöschung.

### Akzeptanzkriterien

- AK1: Nur Owner/Editor können löschen; aktuelle Berechtigung wird innerhalb der Schreibtransaktion geprüft.
- AK2: DELETE verlangt starkes `If-Match` des geprüften Rezepts. Erfolg 204 entfernt Rezept und zugehörige Daten atomar; danach sind Detail und Bild nicht abrufbar.
- AK3: Veraltete Version löscht nichts. Ein neuer Versuch verlangt aktuellen autorisierten Stand und eine neue bewusste Entscheidung, keinen automatischen Versionswechsel.
- AK4: Viewer/Nichtmitglieder werden auch bei direkten Anfragen abgewiesen. Nach verlorener Antwort den Bestand lesen, bevor Erfolg oder erneute Löschung behauptet wird.

### Anmerkungen: Details und Testfälle

| Eingaben / Ausgangslage | Aktion | Erwartetes Ergebnis |
|---|---|---|
| Rezept mit Zutaten, Schritten und Bild; Owner | DELETE mit aktuellem Token | 204; gesamte Rezeptkaskade entfernt |
| A sieht v1, B speichert v2 | DELETE mit v1 | 412; v2 vollständig erhalten |
| Viewer / Nichtmitglied | DELETE mit bekannter Version | Abgewiesen, Bestand erhalten |
| Antwortverlust | Autorisierter GET | Tatsächlichen Bestand feststellen |

**Ergänzende Clientreferenz:** Bestätigung nennt Titel und dauerhaften Verlust einschließlich Foto. Öffnen/Abbrechen sendet keinen DELETE; Erfolg führt zur Liste. Nach Konflikt neu laden und neu bestätigen. Netzfehler nicht als Erfolg darstellen.

### Entwicklungsaufgaben

Kaskade, Version und Rechte mit entbehrlichen synthetischen Daten prüfen.

### Definition of Done

Abgeschlossen, wenn AK1–AK4 mit synthetischen Daten einschließlich Rechte-/Fehlerfällen belegt und fachlich freigegeben sind. Ergänzende Clientanforderungen separat prüfen. Abnahme offen.

### Offene Fragen

Betriebliche Backup-Wiederherstellung ist kein Rücknahmeablauf dieser Story.
