# Gemeinsame Bearbeitung: Audit vom 21.10.2026

**Historischer Befund vor Korrektur.** F1–F4 wurden anschließend behoben; [Korrekturen und erneute Prüfungen](shared-editing-fixes.md) dokumentieren den Folgestand. Das Audit fand keinen Datenverlust oder Rechteverstoß in den ausgeführten Backend-Fällen, aber zwei Editorfehler und zwei Windows-Werkzeugfehler. Deshalb war die damalige Gesamtfreigabe offen.

## Prüfstand und Verfahren

| Repository | Branch | Geprüfter HEAD |
|---|---|---|
| Backend `D:/Programmier Umgebung/RecipeAtlas` | `feature/shared-editing` | `1edf4ef4e00224516d3e52a8bae1e838db86f69f` |
| Frontend `D:/Programmier Umgebung/RecipeAtlasFrontend` | `feature/shared-editing` | `1b5db9b9e74ebe9fa516b4dc3da5305eb008fb9a` |

Windows 10 x64; .NET SDK 10.0.401, Runtime/EF/SQLite/EF-Tool 10.0.12, Node 24.21.0, npm 11.19.0, Python 3.14.8, Angular 22.2.1, CLI/Build 22.2.2, Vitest 4.1.11. SDK war entgegen damaliger README nicht durch `global.json` gepinnt. Python-/npm-Aliase waren eingeschränkt; installierter Interpreter und `npm.cmd` funktionierten.

Geprüft wurden Quellpfade, ADRs 001–014, Verträge und tatsächliche Runner. Vorherige Testergebnisse wurden nicht als aktuelle Ausführung übernommen. API-/Bootstrap-Aufrufe nutzten ausschließlich explizite temporäre `DataDirectory`-Pfade, Loopback-Ports und getrennte Sitzungen. Upgrade verwendete nur seinen synthetischen Altbestand. Kein Live-Import, Modellaufruf oder Zugriff auf die vorhandene Datensicherung. Produktcode, vorhandene Assertions, Abhängigkeiten und Konfiguration blieben unverändert; kein Commit oder Push.

## Ausgeführte Prüfungen

Alle Ergebnisse beziehen sich auf den obigen Stand. `PY` bezeichnet den installierten Python-3.14-Interpreter; `FRONTEND`, `BACKEND`, `CHROMIUM` und `ALT_DLL` sind die jeweiligen lokalen Pfade.

| Befehl / Verfahren | Ergebnis |
|---|---|
| `dotnet restore --locked-mode`; `dotnet build --no-restore` | Erfolgreich; Build ohne Fehler, zwei NU1900-Warnungen |
| `dotnet run --no-build --project tests/Recipoke.Tests` | 627 Prüfungen; Architekturprüfung untersuchte 9.658 Signatur-/IL-Abhängigkeiten |
| `PY tests/integration.py` | 63 HTTP-Prüfungen einschließlich Neustart |
| `PY tests/test_sqlite_cleanup.py` | 3 Ressourcenprüfungen mit 159 Konten-, 111 Konkurrenz- und 78 Profil-HTTP-Prüfungen; HTTPError-Ressourcenwarnungen ohne Assertionfehler |
| `PY tests/shared_editing_audit.py` | 10 Szenarien / 73 HTTP-Prüfungen |
| `dotnet tool restore`; EF `migrations list --no-connect`; `has-pending-model-changes` | EF 10.0.12, fünf Migrationen, keine Modellabweichung; kein angewendeter DB-Status ermittelt |
| `PY scripts/publish_pre_concurrency.py AUSGABE`; `PY tests/concurrency_upgrade.py ALT_DLL` | Historischen Stand aus Git reproduziert; sämtliche alten Spalten, Beziehungen, Schlüssel und Sitzungen erhalten |
| `PY tests/shared_editing_upgrade_audit.py ALT_DLL` | 3 Szenarien / 28 HTTP-Prüfungen; migrierte Versionen nutzbar |
| `PY scripts/export_openapi.py --check`; `PY tests/test_contract_paths.py` | Gleicher Datenstand, Development verfügbar/Production 404; vier Pfadtests erfolgreich |
| `PY tests/check_shared_contracts.py FRONTEND` | Verträge semantisch gleich |
| `PY scripts/sync_frontend_contracts.py FRONTEND --check` | Exit 2 trotz gleicher Inhalte: F3 |
| `PY tests/shared_editing_contract_audit.py FRONTEND` | Eine reproduzierbare fehlgeschlagene Regression: F3 |
| Frontend `npm.cmd run check:contracts`; `npm.cmd run build` | 191 Vertragsprüfungen; 757,00 kB initiales Paket, bestehende Grenzen eingehalten |
| Frontend `npm.cmd test` | Vor Ergänzung 202 erfolgreich; danach 202 erfolgreich und drei neue fehlgeschlagen, insgesamt 205 in 17 Dateien: F1/F2 |
| Frontend `node tests/browser-accounts-smoke.mjs BACKEND CHROMIUM` | Startfehler `ENOENT` vor Browserprüfungen: F4 |
| `node tests/shared_editing_browser_audit.mjs FRONTEND BACKEND CHROMIUM` | Mit temporärem Windows-Startadapter 78 Browserprüfungen erfolgreich |
| Derselbe Aufruf mit `RECIPOKE_AUDIT_MOBILE=1` | 111 überlappende Prüfungen, lange Listen und 390 × 844 px |

