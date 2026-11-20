# Utility Tree

Fünf Qualitätsszenarien für den bestehenden Recipoke-Stand. Struktur und Bewertung folgen dem lokalen Szenario-Spickzettel (lokale Quelle: `Hochschulvorlagen/Szenario-Spickzettel v02.pdf`; nicht veröffentlicht): Quelle, Stimulus, Artefakt, Umgebung, Antwort und Antwortmaß; Bedeutung/Risiko jeweils H, M oder L. **Alle Zahlen sind ungemessene Zielvorgaben**, keine nachträglich erfundenen Messergebnisse. Aufwand meint Nettoarbeitszeit einer mit dem Projekt vertrauten Person einschließlich zugehöriger Tests und Dokumentation.

```mermaid
flowchart TD
  Q[Qualität] --> M[Modifiability / Änderbarkeit]
  M --> M1[Einheit ergänzen ohne Fachumbau]
  M1 --> S1[QS-01 · H/M]
  M --> M2[Website-Importformat lokal ergänzen]
  M2 --> S2[QS-02 · M/M]
  Q --> S[Sicherheit]
  S --> S3[Private Rezeptdaten abschirmen]
  S3 --> S4[QS-03 · H/H]
  Q --> R[Zuverlässigkeit / Datenintegrität]
  R --> R1[Veraltete Änderungen abweisen]
  R1 --> R2[QS-04 · H/H]
  Q --> U[Benutzbarkeit]
  U --> U1[Portionen mobil verständlich ändern]
  U1 --> U2[QS-05 · H/M]
```

## QS-01 – Eine zusätzliche Zutateneinheit ergänzen

| Teil | Szenario |
|---|---|
| Quelle des Stimulus | Produktverantwortlicher oder Nutzerwunsch |
| Stimulus | Anforderung einer zusätzlichen kanonischen Zähleinheit `bunch` („Bund“), ohne Volumenumrechnung; `bunch`/`bund` sind aktuell noch unaufgelöste Aliase |
| Umgebung | Wartung am vorhandenen Stand; bestehende Daten und API-Mengenstrings müssen weiterhin lesbar sein; Frontend/Backend werden koordiniert aktualisiert |
| Betroffenes Artefakt | Units.cs, MeasurementUnits.json, abgeleitete Frontend-Einheiten/Parser und gemeinsame Vertrags-/Mengenfixtures |
| Reaktion | Einheit über vorhandene Einheitenquelle und Synchronisation ergänzen; Editor und Validierung akzeptieren sie, alte Einheiten und Zutaten bleiben unverändert |
| Messbares Reaktionsmaß | **Ziel:** höchstens 4 Stunden; Änderungen nur im Einheiten-/Mengenbereich sowie dessen Vertragsartefakten/Tests; 0 Schema-/Migrationsänderungen; 100 % bestehender Mengenfixtures weiterhin erfolgreich; mindestens ein neuer gültiger und ein ungültiger Einheitenfall geprüft |

