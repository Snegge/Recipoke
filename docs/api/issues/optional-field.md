# API-Vertragsfall 3: Alte App toleriert neues optionales Rezeptfeld

Operation: `PUT /api/cookbooks/{cookbookId}/recipes/{id}` (US-06). Vertrag: `docs/api/openapi.yaml`.

## Ausgangszustand

Ein Client mit dem bisherigen Recipe-Antwortmodell kennt unter anderem `id`, `title`, `ingredients`, `steps` und `version`, aber kein `preparationHint`. Ein aktiver Owner/Editor hat Rezept R mit Version V1 gelesen. Die neue Server-/Testadapterantwort ergänzt nur das optionale Antwortfeld; bestehende Namen, Typen und Bedeutungen bleiben gleich.

## Anfragen

1. Der alte Client sendet den bereits gültigen vollständigen Rezept-PUT mit `expectedVersion=V1`, Sitzung, `X-RecipeAtlas: 1` und `Content-Type: application/json`.
2. Der Testadapter liefert die reguläre Erfolgsantwort plus `"preparationHint":"Vor dem Servieren umrühren"` aus. Das neue Feld ist nicht Bestandteil des Schreibrequests und kein neues Pflichtfeld.
3. Derselbe Test wird ohne `preparationHint` wiederholt, auf einer frisch gelesenen Version.
4. GET von R zur Kontrolle des Serverzustands.

## Erwartete Antworten und Clientverhalten

- PUT: **200 application/json** mit korrekten bisherigen Feldern und neuer Version V2; im Erweiterungsfall zusätzlich `preparationHint`.
- Alter Client akzeptiert beide Varianten, zeigt bekannte Rezeptdaten weiter an und verwendet V2 für die nächste bewusste Änderung.
- Kein Parserfehler, kein unnötiger Wiederholungs-PUT und kein zusätzlicher Schreibzugriff allein wegen des unbekannten Feldes.
- GET: **200**, gespeicherte Rezeptdaten entsprechen genau dem akzeptierten PUT; das rein zusätzliche Antwortfeld verursacht keine weitere Serveränderung.

## Zustand danach / Abnahmekriterien

- [ ] Bekannte Inhalte bleiben mit und ohne Zusatzfeld gleich nutzbar.
- [ ] Keine zweite Speicherung, neue Rezeptanlage oder Versionsänderung durch das Lesen des Zusatzfeldes.
- [ ] `tests/api_contract_smoke.py` prüft ein festes bisheriges Lesemodell gegen eine erweiterte Antwort.
- [ ] Frontend-Test `recipe-api.service.spec.ts` prüft den bestehenden Angular-Service mit zusätzlichem Antwortfeld und ohne weiteren Request.

Das optionale Feld ist eine synthetische Erweiterung im Test, keine neu implementierte Produktfunktion. Die automatisierten Nachweise verwenden den bisherigen Reader/Service, kein archiviertes historisches App-Binary. Ein manueller Lauf mit einem solchen Alt-Build kann ergänzend erfolgen. Entfernte/umbenannte Felder und neue Pflichtfelder sind ausdrücklich nicht durch diesen Kompatibilitätsfall erlaubt.