Sandbox-Prozessstarts scheiterten teilweise vor Assertions; autorisierte isolierte Wiederholungen erreichten die genannten Ergebnisse. Die Prüfzahlen sind Assertions bzw. Anfragen, keine Summe eindeutiger Testfälle. Insbesondere 78 und 111 Browserprüfungen überlappen. NU1900 blieb auch beim Netzwerk-Wiederholungsversuch: keine Aussage über Schwachstellenfreiheit.

## Abdeckung und Aussagegrenzen

**Geprüft** bedeutet ausgeführter Fall; **gesichtet** bedeutet Quellcodebeleg ohne gesondert erzwungenen Grenzfall.

| Bereich | Nachweis / Einstufung |
|---|---|
| Domain ohne Framework, Endpunkt-/Anwendungsgrenzen | Architekturtests einschließlich negativer Probe erfolgreich; vollständige Orchestrierung zusätzlich gesichtet |
| Aktuelle Sitzung, Passwortwechsel, Deaktivierung/Reaktivierung | Konten-HTTP geprüft; alte Cookies bleiben nach Reaktivierung ungültig |
| Einladungszustände, Administratorgrenze, Namenskonflikt und Rollback | Konten-/Konsolentests geprüft; parallele Einlösung ergibt 204/400 und genau ein Konto |
| Rollen, fremde/verschachtelte Kennungen, Administrator ohne Mitgliedschaft | HTTP geprüft; kein fremder Inhalts-/Bildzugriff, auch nicht bedingt per Bild-Header |
| Rechteänderung gegen laufenden Schreibzugriff | Deterministischer Transaktionsinterceptor geprüft; wartender Entzug überholt autorisierte Änderung nicht |
| Rechte nach fehlgeschlagenem Versionsvergleich | Rollback-/Deaktivierungsfall geprüft; enge Zielzeilenlöschung bleibt gesichtet, siehe Lücken |
| Zwei Rezeptänderungen mit derselben Version | Gleichzeitige Anfragen: 200/409; Gewinnerdaten einschließlich Zutaten/Schritten vollständig erhalten |
| Zutaten-/Schritt-/Reihenfolge-/Fotoänderung | Versionsfortschritt geprüft; andere Rezepte und Kochbuchversion bleiben unabhängig |
| Bild- und Kindzeilenatomarität, veraltete Löschung | Injektion/HTTP geprüft; 412 erhält Bestand, abgewiesenes Erstbild erzeugt keinen verwaisten Blob |
| EF-Versionsprädikat | Unabhängige DbContexts erzeugen echten CAS-Fehler; Zuordnung aller Mutationspfade zusätzlich gesichtet |
| Inhalt und Version zusammengesetzter GETs | Normale Antworten geprüft; erzwungene Unterbrechung zwischen Teilabfragen nicht ausgeführt |
| Kochbuchmetadaten, Mitglieder, Einladungen, Austritt | Konkurrenz/Versionswechsel/Eindeutigkeit geprüft; Austritt 204 ohne geschützte Antwort |
| Kochbuchlöschung | Veraltete Version rollt vorherige Kindlöschungen zurück; Eigentum bleibt unveränderlich |
| Vorbedingungen | Fehlend 428, ungültig 400, veraltet JSON 409/Header 412; `concurrency_conflict` ohne aktuelle Inhalte/Version. Wildcard/schwache/mehrere Tags abgewiesen; zitierter leerer Token nur gesichtet |
| Text-/Bildfolge | Komponententests prüfen neue Version, Teilerfolg, erhaltenes Bild und Wiederholung nur des Bilds; vollständige Browser-Fehlerinjektion offen |
| Konfliktvergleich und erneute Änderung | Vergleich speichert nicht; expliziter Speichern, erneuter Konflikt, Abbruch und geschützte Navigation geprüft; lokaler Zutatenzustand fehlerhaft: F1 |
| Sitzung während Erstladen | Neue Regression fehlgeschlagen: F2; spätere private Antworten werden trotzdem verworfen |
| Netzwerk-/Rechtefehler und Kontowechsel | Komponententests prüfen Kopierbarkeit, getrennte Fehler, Antwortalter und private Zustandsbereinigung |
| Mitgliedsaktionen im Client | Angezeigte Version, keine automatische Wiederholung, Sperre bei ungesicherten Metadaten geprüft |
| Darstellung/Tastatur | Chromium mit 50 Zutaten/50 Schritten, 320/390 px und Fokusprüfung; keine physische Geräteabnahme |
| Upgrade und Modell | Alte Spalten, Rollen, Mengen, Reihenfolgen, Bilder, Schlüssel, Cookies, individuelle Versionen und Fremdschlüssel geprüft |
| Deployment | Konfiguration gesichtet; Container/TLS/produktive Wiederherstellung nicht ausgeführt |