**Bedeutung H / Risiko M:** Zutaten sind zentral; die replizierten Einheiten-/Parsingregeln in zwei Repositories erhöhen das Drift-Risiko. Basis im Code vorhanden: [Q-06](https://gitlab.rlp.net/mab-ws2026/recipoke/-/blob/main/docs/projekt/nachweise/QUELLEN.md#q-06--kochen-und-lokale-interaktion) und vorhandene Vertragssynchronisation. Die Beispielanforderung ist **vorgeschlagene Verbesserung**, keine zugesagte neue Einheit. Bezug: [US-04](https://gitlab.rlp.net/mab-ws2026/recipoke/-/work_items/4), [US-05](https://gitlab.rlp.net/mab-ws2026/recipoke/-/work_items/5). Nachweis später: Diff der betroffenen Bereiche, Arbeitszeit und Fixture-Ergebnisse. Keine Umsetzung hier.

## QS-02 – Ein weiteres strukturiertes Website-Rezeptformat unterstützen

| Teil | Szenario |
|---|---|
| Quelle des Stimulus | Nutzer mit einer bisher nicht erkannten Rezeptseite |
| Stimulus | Eine Website liefert ein bisher nicht unterstütztes JSON-LD-Rezeptlayout innerhalb der bereits erlaubten HTTP(S)-Quellen |
| Umgebung | Entwicklung mit gespeicherten synthetischen HTML-Fixtures; kein Live-Abruf und keine Änderung des Import-Draft-Vertrags |
| Betroffenes Artefakt | WebsiteRecipeImporter/JsonLdRecipeExtractor, Import-Fixtures und zugehörige Tests |
| Reaktion | Erkennung im bestehenden Website-Adapter ergänzen; Entwurf und Review-Hinweise im bisherigen Format liefern; Schutz gegen unzulässige Zieladressen bleibt bestehen |
| Messbares Reaktionsmaß | **Ziel:** höchstens 1 Arbeitstag (8 Stunden); höchstens ein produktives Featuremodul (`RecipeImports`) betroffen, zugehörige Tests/Dokumentation ausgenommen; 0 Änderungen am Auth-, Shopping-, Rezeptpersistenz- oder Frontend-Vertrag; alle bisherigen deterministischen Importfälle erfolgreich, neuer positiver und defekter Fixture-Fall ergänzt |

**Bedeutung M / Risiko M:** Import ist Erweiterung, die bereits getrennten Adapter begrenzen Änderungen; unzuverlässige Quellformate und Parserfehler bleiben Risiken. Basis: [Q-07](https://gitlab.rlp.net/mab-ws2026/recipoke/-/blob/main/docs/projekt/nachweise/QUELLEN.md#q-07--erweiterungen), `Features/RecipeImports/Infrastructure/Website/`. Änderungssituation **vorgeschlagen**, Erweiterungsbasis **im Code vorhanden**. Bezug: [EPIC-01](https://gitlab.rlp.net/mab-ws2026/recipoke/-/work_items/10), anschließender Save [US-04](https://gitlab.rlp.net/mab-ws2026/recipoke/-/work_items/4). Nachweis später: Arbeitszeit, Modul-Diff und deterministische Regression. Kein automatischer Wechsel des Textmodells.

## QS-03 – Zugriff mit fremden Rezeptkennungen abwehren

| Teil | Szenario |
|---|---|
| Quelle des Stimulus | Angemeldetes Konto ohne Mitgliedschaft im betroffenen Kochbuch |
| Stimulus | Abruf eines privaten Rezepts mit bekannter fremder cookbookId/recipeId |
| Umgebung | Online-Normalbetrieb, aktive Sitzung, Kochbuch gehört einem anderen Testkonto; Client kennt die IDs, besitzt aber keine Inhaltsrechte |
| Betroffenes Artefakt | CookbookAccess, Rezept-/Bild-Leseendpunkte, Antworten und private UI-Zustände |
| Reaktion | Zugriff abweisen, keine Rezeptfelder oder Bildbytes ausliefern; globale Administratorrolle verschafft keine Ausnahme |
| Messbares Reaktionsmaß | **Ziel:** 100 % einer Matrix aus Nichtmitglied und Administrator-ohne-Mitgliedschaft gegen Liste, Detail und Bild werden abgewiesen (6 Fälle); 0 private Felder/Bildbytes in Antworten; 0 private Inhalte nach Accountwechsel aus altem UI-Zustand |

**Bedeutung H / Risiko H:** Persönliche Rezepte/Bilder und Mehrkontennutzung machen eine einzige Rechteumgehung gravierend; die Abdeckung muss auch Bildpfade und Frontend-Zustände erfassen. Mechanismen **im Code vorhanden**, aktuelle Messung offen. [Q-02](https://gitlab.rlp.net/mab-ws2026/recipoke/-/blob/main/docs/projekt/nachweise/QUELLEN.md#q-02--routen-und-sitzungen), [Q-03](https://gitlab.rlp.net/mab-ws2026/recipoke/-/blob/main/docs/projekt/nachweise/QUELLEN.md#q-03--kochbuchkontext-und-rechte). Bezug: [US-01](https://gitlab.rlp.net/mab-ws2026/recipoke/-/work_items/1), [US-02](https://gitlab.rlp.net/mab-ws2026/recipoke/-/work_items/2), [US-03](https://gitlab.rlp.net/mab-ws2026/recipoke/-/work_items/3), [US-07](https://gitlab.rlp.net/mab-ws2026/recipoke/-/work_items/7), [EPIC-02](https://gitlab.rlp.net/mab-ws2026/recipoke/-/work_items/11). Nachweis später mit synthetischen Konten, ohne echte private Daten im Bericht.

## QS-04 – Einen veralteten Rezept-Save ohne Datenverlust behandeln

| Teil | Szenario |
|---|---|
| Quelle des Stimulus | Zweiter Bearbeiter eines bereits geöffneten Rezepts |
| Stimulus | Save mit v1, nachdem ein anderer berechtigter Nutzer v2 gespeichert hat |
| Umgebung | Zwei Online-Sitzungen im selben Kochbuch, beide schreibberechtigt; gewöhnliche Verbindung, v2 existiert bereits vor dem zweiten Save |
| Betroffenes Artefakt | Recipe.Version, UpdateRecipe/Transaktion, Editor-Baseline und Konfliktvergleich |
| Reaktion | Veralteten Save ablehnen; lokalen Entwurf erhalten und aktuellen Serverstand zum expliziten Vergleich laden; erst bewusster neuer Save schreibt |
| Messbares Reaktionsmaß | **Ziel:** bei 20 deterministischen Wiederholungen 0 stille Überschreibungen von v2 und 0 verlorene lokale Feldgruppen; 0 automatische PUTs durch bloßes Übernehmen einer Konfliktauswahl; exakt ein neuer Save erst nach ausdrücklicher Bestätigung durch den Nutzer |

**Bedeutung H / Risiko H:** Bereits vorhandenes Teilen macht den Schutz auch für den Core notwendig. Getrennte Text-/Bildrequests und asynchrone Antworten erschweren den Zustand. Mechanismus **im Code vorhanden**, historische Berichte kein aktuelles Messergebnis. [Q-05](https://gitlab.rlp.net/mab-ws2026/recipoke/-/blob/main/docs/projekt/nachweise/QUELLEN.md#q-05--editor-bild-und-konflikte). Bezug: [US-06](https://gitlab.rlp.net/mab-ws2026/recipoke/-/work_items/6), [US-07](https://gitlab.rlp.net/mab-ws2026/recipoke/-/work_items/7), [EPIC-02](https://gitlab.rlp.net/mab-ws2026/recipoke/-/work_items/11). Nachweis später: Requestprotokoll und Vergleich von Serverstand/lokalem Entwurf.

## QS-05 – Portionsanpassung auf einem kleinen Bildschirm verstehen

| Teil | Szenario |
|---|---|
| Quelle des Stimulus | Nutzer, der Recipoke bisher nicht bedient hat |
| Stimulus | Auftrag, ein geöffnetes Rezept von 2 auf 4 Portionen umzustellen |
| Umgebung | Mobile Ansicht 390 × 844 CSS-Pixel; Rezept und Bild geladen; fünf Testpersonen, keine Bedienhilfe während der Aufgabe |
| Betroffenes Artefakt | WF-05, Portionsfeld, Mengenanzeige und lokale Checkliste |
| Reaktion | Die Nutzer finden die Portionswahl, sehen die verdoppelte Menge und erkennen, dass das Grundrezept unverändert bleibt |
| Messbares Reaktionsmaß | **Ziel:** mindestens 4 von 5 Personen schließen in höchstens 30 Sekunden ab und beantworten anschließend „Wurde das gespeicherte Rezept verändert?“ korrekt; 0 horizontales Scrollen bei 390 Pixeln; Bedienelemente mindestens 44 × 44 CSS-Pixel; 0 Backend-Writes durch die Anpassung |

**Bedeutung H / Risiko M:** Mobile Kochsituation ist Teil der Vision; fehlende Eingaberückmeldung kann falsche Mengen nahelegen. Lokale Skalierung **im Code vorhanden**, verständlicher Invalid-Hinweis UX-02 **vorgeschlagen**. Bezug: [US-05](https://gitlab.rlp.net/mab-ws2026/recipoke/-/work_items/5), [WF-05](https://gitlab.rlp.net/mab-ws2026/recipoke/-/wikis/Wireframes#wf-05--rezept-lesen-und-kochen). Fünf Personen sind eine pragmatische formative Prüfung, kein repräsentativer statistischer Nachweis. Kein Usability-Test in diesem Auftrag durchgeführt.

QS-03 und QS-04 stehen wegen H/H bei späterer Absicherung zuerst. Modifiability erhält zwei konkrete Szenarien; Performance-Zahlen ohne belastbares Lastprofil werden hier bewusst nicht erfunden. Die vorhandenen Architekturentscheidungen werden durch diese Ziele bewertet, nicht implementierend geändert.

## Ergänzung: Qualität der gemeinsamen Einkaufsliste

| Qualität | Szenario und beobachtbares Ergebnis |
|---|---|
| Zugriffsschutz | Eine noch nicht angenommene Einladung oder Cookbook-Mitgliedschaft erlaubt keinen Listeninhalt. Nach Entzug enden weitere Zugriffe. |
| Änderungsintegrität | Zwei Personen bearbeiten denselben Artikel: eine 15-Sekunden-Reservierung und Versionsprüfung verhindern stilles Überschreiben; abgelaufener Schutz verlangt erneute Prüfung. |
| Wiederholbarkeit | Antwort nach Commit verloren: identische Operations-ID/Payload bewirken beim Retry keinen zweiten Eintrag und kein erneutes Löschen nach Undo. |
| Verständlichkeit | Nach Entfernen ist Undo fünf Sekunden sichtbar; bei Rechteverlust bleibt ungespeicherter Text kopierbar. |
| Aktualität | Invalidierung, Fokus/Reconnect und sichtbarer 30-Sekunden-Refresh laden autorisierte Snapshots neu; keine garantierte Echtzeit-/Offline-Zusage. |

Die aktuellen lokalen Tests belegen Teilaspekte dieser Szenarien. Echte Telefone, Produktionsbetrieb und PostgreSQL wurden nicht neu abgenommen.
