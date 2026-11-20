# Einkaufslisten: Umsetzungsnachweis vom 21.10.2026

Historische Prüfung des Online-Funktionsumfangs in lokalen Arbeitsständen, kein Deployment. Späterer Main-Vergleich: [20.11.2026](shared-shopping-main.md).

| Repository | Branch | Ausgangs-HEAD; geprüfte Umsetzung damals uncommittet |
|---|---|---|
| Backend | `feature/shared-shoppinglist` | `5e798cfd4ffea616d36cca884e9e3b9fac6c6130` |
| Frontend | `feature/shared-shoppinglist` | `dcac417973ee6fee6f38b40d7a5c5be997c7580b` |

Geprüfter Umfang: unabhängige Owner-/Member-Listen, Einladungen, Eigentumsübertragung, Textartikel, Gekauft-Status, feste **15 Sekunden Reservierung ohne Verlängerung**, fünf Sekunden Wiederherstellung, Versionsprüfung, persistente Operationsbelege und Invalidierungen. Nicht Bestandteil: Rezeptübernahme, Mengen, Offline-Betrieb, Neulade-Wiederherstellung, Umordnung oder Sammellöschung.

## Ausgeführte Prüfungen

.NET SDK 10.0.401, EF 10.0.12, Python 3.14.8, Node 24.21.0/npm 11.19.0. SDK bezeichnet den Prüfstand, keinen `global.json`-Pin. Befehle im Backend, sofern nicht anders angegeben; `ALT_DLL` ist der separat erzeugte historische Publish.

| Befehl | Ergebnis |
|---|---|
| `dotnet build --no-restore` | Kein Fehler, eine NU1900-Warnung |
| `dotnet run --no-build --project tests/Recipoke.Tests` | 703 Prüfungen; 13.529 Architekturabhängigkeiten untersucht |
| `python tests/shopping_integration.py` | 73 HTTP-Prüfungen |
| `node tests/shopping_events.mjs ../RecipeAtlasFrontend` | 8 SignalR- und 29 HTTP-Prüfungen |
| `python tests/integration.py` | 63 bestehende HTTP-Prüfungen |
| `python tests/test_sqlite_cleanup.py` | 3 Ressourcenprüfungen; 159 Konten-, 111 Konkurrenz-, 78 Profilassertions |
| `python scripts/publish_pre_concurrency.py AUSGABE`; `python tests/concurrency_upgrade.py ALT_DLL` | Echter Vorversionsbestand einschließlich alter Spalten, Beziehungen, Schlüssel und Cookies erhalten |
| `python tests/shared_editing_upgrade_audit.py ALT_DLL` | 3 Szenarien / 28 HTTP-Prüfungen; migrierte Tokens akzeptieren aktuelle und verweigern veraltete Änderung |
| EF `has-pending-model-changes` | Keine Abweichung zur Migration |
| OpenAPI-Export, Synchronisation, jeweiliger `--check`, `tests/check_shared_contracts.py` | Datenstand und gemeinsame Mengen-/Einheitenquellen gleich; Development/Production-Grenze geprüft |
| `python tests/test_contract_paths.py` | 5 Tests |
| Frontend `npm.cmd test` | 240 Tests in 21 Dateien, davon 29 neue Shopping-Tests in vier Dateien |
| Frontend `npm.cmd run build`; `npm.cmd run check:contracts` | Initial 758,41 kB, Shopping 104,72 kB ohne Budgetwarnung; 266 Vertragsprüfungen |
| `node tests/shopping_browser.mjs ../RecipeAtlasFrontend CHROMIUM` | 14 Prüfungen mit zwei getrennten Sitzungen bei 390 × 844 |

Alle API-Prozesse erhielten vor Migration/Bootstrap ein temporäres absolutes `DataDirectory`. Gleichzeitigkeit wurde mit Barrieren und kontrollierter Uhr statt beliebiger Wartezeiten geprüft. Upgrade verglich gefüllte Altspalten, Mengen/Reihenfolge, Bilder, Rollen, Schlüssel und Sitzungen; danach kamen genau `OptimisticAggregateVersions` und `SharedShoppingLists` hinzu. Rückbaumigration wurde am gefüllten Bestand ohne Datenverlust abgewiesen.

## Fachliche Abdeckung