## Befunde vor Korrektur

### F1 – P2: Konfliktvergleich verliert Zutaten-Prüfzustand

`recipe-editor-form.ts` setzte in `applyRecipe` lokale Prüfmetadaten und den Status offener Schnelleingabe zurück; `recipe-editor-coordinator.ts` verwendete diesen Pfad auch beim Behalten lokaler Zutaten.

- Reproduktion A: Nach Versionskonflikt `200 g cheese` in der Schnelleingabe belassen, lokale Zutaten wählen, Vergleich übernehmen. Text bleibt sichtbar, `ingredientDraftPending` wird gelöscht und Speichern ist fälschlich möglich; die zusätzliche Zutat fehlt im Befehl.
- Reproduktion B: `1 cup milk` erzeugt `236.588 ml` mit Prüfpflicht. Nach derselben Auswahl bleibt die Menge, aber `requiresReview` verschwindet; Speichern geht ohne Bestätigung.

Zwei Tests in `shared-editing.audit.spec.ts` belegen die Fälle. Korrekturrichtung: lokale Controls samt Prüfmetadaten behalten; offene Eingabe nur zusammen mit ihrem sichtbaren Feld bei bewusstem Verwerfen löschen.

### F2 – P2: Sitzungsablauf lässt Erstladen dauerhaft aktiv

Rezept-/Einheiten-GET verzögern, Sitzung vor Antwort beenden, Antwort abschließen. Epoch-Prüfung verwirft korrekt die alten Daten, überspringt aber den Finalizer; der Sitzungswechsel setzt `loading()` nicht zurück. Die Ladeanzeige verdeckt die Wiederherstellungsmeldung. Dritter Test in `shared-editing.audit.spec.ts`. Korrekturrichtung: Ladezustand im Sitzungswechsel freigeben, Epoch-Schutz erhalten.

### F3 – P3: Fingerprintvergleich scheitert an Windows-Pfadtrennern

