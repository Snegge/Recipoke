# API-Vertragsfall 1: Rezept-PUT nach verlorener Erfolgsantwort

Operation: `PUT /api/cookbooks/{cookbookId}/recipes/{id}` (US-06). Vertrag: `docs/api/openapi.yaml`.

## Ausgangszustand

Ein aktiver Owner/Editor besitzt eine gültige Sitzung. Rezept R existiert im zugänglichen Kochbuch K mit Titel „Alt“, Version V1 und genau einer Rezept-ID R. V1/V2 bezeichnen echte, unterschiedliche UUIDs, die aus den Antworten übernommen werden. Der Client kennt V1. Alle übrigen gültigen Rezeptfelder bleiben gleich.

## Anfragen

1. `GET /api/cookbooks/K/recipes/R`: 200, Ausgangsversion V1 merken.
2. `PUT /api/cookbooks/K/recipes/R` mit Sitzung, `X-RecipeAtlas: 1`, `Content-Type: application/json` und vollständigem Rezeptbody; `title="Neu"`, `expectedVersion=V1`.
3. Server führt Schritt 2 aus. Die Erfolgsantwort wird auf dem Rückweg verworfen (Proxy/HTTP-Testadapter); der Client sieht einen Timeout.
4. Client sendet exakt denselben PUT-Body einschließlich V1 erneut; kein heimliches Erneuern der Version.
5. Autorisiertes `GET` des Rezepts und der Rezeptliste.

## Erwartete Antworten

- Schritt 2 erzeugt serverseitig **200**, Rezept R mit Titel „Neu“ und neuer Version V2. Diese Antwort erreicht den Client nicht.
- Schritt 4 liefert **409**, `Content-Type: application/problem+json`, `status=409`, `code="concurrency_conflict"`. Keine zweite erfolgreiche Änderung und kein automatisches Überschreiben.
- Schritt 5 liefert **200**, Rezept R mit Titel „Neu“ und derselben Version V2; die Anzahl der Rezepte bleibt unverändert.

## Zustand danach / Abnahmekriterien

- [ ] Genau ein Schreibeffekt, gleiche Rezept-ID, keine zusätzliche Rezeptanlage.
- [ ] V2 ändert sich durch den Wiederholungsversuch nicht.
- [ ] Client liest und klärt den Zustand; er behauptet nicht, 409 sei die ursprüngliche Erfolgsantwort.
- [ ] Automatisierter Nachweis läuft erfolgreich: `python3 tests/api_contract_smoke.py` (Fall 1).

Der Test verwirft die erste Antwort aus Sicht des simulierten Clients; der Prüfer behält V2 nur als Vergleichswert. Kein Netzwerk-Timeout wird als echter TCP-Paketverlust ausgegeben. Ein Rezept-POST besitzt ausdrücklich ein anderes Wiederholungsverhalten und ist nicht Gegenstand dieses Falls.
