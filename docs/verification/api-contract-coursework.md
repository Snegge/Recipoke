# API-Vertrag und Compose-Nachweis – 10.12.2026

Geprüft wurde die Überarbeitung auf Grundlage des Backend-Standes `dbde0e4` mit den zugehörigen Vertrags-/Prüfwerkzeugänderungen. Die fachliche Backendimplementierung wurde dafür nicht geändert. Python 3.12, .NET SDK 10.0.401, Docker Engine 27.5.1 (Docker Desktop/Linux), Node 24.21.0. Alle HTTP-Prüfungen nutzten isolierte Datenbanken bzw. ein eigens erzeugtes Compose-Projekt und synthetische Konten.

| Ausgeführte Prüfung | Ergebnis |
|---|---|
| `python scripts/api_contract.py` | OpenAPI 3.1.1 gültig, 61 beschriebene Operationen; Referenzen auflösbar |
| `python scripts/export_openapi.py --check` | Runtime-Schemas/Operationen stimmen mit YAML überein; Dokumentroute in Development vorhanden, in Production 404; YAML nicht überschrieben |
| `python tests/api_contract_smoke.py` | 123 HTTP-Status-/Inhaltprüfungen, alle 61 dokumentierten Operationen erfasst |
| `python scripts/verify_compose.py` | Image gebaut, Bootstrap, Compose-Start und dieselben 123 HTTP-Prüfungen erfolgreich; nur eigenes Testprojekt/-volume anschließend entfernt |
| `python tests/concurrency_integration.py` | 111 HTTP-Prüfungen einschließlich gleichzeitigem Schreiben auf dieselbe Version |
| `python tests/accounts_integration.py` | 159 Konto-/Kochbuch-HTTP-Prüfungen plus konkurrierende Einlösung, Eindeutigkeit und Token-Speicherung |
| `node tests/shopping_events.mjs ../RecipeAtlasFrontend` | 8 Live-SignalR- und 29 ergänzende HTTP-Prüfungen |
| `python tests/test_api_contract.py` | 4 Tests: Shape-Drift, neue Route, kaputter Verweis, Erhalt gepflegter Beschreibung |
| `python tests/test_contract_paths.py` | 5 Tests: Synchronisation und lesender Check, Fehlerpfade, Drift |
| `python tests/check_shared_contracts.py ../RecipeAtlasFrontend` | YAML und abgeleitete Frontend-JSON-Kopie sowie Mengenverträge stimmen überein |
| `python scripts/render_api_docs.py --check` | Wiki-Zwischenstand, Beispiele und Endpunktmatrix stimmen mit YAML überein |
| Frontend `npm run check:contracts` | 286 Typ-/Nullability-Prüfungen sowie Pfade, Schreibheader und Mengen-Fingerprints; neues optionales Antwortfeld akzeptiert |
| Frontend `ng test --watch=false --include=src/app/core/services/recipe-api.service.spec.ts` | 5 Tests erfolgreich, einschließlich unbekanntem optionalem Antwortfeld |

## Umfang und Grenzen

Jede dokumentierte HTTP-Operation hat mindestens einen tatsächlich ausgeführten Status-/Inhalttest. Der Coverage-Abgleich im Smoke-Test schlägt bei einer nicht ausgeführten Operation fehl. JSON wird gegen das Antwortschema und zusätzlich gegen fachliche Werte geprüft; Bildbytes werden verglichen, 204-Bodies müssen leer sein. Beispiele sind unter `docs/api/requests.http` auffindbar.

Der Import-Endpunkt wird ohne Modellschlüssel mit 503 und `code=ai_not_configured` geprüft. Es wurde kein kostenpflichtiger oder externer Importanbieter aufgerufen. SignalR ist separat geprüft und nicht als zusätzliche CRUD-Operation gezählt. Der Test zum optionalen Feld verwendet ein festes Lesemodell und den vorhandenen Angular-Service; kein historisches App-Binary wurde gestartet. Beim verlorenen Erfolg wird die erste Antwort aus Sicht des simulierten Clients verworfen; kein physischer Netzwerk-Paketverlust wird behauptet.

Dies ist ein lokaler Nachweis, kein behaupteter gehosteter CI-Lauf oder Produktions-/TLS-Test. Die ursprüngliche Produktions-Compose-Konfiguration bleibt bestehen; für die Abgabe wurde die separate `compose.classroom.yaml` tatsächlich ausgeführt. Bekannte Grenzen (andere Listen noch ohne Pagination, Rezept-POST ohne Idempotenz, Profiländerungen ohne Versionsvorbedingung) sind im Vertrag und im README ausdrücklich ausgewiesen.

Wiki- und Issue-Veröffentlichung werden separat durch erneutes Lesen verglichen und in [publication.json](../api/publication.json) protokolliert.

## Nachtrag: vereinfachter lokaler Start am 10.12.2026

`docker compose up -d --build` wurde mit der neuen Standarddatei `compose.yaml` tatsächlich ausgeführt. Backend und benachbarter Frontend-Checkout wurden gebaut und gestartet. `http://localhost:5080/health` und die Weiterleitung unter `http://localhost:4200/health` lieferten jeweils `200` mit `status=ok`; `/login` lieferte `200` mit der Angular-Anwendung. Das erstmalige Benutzer-Bootstrap bleibt ein ausdrücklicher interaktiver Schritt; bei diesem Start wurde kein Benutzerkonto vorgegeben und keine Anmeldung behauptet.

Projektname und lokales Volume bleiben `recipoke-classroom` / `recipoke-classroom_coursework_data`, entsprechend der bisherigen Kursstartbefehle. Die bisherige HTTPS-Konfiguration liegt jetzt in `compose.production.yaml`; ihre Konfiguration wurde validiert, aber keine Produktionsinstanz gestartet. Benutzerdefinierte frühere Produktions-Projektnamen müssen weiterhin mit `-p` angegeben werden. Der isolierte Backend-Gesamttest verwendet unverändert `compose.classroom.yaml`.
