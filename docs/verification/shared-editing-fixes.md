# Gemeinsame Bearbeitung: Korrekturen vom 21.10.2026

Die vier bestätigten Befunde aus dem [Audit](shared-editing-audit.md) sind behoben. Historische Basis: Backend `1edf4ef4e00224516d3e52a8bae1e838db86f69f`, Frontend `1b5db9b9e74ebe9fa516b4dc3da5305eb008fb9a`, jeweils `feature/shared-editing`; Änderungen waren bei dieser Prüfung uncommittet.

## Änderungen

| Befund | Korrektur |
|---|---|
| F1: Zutaten-Prüfzustand | `RecipeEditorForm.applyRecipe` behält lokale Controls, zugehörige Prüfmetadaten und offene Schnelleingabe bei lokaler Abschnittswahl. Bewusstes Ersetzen durch Serverdaten leert Feld und Status zusammen; Abbruch/Sitzungsablauf nicht. |
| F2: dauerhaftes Erstladen | Sitzungswechsel setzt den Ladezustand zurück; Epoch-Prüfungen verwerfen weiterhin verspätete private Antworten. |
| F3: Windows-Fingerprints | `Path.as_posix()` erzeugt plattformstabile Manifest-Schlüssel; Hashes und Vertragsinhalte unverändert. |
| F4: Prozessstart | Browserrunner startet Angulars JavaScript-CLI mit Node, behandelt Startfehler und bereinigt nur gestartete Kinder. Der Auditadapter braucht keinen Start-Workaround mehr. |

Betroffen: Frontend-Editor, dessen Tests/Browserrunner sowie Backend-Synchronisationsskript und Werkzeugtests. API, Rechte, Domain, Schema, Abhängigkeiten und Lockdateien blieben unverändert. Die ursprünglichen drei Editorregressionen und der Fingerprinttest scheiterten vor der Korrektur erneut; keine bestehende Assertion wurde entfernt oder abgeschwächt.

## Erneut ausgeführte Prüfungen

Windows, gleiche Werkzeuge wie im Audit. `PY` ist der dort dokumentierte Python-3.14-Interpreter; Pfadargumente bezeichnen die beiden lokalen Checkouts und Chromium.

| Befehl | Ergebnis |
|---|---|
| Frontend `npm.cmd test -- --include=src/app/features/recipes/pages/recipe-editor/shared-editing.audit.spec.ts` | 9/9: ursprüngliche Fehler, Control-Identität, Serverersatz, Abbruch und Sitzungsablauf |
| Frontend `npm.cmd test` | 211/211 in 17 Dateien |
| Frontend `npm.cmd run build`; `npm.cmd run check:contracts` | 757,00 kB initial, unveränderte Grenze; 191 Vertragsprüfungen |
| `PY tests/test_contract_paths.py` | 5/5 einschließlich portabler Schlüssel und schreibfreier Prüfpfade |
| `PY tests/shared_editing_contract_audit.py FRONTEND` | 1/1 am tatsächlichen Checkout |
| `PY tests/check_shared_contracts.py FRONTEND`; `PY scripts/sync_frontend_contracts.py FRONTEND --check` | Inhalt und Fingerprints gleich, keine Schreibwirkung |
| Frontend `node tests/browser-accounts-smoke.mjs BACKEND CHROMIUM` | 78 Prüfungen direkt mit repariertem Runner |
| `RECIPOKE_AUDIT_MOBILE=1`, danach `node tests/shared_editing_browser_audit.mjs FRONTEND BACKEND CHROMIUM` | 111 überlappende Prüfungen mit 50 Zutaten/Schritten bei 390 × 844; historische Screenshots nicht ersetzt |
| `node tests/shared_editing_browser_startup_test.mjs FRONTEND BACKEND` | Fehlender Browser führt zu kontrolliertem Fehler und vollständiger Bereinigung des eigenen Testverzeichnisses |

Zusätzliche Serverersatztests belegten zunächst die notwendige gemeinsame Leerung von Schnelleingabe und Status. Vier Abbruch-/Ablauffälle ergänzten die Prüfung nach Review. Der Startfehlertest grenzt seine Ressourcen von Nodes separatem Compile-Cache ab. Abschließender Review: kein verbleibender konkreter Fehler in F1–F4; `git diff --check` erfolgreich, keine Testprozesse/-daten zurückgelassen.

## Grenzen

Breite Backend-HTTP-/Migrationssuiten wurden für diese Editor-/Werkzeugkorrekturen nicht wiederholt; ihre Auditnachweise bleiben historisch. Die dort genannten Split-Read-, Zielzeilen- und Deploymentlücken sind nicht durch die Reparatur als geprüft zu werten. Keine erneute Geräte-, Live-Anbieter-, Produktiv- oder Schwachstellenprüfung; kein Commit oder Push bei diesem Reparaturlauf.
