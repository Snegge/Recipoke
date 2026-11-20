# Utility Tree

Acht Qualitätsszenarien mit Quelle, Stimulus, Umgebung, Artefakt, Reaktion und Maß; Bedeutung/Risiko: H, M oder L. Aufwands- und Antwortzeitangaben sind Ziele, keine Messwerte. 15 Sekunden Reservierung und fünf Sekunden Wiederherstellung sind bestehende Produktregeln. Aufwand umfasst Umsetzung, Tests und Dokumentation. Vorlage: [Q-01](../nachweise/QUELLEN.md#q-01--produkt-vorlagen-und-architektur).

```mermaid
flowchart TD
  Q[Qualität] --> M[Änderbarkeit]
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
  S --> S5[Listenzugriff bewusst freigeben]
  S5 --> S6[QS-06 · H/H]
  R --> R3[Gemeinsame Textänderungen schützen]
  R3 --> R4[QS-07 · H/H]
  R --> R5[Ungewisse Aktion sicher wiederholen]
  R5 --> R6[QS-08 · H/M]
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

**Bedeutung H / Risiko M:** Mengen sind zentral; replizierte Regeln bergen Abweichungsrisiken. `bunch` ist ein Änderungsszenario, keine beschlossene Einheit. Bezug: US-04/US-05, [Q-06](../nachweise/QUELLEN.md#q-06--kochen-und-lokale-interaktion). Nachweis: Arbeitszeit, Änderungsumfang und Testdatenvergleich.

## QS-02 – Ein weiteres strukturiertes Website-Rezeptformat unterstützen

| Teil | Szenario |
|---|---|
| Quelle des Stimulus | Nutzer mit einer bisher nicht erkannten Rezeptseite |
| Stimulus | Eine Website liefert ein bisher nicht unterstütztes JSON-LD-Rezeptlayout innerhalb der bereits erlaubten HTTP(S)-Quellen |
| Umgebung | Entwicklung mit gespeicherten synthetischen HTML-Fixtures; kein Live-Abruf und keine Änderung des Import-Draft-Vertrags |
| Betroffenes Artefakt | WebsiteRecipeImporter/JsonLdRecipeExtractor, Import-Fixtures und zugehörige Tests |
| Reaktion | Erkennung im bestehenden Website-Adapter ergänzen; Entwurf und Review-Hinweise im bisherigen Format liefern; Schutz gegen unzulässige Zieladressen bleibt bestehen |
| Messbares Reaktionsmaß | **Ziel:** höchstens 1 Arbeitstag (8 Stunden); höchstens ein produktives Featuremodul (`RecipeImports`) betroffen, zugehörige Tests/Dokumentation ausgenommen; 0 Änderungen am Auth-, Shopping-, Rezeptpersistenz- oder Frontend-Vertrag; alle bisherigen deterministischen Importfälle erfolgreich, neuer positiver und defekter Fixture-Fall ergänzt |

**Bedeutung M / Risiko M:** Getrennte Adapter begrenzen Änderungen, externe Formate bleiben unsicher. Bezug: EPIC-01/US-04, [Q-07](../nachweise/QUELLEN.md#q-07--erweiterungen). Nachweis: Arbeitszeit, Moduländerung und deterministische Regression; kein Modellwechsel.

## QS-03 – Zugriff mit fremden Rezeptkennungen abwehren

| Teil | Szenario |
|---|---|
| Quelle des Stimulus | Angemeldetes Konto ohne Mitgliedschaft im betroffenen Kochbuch |
| Stimulus | Abruf eines privaten Rezepts mit bekannter fremder cookbookId/recipeId |
| Umgebung | Online-Normalbetrieb, aktive Sitzung, Kochbuch gehört einem anderen Testkonto; Client kennt die IDs, besitzt aber keine Inhaltsrechte |
| Betroffenes Artefakt | CookbookAccess, Rezept-/Bild-Leseendpunkte und Antworten |
| Reaktion | Zugriff abweisen, keine Rezeptfelder oder Bildbytes ausliefern; globale Administratorrolle verschafft keine Ausnahme |
| Messbares Reaktionsmaß | **Ziel:** 100 % einer Matrix aus Nichtmitglied und Administrator-ohne-Mitgliedschaft gegen Liste, Detail und Bild werden abgewiesen (6 Fälle); 0 private Felder/Bildbytes in Antworten; 0 private Inhalte nach Accountwechsel aus altem UI-Zustand |

**Bedeutung H / Risiko H:** Ein Rechtefehler kann private Rezepte/Bilder offenlegen. Bezug: US-01 bis US-03/US-07, [Q-02](../nachweise/QUELLEN.md#q-02--routen-und-sitzungen), [Q-03](../nachweise/QUELLEN.md#q-03--kochbuchkontext-und-rechte). Mechanismus vorhanden; Szenariomatrix erneut mit synthetischen Konten prüfen.

## QS-04 – Einen veralteten Rezept-Speicherauftrag ohne Datenverlust behandeln

| Teil | Szenario |
|---|---|
| Quelle des Stimulus | Zweiter Bearbeiter eines bereits geöffneten Rezepts |
| Stimulus | Speichern mit v1, nachdem ein anderer berechtigter Nutzer v2 gespeichert hat |
| Umgebung | Zwei Online-Sitzungen im selben Kochbuch, beide schreibberechtigt; gewöhnliche Verbindung, v2 existiert bereits vor dem zweiten Speichern |
| Betroffenes Artefakt | Recipe.Version, UpdateRecipe und Schreibtransaktion |
| Reaktion | Veraltete Änderung atomar ablehnen; aktuelle Daten nur über autorisierten GET liefern. Der Client erhält seinen Entwurf und vergleicht vor einem neuen Schreibauftrag |
| Messbares Reaktionsmaß | **Ziel:** bei 20 deterministischen Wiederholungen 0 stille Überschreibungen von v2 und 0 verlorene lokale Feldgruppen; 0 automatische PUTs durch bloßes Übernehmen einer Konfliktauswahl; exakt ein neuer Speicherauftrag erst nach ausdrücklicher Bestätigung durch den Nutzer |

**Bedeutung H / Risiko H:** Geteilte Rezepte benötigen atomaren Konfliktschutz, auch bei getrennten Text-/Bildaufrufen. Bezug: US-06/US-07, [Q-05](../nachweise/QUELLEN.md#q-05--editor-bild-und-konflikte). Nachweis: Requestfolge und unveränderte Gewinnerdaten; historische Berichte ersetzen keine neue Messung.

## QS-05 – Portionsanpassung auf einem kleinen Bildschirm verstehen

| Teil | Szenario |
|---|---|
| Quelle des Stimulus | Nutzer, der Recipoke bisher nicht bedient hat |
| Stimulus | Auftrag, ein geöffnetes Rezept von 2 auf 4 Portionen umzustellen |
| Umgebung | Mobile Ansicht 390 × 844 CSS-Pixel; Rezept und Bild geladen; fünf Testpersonen, keine Bedienhilfe während der Aufgabe |
| Betroffenes Artefakt | WF-05, Portionsfeld, Mengenanzeige und lokale Checkliste |
| Reaktion | Die Nutzer finden die Portionswahl, sehen die verdoppelte Menge und erkennen, dass das Grundrezept unverändert bleibt |
| Messbares Reaktionsmaß | **Ziel:** mindestens 4 von 5 Personen schließen in höchstens 30 Sekunden ab und beantworten anschließend „Wurde das gespeicherte Rezept verändert?“ korrekt; 0 horizontales Scrollen bei 390 Pixeln; Bedienelemente mindestens 44 × 44 CSS-Pixel; 0 Backend-Schreibzugriffe durch die Anpassung |

**Bedeutung H / Risiko M:** Mengen müssen verständlich bleiben, ohne das Original zu ändern. Ergänzende Clientprüfung zu US-05/[WF-05](Wireframes.md#wf-05--rezept-lesen-und-kochen); UX-02 bleibt Vorschlag. Fünf Personen liefern formative, keine repräsentative Evidenz. Prüfung offen.

H/H-Szenarien zuerst absichern. Durchsatzziele benötigen ein belastbares Lastprofil; hier werden keine erfunden.

## QS-06 – Listenzugriff erst nach Annahme freigeben

| Teil | Szenario |
|---|---|
| Quelle des Stimulus | Eingeladener Nutzer bzw. ehemaliges Mitglied |
| Stimulus | Offene Einladung lesen oder nach Entzug erneut Listeninhalt anfordern |
| Umgebung | Zwei aktive synthetische Konten; Einladung offen bzw. Mitgliedschaft entzogen |
| Betroffenes Artefakt | ShoppingAccess, ShoppingReads und Einladungsantwort |
| Reaktion | Inhalt erst nach Annahme erlauben; nach Entzug weitere Zugriffe abweisen, ungespeicherten Text lokal kopierbar erhalten |
| Messbares Reaktionsmaß | **Ziel:** 0 erfolgreiche Inhaltszugriffe vor Annahme oder nach Entzug in den geprüften Fällen; 0 daraus entstandene Schreibwirkungen |

**Bedeutung H / Risiko H:** Eine offene oder widerrufene Freigabe darf keine Inhalte preisgeben. Bezug: US-10/US-14; [lokale Nachweise](../../verification/shared-shopping-main.md), keine Produktionsabnahme.

## QS-07 – Gleichzeitige Textänderungen kontrollieren

| Teil | Szenario |
|---|---|
| Quelle des Stimulus | Zwei angenommene Listenmitglieder |
| Stimulus | Beide bearbeiten denselben Artikel; Schutz eines Entwurfs läuft ab |
| Umgebung | Online-Liste mit einem gemeinsamen Eintrag und getrennten Browserkontexten |
| Betroffenes Artefakt | ShoppingReservations, Eintragsversion und Transaktion |
| Reaktion | Genau einen Bearbeiter reservieren; anderen Zugriff abweisen; nach Ablauf Text erhalten und neuen Schutz ausdrücklich verlangen |
| Messbares Reaktionsmaß | **Ziel:** 15 Sekunden Schutz ohne Verlängerung als bestehende Produktregel; 0 stille Überschreibungen bei konkurrierender oder veralteter Änderung |

**Bedeutung H / Risiko H:** Gleichzeitige Textänderung darf keine fremde Fassung überschreiben. Bezug: US-11/US-12; [lokale Nachweise](../../verification/shared-shopping-main.md).

## QS-08 – Ungewisse Schreibantwort ohne Doppelwirkung wiederholen

| Teil | Szenario |
|---|---|
| Quelle des Stimulus | Listenmitglied bei unterbrochener Antwort |
| Stimulus | Server hat geschrieben, Antwort geht verloren; ein alter Löschauftrag trifft nach Rücknahme erneut ein |
| Umgebung | Online-Betrieb mit künstlich verzögerter Antwort und kontrolliertem Wiederholung |
| Betroffenes Artefakt | Operations-ID, Belege, verbrauchte IDs und Wiederherstellungsoperation |
| Reaktion | Identische Aktion mit gleicher Nutzlast wiederholen; Originalwirkung bestätigen, bereits rückgängig gemachtes Löschen nicht erneut ausführen |
| Messbares Reaktionsmaß | **Ziel:** Genau 1 fachliche Wirkung pro identischer Aktion; 0 erneute Löschungen nach erfolgreichem Rücknahme; fünf Sekunden Rücknahme als bestehende Produktregel |

**Bedeutung H / Risiko M:** Antwortverlust darf weder doppelte Wirkung noch erneutes Löschen auslösen. Bezug: US-11/US-13; [lokale Nachweise](../../verification/shared-shopping-main.md).