`scripts/sync_frontend_contracts.py` erzeugte Manifest-Schlüssel mit `str(relative_path)` und damit Backslashes. Das vorhandene Manifest nutzt `/`; semantischer Vergleich und 191 Typprüfungen bestanden, der Synchronisationscheck endete dennoch mit 2. `tests/shared_editing_contract_audit.py` reproduziert den Fehler. Korrekturrichtung: POSIX-Pfadschlüssel statt plattformspezifisch neu erzeugter Vertragsdateien.

### F4 – P3: Browserrunner startet Angular unter Windows nicht

Direktes Starten von `node_modules/.bin/ng` führte vor Browserassertions zu `ENOENT` und unbehandeltem Prozessfehler. Der Auditadapter startete stattdessen Angulars JavaScript-Einstieg mit Node; 78/111 Prüfungen bestanden. Korrekturrichtung: portabler Start sowie behandelte Startfehler und Bereinigung nicht gestarteter Kinder.

## Upgrade und Browserbelege

Vorversion: `0ce197661b0760d1300cce3efcff097715f2e492`, Schema bis `20261018100818_CookbookInvitationsAndProfiles`. `publish_pre_concurrency.py` benötigt diesen Commit und ein leeres Ausgabeverzeichnis. Test erstellt den Bestand mit der echten alten API und ersetzt nur im temporären Verzeichnis die Binärversion. `20261018164322_OptimisticAggregateVersions` ergänzt individuelle GUIDs und verweigert unsicheren Rückbau.

Verglichen wurden alle bisherigen Spalten, Editor-Mitgliedschaft, Mengen `''`, `1/2`, `2-3`, `0.125`, Zutaten-/Schrittreihenfolge, Bilder/Cover, Schlüssel und gültige Cookies **vor** Testmutationen. Rezept und Kochbuch akzeptieren danach die aktuelle Version und weisen veraltete Änderungen ab; Rezeptänderung lässt Kochbuchversion unverändert.

Visuell geprüfte synthetische Aufnahmen: [Konflikt bei 320 px](screenshots/mobile-conflict-review.png), [langer Vergleich bei 390 × 844](screenshots/mobile-long-conflict-review-390.png). Browserfälle umfassen getrennte Sitzungen, echten veralteten Speichern, Vergleich/Abbruch, vollständige Abschnittswahl, explizites Speichern und Tastaturfokus. F1/F2 wurden in Komponententests reproduziert, nicht durch manuelle Browserbedienung.

## Offene Prüfungen

- Kein erzwungenes Schreiben zwischen Split-GET-Teilabfragen und kein absichtlich ausgelöstes Datenbank-Sperrzeitlimit. Andere Provider-/Integritätsfehler werden nicht als Versionskonflikt umgedeutet.
- Nach Rollback prüfen Mitgliederänderung und Einladungswiderruf den Kochbuchzugriff, nicht immer die Zielzeile erneut. Deren zwischenzeitliche Entfernung könnte als normaler Konflikt erscheinen. Kein unberechtigter Schreibzugriff nachgewiesen; deterministischer Zielentfernungstest fehlt.
- Bildrequest nach erfolgreichem Textspeichern im echten Browser gezielt verzögern und Fremdänderung einschieben; Teilerfolg, Vergleich und reine Bildwiederholung prüfen. Komponentenfälle ersetzen diese vollständige Sequenz nicht.
- Physische Geräte, andere Browser, vollständige Barrierefreiheit, Offline-/Service-Worker-Verhalten, Alt-Upgrades vor Konten/Profilen, gehostete CI, Live-Anbieter, TLS, Container und produktive Wiederherstellung wurden hier nicht geprüft.

Nach dem Audit blieben nur Berichte, Regressionstests und zwei Screenshots als neue Arbeitsdateien. Bestehende Sicherung blieb unverändert; temporäre Prozesse/Daten wurden entfernt. Keine Produktänderung oder Veröffentlichung im Audit. Maßgeblich für den Reparaturstatus ist der [Folgebericht](shared-editing-fixes.md).
