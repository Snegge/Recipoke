# Wireframes: gemeinsame Einkaufsliste

**Review-Entwurf, 20.11.2026.** Ergänzung zu den Core-Wireframes WF-01 bis WF-07. Die Bilder beschreiben die vorhandene Shopping-Oberfläche mit synthetischen Beispielen, auf Deutsch verkürzten Beschriftungen und D/E/L-Markierungen. Es handelt sich weder um neue Frontend-Implementierung noch um Screenshots.

**D** = angezeigte Backend-Daten; **E** = Auftrag/Eingabe an bestehende API; **L** = lokale Navigation. `*` kennzeichnet Pflichtfelder. Die mobile Skizze hat 390 px Inhaltsbreite; rechts stehen Daten- und Zustandszuordnungen. Desktop nutzt denselben Ablauf mit breiterer Darstellung und denselben Listen-/Settings-Tabs.

## WF-08 – Übersicht und Einladungen

![WF-08: Listenübersicht, eigene Einladungen und Formular zur Listenanlage](WF-08.png)

[Editierbares SVG](WF-08.svg). Stories: [SL-01 und SL-02](../user-stories/SHARED-SHOPPING.md). Route: `/shopping-lists`.

- D1: Listenname, Rolle, Vorschau und offene/gekaufte Anzahl aus `GET /api/shopping-lists`.
- D2/E1: Eigene Einladungen aus `/api/shopping-list-invitations`; Annahme/Ablehnung mit ListVersion und Operations-ID. Vor Annahme keine Inhalte zeigen.
- E2/L1: Liste erstellen und navigieren. Leerer/zu langer Name, Ladefehler und ungewisse Anlage bleiben korrigierbar; kein Erfolg ohne Bestätigung.

## WF-09 – Gemeinsame Liste

![WF-09: Artikelliste mit Purchased-Sektion, Bearbeitungsschutz und Rücknahme](WF-09.png)

[Editierbares SVG](WF-09.svg). Stories: [SL-03 bis SL-05](../user-stories/SHARED-SHOPPING.md). Route: `/shopping-lists/:listId`, Tab **List**.

- D1/D3/E1/E2: Einträge ergänzen, abhaken/reaktivieren oder entfernen; Purchased bleibt getrennt sichtbar. Text maximal 500 Zeichen.
- D2/E3: Reservierung, Bearbeiter und Ablaufzeit sind erkennbar. Nach 15 Sekunden nicht automatisch weiterschreiben: Text erhalten, aktuellen Stand prüfen, explizit neu reservieren. Speichern per Enter/Fokusverlust.
- E4: Fünf Sekunden Undo für Artikelentfernung. Ein verspäteter Lösch-Retry darf den wiederhergestellten Artikel nicht erneut entfernen.
- Zusätzliche Zustände: leer, lädt, reserviert durch andere Person, Konflikt, Antwort ungewiss, Reconnect und AccessLost. Bei Rechteverlust erscheint kopierbarer ungespeicherter Text anstelle weiterer Schreibaktionen. Kein Offline-Versprechen.

## WF-10 – Mitglieder und Einstellungen

![WF-10: Owner-Ansicht mit Namen, Einladungen, Mitgliedern und Löschaktion](WF-10.png)

[Editierbares SVG](WF-10.svg). Stories: [SL-02 und SL-06](../user-stories/SHARED-SHOPPING.md). Gleiche Route, Tab **Settings**; keine erfundene zusätzliche Settings-Route.

- D1/D2/E1–E4: Name, Mitglieder, offene Einladungen, Owner-Übertragung, Entfernen und Widerrufen. Die Owner-Ansicht ist abgebildet; ein Member sieht keine Owner-Aktionen, kann aber selbst austreten.
- E5: Gesamtlöschen mit abbrechbarer Bestätigung; eine Artikelreservierung verhindert es nicht. Owner-Austritt setzt Eigentumsübertragung voraus oder erfolgt durch bewusstes Löschen.
- Tastatur: Tabs, Checkboxen und Aktionen müssen erreichbar sein; Fokus nach Artikelbewegung/-entfernung bleibt nutzbar. Bestätigung besitzt verständliche Beschriftung und Abbrechen. Lange Texte und echte Mobilgeräte bleiben Teil der manuellen Abnahme.

[API-Datenzuordnung](../SHARED-SHOPPING-API.md) · [Produktumfang](../SHARED-SHOPPING-LISTE.md) · [Aktuelle Testnachweise](../../verification/shared-shopping-main.md)
