# EPIC-01 – Gefundene Rezepte als prüfbaren Entwurf übernehmen

**Ziel:** Nutzer sparen Abschreiben, behalten aber die Kontrolle über übernommene Zutaten und Portionen.

**Priorität / Labels:** P2; `epic`, `extension`, `priority:P2`, `area:imports`, `verification:pending`. Als normales GitLab-Issue mit dem Label exakt `epic` übertragen, keine spezielle Epic-Funktion.

**Grober Umfang:** Bestehender Website-Import sowie Text-/Social-Beschreibungsimport über `POST /api/recipes/import` mit `url` bzw. `text`. Ergebnis ist ein Draft mit `warnings`, `requiresReview`, `originalYield` und optionaler externer Bildreferenz. Nutzer prüfen im vorhandenen Editor und speichern anschließend über den normalen Rezeptablauf.

**Abgrenzung:** Kein automatisches Publizieren oder Speichern; keine Video-/Audio-Transkription, keine Garantie für jede Website. Drittanbieterzugriffe und optionales Gemini/yt-dlp sind Voraussetzungen nur dieses Bereichs. Keine neuen Detailstories im Blueprint.

**Entwicklungsstand:** im Code vorhanden, [Importvertrag und Dokumentation Q-07](../nachweise/QUELLEN.md#q-07--erweiterungen). Live-Provider und Kosten-/Betriebsverhalten nicht verifiziert. Prüfstatus: statisch geprüft; offen.

**Abhängigkeiten:** US-04, US-06, optional US-07. Qualitätsszenario QS-02. Kein eigener Core-Wireframe; der Importdialog ist bewusst nicht Bestandteil WF-04.