| Regel | Ausgeführter Nachweis |
|---|---|
| Unabhängige Mitgliedschaft, Annahme, Übertragung/Austritt; kein Admin-Sonderzugriff | SQLite-, HTTP- und Einladungs-Browserfälle |
| Getrennte Eintragsversionen und atomarer Vergleich | Barrieren/HTTP; Eintragsänderung lässt administrative Version unverändert |
| 15 Sekunden, keine Verlängerung, verbrauchte Tokens | Kontrollierte Uhr und Clientzustand; alte Tokens können neue Reservierung nicht freigeben/reaktivieren |
| Fünf Sekunden Wiederherstellung durch denselben Nutzer | SQLite/HTTP und Browser; ID/Inhalt bleiben erhalten |
| Beleg und Wirkung atomar; kein erneutes Löschen nach Wiederherstellung | Rollback-Injektion, parallele Wiederholung, Zustandswechsel und Prozessneustart |
| Andere Nutzlast unter gleicher Operations-ID | Ablehnung statt zweiter Wirkung |
| Aktuelle Rechte vor Wiederholung und Ereigniszustellung | Entzug, Deaktivierung, fremde Listen-/Artikel-IDs, unerlaubtes Watch und Wiederverbindung |
| Gesamtlöschung trotz Reservierung; keine verspätete Neuanlage | HTTP und zwei Browser mit erhaltenem fremdem Entwurf |
| Pflicht-Booleans und Versionsvorbedingungen | Fehlend/ungültig/veraltet einschließlich Wildcard; OpenAPI/Typvergleich |
| Domain-/Transport-/Persistenzgrenzen | Architekturtests, Transaktionsinterceptor und Review der Operationen |

Chromium prüfte Anlage/Einladung/Annahme, gemeinsame Sichtbarkeit, Reservierung gegen fremdes Abhaken/Entfernen, Speichern bei Fokusverlust, Tastaturfokus, Entfernen/Wiederherstellen, horizontales Layout und bestätigtes Löschen trotz eigener `AccessLost`-Meldung. [Mobiler Screenshot](screenshots/shopping-list-mobile.png) visuell geprüft. Kein physisches Gerät oder vollständiger Barrierefreiheitsnachweis.

## Korrekturen während der Umsetzung

- Fehlende `accept`-/`purchased`-Booleans lieferten zunächst 200; `JsonRequired` und Regression sichern 400 ohne Zustandsänderung.
- Unterbrochene Aufträge bei Zugriffsverlust werden ungewiss statt dauerhaft navigationssperrend; eigene bestätigte Austritts-/Löschantwort darf ohne private Daten abschließen.
- Entfernte Artikel mit lokalem Entwurf benötigen ausdrückliches Verwerfen vor weiterer Bearbeitung.
- Alte Umbenennungsbelege dürfen nicht mit einer neuen Datenstandversion kombiniert werden.
- Wiederherstellung verwendet die unveränderliche Lösch-ID unabhängig von einem langsamen Folge-GET.
- Beim Wechsel zwischen offenen/gekauften Abschnitten bleibt Tastaturfokus erreichbar.
- Abgewiesene Übersichtsabfrage stoppt Laden/weitere Anfragen, statt rekursiv neu zu laden.

Gezielte Regressionen und abschließender Review fanden keinen verbleibenden Blocker im geprüften Umfang. Testprozesse, temporärer Alt-Publish, Daten und Browserprofile wurden entfernt; bestehende Benutzerprozesse blieben unangetastet. `git diff --check` erfolgreich; damals kein Commit/Push.

## Grenzen

Eine API-Instanz; Ereignisse ohne Zustellgarantie, 30-Sekunden-Abgleich bei sichtbarer Seite. Belege bleiben bis Listenlöschung und können historische Texte enthalten; keine umfassende Aufbewahrungs-/Löschrichtlinie. Reservierungsablauf kann lange Bearbeitung unterbrechen, Gesamtlöschung ist dauerhaft.

NU1900 verhinderte Schwachstellenmetadatenabfrage. Damalige Frontend-Werkzeughinweise: einer hoch, einer mittel; keine erzwungenen Paketupdates. Python meldete HTTPError-Ressourcenwarnungen, SQLite-Freigabeprüfungen bestanden. Keine gehostete CI, Proxy/TLS-Bereitstellung, echte Mobilgeräte, umfassenden Langlisten-/Offline- oder Live-Importtests. Die damalige Featureprüfung führte keinen Service Worker ein.
