# API-Vertragsfall 2: Zwei Rezeptänderungen auf derselben Version

Operation: `PUT /api/cookbooks/{cookbookId}/recipes/{id}` (US-06). Vertrag: `docs/api/openapi.yaml`.

## Ausgangszustand

Rezept R in Kochbuch K trägt Titel „Alt“ und Version V1. Zwei unabhängig angemeldete, aktive Owner/Editor-Clients A und B dürfen R bearbeiten. Beide lesen per GET denselben Inhalt und V1. V1 ist die tatsächlich gelesene UUID.

## Anfragen

1. A und B senden GET auf `/api/cookbooks/K/recipes/R`; beide erhalten 200 mit V1.
2. A sendet vollständigen PUT-Body mit `title="Änderung A"`, `expectedVersion=V1`.
3. B sendet unabhängig vollständigen PUT-Body mit `title="Änderung B"`, `expectedVersion=V1`.
4. Schritte 2/3 einmal kontrolliert nacheinander und einmal gleichzeitig über eine Startbarriere auslösen. Beide Requests tragen Sitzung, `X-RecipeAtlas: 1` und `Content-Type: application/json`.
5. Beide Clients lesen R erneut.

## Erwartete Antworten

- Genau einer der beiden PUTs erhält **200**, seine vollständige Rezeptrepräsentation und eine neue Version V2.
- Der andere PUT erhält **409 Problem Details**, `status=409`, `code="concurrency_conflict"`.
- Bei der gleichzeitigen Variante ist nicht festgelegt, welcher Client gewinnt. Zwei 200-Antworten sind unzulässig.
- Die abschließenden GETs liefern **200** mit dem Gewinnerinhalt und V2. Keine Vermischung von Zutaten/Schritten aus beiden Schreibvorgängen.

## Zustand danach / Abnahmekriterien

- [ ] Genau der Gewinnerinhalt ist gespeichert, nicht der unterlegene Entwurf.
- [ ] Alle zum Rezept gehörenden Änderungen sind atomar; keine Teiländerungen des Verlierers.
- [ ] Der Verlierer behält seinen lokalen Entwurf, liest den aktuellen Stand und entscheidet ausdrücklich über einen neuen PUT mit neuer Basisversion.
- [ ] `python3 tests/api_contract_smoke.py` prüft zwei getrennte Clients mit gleicher Basisversion.
- [ ] `python3 tests/concurrency_integration.py` prüft zusätzlich tatsächlich gleichzeitige HTTP-Anfragen und den unveränderten Gewinnerzustand.
