# Wireframes

**Stand 19.11.2026:** Die bisherigen fünf SVG-Wireframes und PNG-Vorschauen wurden auf Wunsch entfernt. Marco ergänzt eigene Zeichnungen. Die folgenden Bildschirm-IDs und fachlichen Tabellen bleiben als Zuordnung zu Stories und API erhalten; sie belegen noch keine fertigen Wireframes.

Geplant sind **fünf zentrale Bildschirme** für den priorisierten persönlichen Ablauf: Anmeldung (WF-01), Kochbuchauswahl (WF-02), Rezeptsuche (WF-03), gemeinsamer Editor für Anlegen/Bearbeiten (WF-04) und Lesen/Kochen (WF-05). Damit lassen sich alle acht [Core-Stories](https://gitlab.ai.it.hs-worms.de/inf4155/Recipoke/-/blob/main/docs/gitlab-blueprint/BACKLOG.md) ohne zusätzliche Produktbereiche zuordnen. Konflikt- und Löschdialoge sind alternative Zustände dieser Screens, keine weiteren Hauptbildschirme.

Grundlage sind die aktuellen Angular-Routen, Templates und Komponenten sowie vorhandene mobile Editor-/Detail-Screenshots, siehe [Q-02 bis Q-06 und Q-08](https://gitlab.ai.it.hs-worms.de/inf4155/Recipoke/-/blob/main/docs/gitlab-blueprint/nachweise/QUELLEN.md). Die neuen Zeichnungen können später direkt unter den jeweiligen Überschriften eingefügt werden. Die bestehende UI ist überwiegend Englisch; die Sprache der handgezeichneten Beschriftungen bleibt frei.

## Fachliche Notation und mobile Nutzung

- **D**: Datenanzeige aus dem Backend; auch Fehlermeldungen aus Serverantworten.
- **E**: Eingabe oder Auftrag, der bei der beschriebenen Aktion ans Backend geht; Bildauswahl allein lädt noch nichts hoch.
- **L**: Lokaler Zustand/Aktion. Navigation kann im Ziel einen GET auslösen; dafür ist kein zusätzlicher Write nötig.
- **\***: vorgeschlagene UX-Ergänzung; **!**: Pflichtfeld (Menge bei `toTaste` ausdrücklich leer).

Auf kleinen Displays stehen Felder und Aktionen untereinander. Ziel sind mindestens 44 × 44 CSS-Pixel für interaktive Trefferflächen, sichtbarer Fokus, beschriftete Felder und verständliche Fehlertexte. Bei den späteren Zeichnungen auch scrollbare Inhalte sowie Fehler-, Leer- und Dialogzustände berücksichtigen. Die bestehende Sticky-Save-Mechanik bleibt die Orientierung. Zeichnungen ersetzen keinen Tastatur-/Screenreader-Nachweis.

## WF-01 – Anmelden

**Zeichnung offen:** Wird von Marco per Hand ergänzt.

**Zweck / Stories:** Geschützten persönlichen Zugang öffnen, [US-01](https://gitlab.ai.it.hs-worms.de/inf4155/Recipoke/-/work_items/9). **Vorhandene Route:** `/login`; LoginComponent. Vorhandener Ablauf, keine neue Anmeldung.

| Daten / Aktion | Felder / Verhalten | Backend-Zuordnung |
|---|---|---|
| Benutzername / Passwort (E) | `username`, `password`; Pflicht, Passwort verdeckt | Erst Anmelden: API-01 |
| Erfolgreiche Sitzung (D) | `id`, `username`, `displayName`, vorhandene weitere Accountfelder | Nach Login API-02 |
| Anzeigen/Verbergen, Pflichtprüfung (L) | Lokaler Feld-/Sichtbarkeitszustand | Kein Request |
| Fehler (D/L) | Generischer Loginfehler oder lokale fehlende Pflichtfelder | Serverantwort bzw. kein Request bei lokalen Pflichtfehlern |

**Navigation:** Nach erfolgreichem Login WF-02, bei erlaubtem internem Rücksprungziel direkt WF-03/WF-04/WF-05 über ihre Guards. Fremde Rücksprung-URLs werden nicht verwendet. Passwortreset und Einladungsannahme sind bewusst keine Aktionen dieses Core-Screens.

## WF-02 – Kochbuch wählen

**Zeichnung offen:** Wird von Marco per Hand ergänzt.

**Zweck / Stories:** Sammlung auswählen, [US-02](https://gitlab.ai.it.hs-worms.de/inf4155/Recipoke/-/work_items/10); Sitzung beenden, [US-01](https://gitlab.ai.it.hs-worms.de/inf4155/Recipoke/-/work_items/9). **Vorhandene Route:** `/cookbooks`; CookbookOverviewComponent.

| Daten / Aktion | Felder / Verhalten | Backend-Zuordnung |
|---|---|---|
| Identität (D) | `displayName` aus Sitzung | API-02 |
| Kochbuchkarten (D) | `id`, `name`, `description`, `role`, `recipeCount`, `imageUrl`; `version` bleibt Kontextdatum | API-04; Coverbytes optional API-13 |
| Kochbuch öffnen (L) | Gewählte `id` wird Route-Parameter `cookbookId` | Zielguard liest API-05; kein Auswahl-Write |
| Erneut laden (L) | Gleicher autorisierter Listenabruf | API-04 |
| Abmelden (E) | Kein fachlicher Payload, vorhandener Client sendet `{}` | API-03, danach WF-01 |

**Navigation:** Karte → WF-03; Abmelden → WF-01. **Leer-/Fehlerzustand:** fehlende Kochbücher von fehlgeschlagenem Laden trennen; Coverplatzhalter. Hinweis auf vorhandene Anlage/Einladungen außerhalb der Auswahl, ohne zusätzliche Core-Aktion.

**Vereinfachung gegenüber dem aktuellen Frontend:** Erstellen, Einladungsbox, Mitgliedermenü, Kochbuchlöschung/Austritt und Avatar liegen außerhalb der geplanten Core-Ansicht; sie gehören EPIC-02/EPIC-04. Das ist eine dokumentierte Ausschnittwahl, kein Vorschlag zur Entfernung. Deshalb benötigt diese Core-Ansicht weder Inbox- noch Avatar-Endpunkte. Der vorhandene globale Logout wird hier zur verständlichen Ablaufdarstellung direkt aufgeführt.

## WF-03 – Rezepte finden

**Zeichnung offen:** Wird von Marco per Hand ergänzt.

**Zweck / Stories:** Rezepte im gewählten Kontext finden, [US-03](https://gitlab.ai.it.hs-worms.de/inf4155/Recipoke/-/work_items/11), Kontextrechte aus [US-02](https://gitlab.ai.it.hs-worms.de/inf4155/Recipoke/-/work_items/10). **Vorhandene Route:** `/cookbooks/:cookbookId/recipes`; RecipeListComponent.

| Daten / Aktion | Felder / Verhalten | Backend-Zuordnung |
|---|---|---|
| Kontext (D) | `name`, `role`, `id` | API-05; Sitzung API-02 |
| Suchfeld (E) | `search`, max. 200 Zeichen; nach 250 ms Pause, neue Suche page=1 | API-06 mit `page`, `pageSize=12` |
| Karten / Anzahl (D) | `items[].id/title/description/servings/imageUrl/updatedAtUtc`, `total`, `page`, `pageSize` | API-06, optional Bildbytes API-09 |
| Blättern (E) | `page` + bestehende Suche; bei total≤12 kein aktiver Seitenwechsel | API-06 |
| Suchfeld leeren / Retry (L → Lesen) | Lokal leeren bzw. erneut laden | Danach API-06, kein Write |
| Neues Rezept / Karte (L) | Navigation mit Kochbuch-/Rezept-ID | Ziel lädt eigene Daten |

**Navigation:** zurück → WF-02, neues Rezept → WF-04, Karte → WF-05. Viewer sehen keine Erstellen-Aktion. Leerer Bestand, keine Treffer und Ladefehler erhalten unterschiedliche Handlungsoptionen. Die spätere Zeichnung sollte den Seitenwechsel bei mehr als zwölf Treffern berücksichtigen.

**Entwurfsvorschlag UX-01:** Rolle auch mobil dauerhaft als verständlichen Satz anzeigen, zum Beispiel „Du kannst hier nur lesen“. Das vorhandene Rollenmodell wird unverändert verwendet; die aktuelle Listenüberschrift mit Rolle ist als `desktop-page-intro` gekennzeichnet.

## WF-04 – Rezept erfassen oder bearbeiten

**Zeichnung offen:** Wird von Marco per Hand ergänzt.

**Zweck / Stories:** [US-04](https://gitlab.ai.it.hs-worms.de/inf4155/Recipoke/-/work_items/12), [US-06](https://gitlab.ai.it.hs-worms.de/inf4155/Recipoke/-/work_items/14), [US-07](https://gitlab.ai.it.hs-worms.de/inf4155/Recipoke/-/work_items/15). **Vorhandene Routen:** `/cookbooks/:cookbookId/recipes/new` und `/cookbooks/:cookbookId/recipes/:id/edit`; gleicher RecipeEditorComponent mit Form-/Photo-/Coordinator-Zustand.

| Daten / Aktion | Exakte Felder / Verhalten | Backend-Zuordnung |
|---|---|---|
| Kontext / Einheiten (D) | `role`, `name`; Einheiten `code`, `label`, `milliliters` | API-02/API-05/API-07 |
| Bestehendes Rezept (D → E) | `id`, `version` und vollständige Rezeptfelder | API-08; vorhandenes Bild API-09 |
| Grunddaten (E) | `title`, `description`, `sourceUrl`, `servings` | Erst Save: API-10 oder API-11 |
| Zutaten (E) | `ingredients[]`: `name`, `quantity` als String, `unit`, `note`; Arrayreihenfolge | Erst Save: API-10/API-11 |
| Schritte (E) | `steps[]` als geordnete Strings | Erst Save: API-10/API-11 |
| Foto (E/L) | File-Auswahl lokal; Canvas-Resize/Vorschau lokal; rohe Bildbytes nach erfolgreichem Textsave | API-12 mit `If-Match`, alternativ API-14 für vorgemerktes Entfernen |
| Rezept speichern (E) | Neuanlage ohne Vorversion; Änderung plus `expectedVersion`; cookbookId/id im Pfad | API-10 oder API-11, optional anschließend API-12/API-14 |
| Konfliktstand (D) | Aktuelles Rezept mit `version` | API-08 |
| Konflikt auswählen / übernehmen (L) | Feldweise lokal/Server, Zutaten/Schritte jeweils als Abschnitt; erzeugt nur einen Entwurf | Kein Write bis erneutem Save API-11 |
| Zeilen hinzufügen/entfernen, Feldvalidierung, Verlassen bestätigen (L) | Geordneter Formularzustand | Kein Request |

Feldgrenzen stehen vollständig in US-04; Kernbeispiele sind `servings=2`, `quantity="200"`, `unit="g"`, sowie `quantity=""` bei `unit="toTaste"`. Ein Foto ist optional. Auswahl/Entfernen einer nur lokalen Bildauswahl führt nicht sofort zu einem Write. Nach Textteilerfolg bleibt die ID erhalten; Foto-Retry erzeugt kein neues Rezept.

**Navigation:** Erfolgreicher Save → WF-05. Zurück beim neuen Rezept → WF-03, bei gespeichertem → WF-05; ungesicherte Änderungen über vorhandenen Guard bestätigen. Rechteverlust hält den lokalen Entwurf kopierbar, sperrt aber Save. Expliziter Accountwechsel entfernt private Zustände. Der vorhandene Importdialog liegt als Erweiterung EPIC-01 außerhalb dieser Core-Ansicht und benötigt deshalb in diesem Screenentwurf keinen Import-API-Eintrag.

**Entwurfsvorschlag UX-03:** Die bestehende generische Busy-Anzeige um lesbare Phasen „Rezeptdaten speichern“/„Foto speichern“ und einen dauerhaften Teilerfolgsstatus ergänzen. Bereits vorhandene Fehler-/Retrylogik bleibt Grundlage. Konflikt- und Berechtigungszustände sind vorhandene Mechanismen, keine neu erfundene Konfliktfunktion.

## WF-05 – Rezept lesen und kochen

**Zeichnung offen:** Wird von Marco per Hand ergänzt.

**Zweck / Stories:** Kochen [US-05](https://gitlab.ai.it.hs-worms.de/inf4155/Recipoke/-/work_items/13), bewusst löschen [US-08](https://gitlab.ai.it.hs-worms.de/inf4155/Recipoke/-/work_items/16). **Vorhandene Route:** `/cookbooks/:cookbookId/recipes/:id`; RecipeDetailComponent.

| Daten / Aktion | Felder / Verhalten | Backend-Zuordnung |
|---|---|---|
| Rezept (D) | `title`, `description`, `servings`, `sourceUrl`, `ingredients`, `steps`, `imageUrl`; `id`, `version` für Aktionen | API-08; Kontext API-02/API-05 |
| Foto (D) | Bildbytes aus vorhandenem imageUrl | Optional API-09 |
| Zielportionen (L) | `selectedServings`, 1–1000 ganzzahlig; Mengenanzeige aus Verhältnis zu `servings` | Kein Backend-Write; gespeicherte Basis unverändert |
| Zutatenhäkchen (L) | Lokales Set der Zutatenindizes, beim Neuöffnen leer | Kein API |
| Quelle öffnen (L) | `sourceUrl` in externem Tab, nur auf Nutzeraktion | Kein Recipoke-API-Aufruf |
| Bearbeiten / Löschdialog (L) | Navigation oder lokale Bestätigung | Kein Write beim Öffnen/Abbrechen |
| Dauerhaft löschen (E) | Pfad `cookbookId`, `id`, Header `If-Match` aus angezeigter `version` | API-15; bei Konflikt API-08 und erneute Bestätigung |

**Navigation:** Liste → WF-03, Bearbeiten → WF-04, erfolgreicher Delete → WF-03. Viewer erhalten nur Lese-/Kochaktionen. Ladefehler oder nicht verfügbarer Inhalt zeigen Retry/Zugang; ein defektes Bild verhindert das Lesen nicht. Der Löschdialog nennt Rezept und dauerhafte Entfernung von Bild/Zutaten/Schritten.

**Entwurfsvorschlag UX-02:** Ungültige Portioneneingaben erhalten eine Meldung direkt am Feld und eine Zuordnung zur letzten gültigen Berechnung. Zusätzlich erklärt der Text, dass nur die Ansicht skaliert wird. Aktuell übernimmt die Komponente nur gültige Ganzzahlen, erklärt ungültige Eingaben aber nicht ausdrücklich.

## Entwurfsvorschläge

| ID | Abweichung vom aktuellen Frontend | Nutzen / Status | API-Auswirkung |
|---|---|---|---|
| UX-01 | Klarer dauerhafter Rollenhinweis auch in mobiler Rezeptliste | Weniger unerklärlich fehlende Schreibaktionen; vorgeschlagene Verbesserung, US-02 | Keine; vorhandenes role |
| UX-02 | Feldnahe Meldung bei ungültiger Zielportionenzahl und Hinweis „nur Anzeige“ | Verhindert falsche Interpretation unveränderter Mengen; vorgeschlagene Verbesserung, US-05 | Keine; ausschließlich lokal |
| UX-03 | Sichtbare Text-/Foto-Speicherphasen und dauerhafter Teilerfolgsstatus | Nutzer erkennen, was bereits gespeichert wurde; vorgeschlagene Verbesserung, US-07 | Keine; vorhandene getrennte Requests |

Die Beschränkung auf den Core dient der Aufgabenabgrenzung und ist keine implementierte UI-Änderung. Die Gestaltung der handgezeichneten Wireframes ist offen. [API-Entwurf](https://gitlab.ai.it.hs-worms.de/inf4155/Recipoke/-/wikis/API-Entwurf) ordnet sämtliche hier benötigten Backend-Zugriffe zu; rein lokale Aktionen erzeugen keine erfundenen Endpunkte.
