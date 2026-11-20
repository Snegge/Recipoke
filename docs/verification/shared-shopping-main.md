# Shared Shopping List: Vergleich Feature-Branch und Main

Stand: **20.11.2026**. Ergebnis: Die bestehende gemeinsame Online-Textliste ist in den aktuellen Main-Ständen enthalten und funktioniert in den unten ausgeführten lokalen Prüfungen. Kein Anwendungscode wurde dafür geändert. Das Ergebnis ist keine neue Produktions- oder PostgreSQL-Abnahme.

## Geprüfte Revisionen

| Repository | Feature | Main-Basis |
|---|---|---|
| Backend | `092da51534021d252ee097bc279dbf4ca54d57fb` | RLP `7082387da89783e7810d254e6d3ae184d5c3c862` |
| Frontend | `2ccb6fd0506f2155ff6aab042de83c6be9709d53` | frisch abgefragtes `origin/main`, `92785e5c095518ea6f9947ad1585dc09e412edb9` |

Beide Feature-Commits sind Vorfahren ihres jeweiligen Main-Stands (`git merge-base --is-ancestor`, Exit 0). Der lokale Frontend-Branch `main` war veraltet und wurde ausdrücklich nicht als Nachweis verwendet. Die laufenden Änderungen im Frontend-Arbeitsverzeichnis blieben unverändert; die Tests liefen in einem separaten Checkout von `origin/main` mit den bereits installierten Dependencies über eine lokale Junction. Es wurde keine neue unabhängige `npm ci`-Installation geprüft.

## Inhaltlicher Vergleich

- Backend-Shopping-Domain, Endpunkte, DTOs, Realtime-Code, Persistenzkonfiguration, Shopping-Tests und OpenAPI-Vertrag stimmen mit dem Feature-Branch überein.
- In `ShoppingLists`, `ShoppingOperations` und `ShoppingReservations` wurden insgesamt sechs direkte Transaktionsstarts durch `WriteTransaction.BeginAsync` ersetzt. SQLite behält Serializable-Transaktionen. PostgreSQL nutzt die spätere ReadCommitted-Transaktion mit Advisory Lock und 15 Sekunden Lock-Timeout. Diese zentrale Provider-Erweiterung ist der relevante Unterschied, nicht ein fehlender Shopping-Ablauf.
- Frontend-Shopping-Komponenten, Zustandsverwaltung, Events, Service und Modelle sind zwischen Feature und aktuellem `origin/main` unverändert. Der mobile Browsertest auf Main verwendet die tatsächlichen List-/Settings-Tabs und die Undo-Snackbar.
- Bestehende Runbooks benannten noch die ursprünglichen Feature-Branches und SQLite als alleinigen Deployment-Pfad. Die Ergänzung verweist jetzt auf Main und trennt SQLite-Upgrade vom PostgreSQL-Runbook.

## Ausgeführte Prüfungen

Alle Prozesse nutzten lokale, wegwerfbare Daten und synthetische Konten. Keine Produktionsdatenbank, kein bezahlter Modellaufruf, kein GitHub-Push und keine Live-Wiki-/Issue-Änderung.

| Prüfung | Ergebnis |
|---|---|
| `dotnet build --no-restore` | Exit 0, keine Warnungen/Fehler |
| `dotnet run --no-build --project tests/Recipoke.Tests` | 703 Checks erfolgreich; enthält Domain, Shopping-Operationen, SQLite und Architektur |
| `python tests/shopping_integration.py` | 73 Shopping-HTTP-Checks erfolgreich: Einladungen, Rechte, Reservierungen, Undo, Retry und Neustart |
| `node tests/shopping_events.mjs <isoliertes Frontend-main>` | 8 SignalR- und 29 isolierte HTTP-Checks erfolgreich: Entzug, Deaktivierung und Reconnect |
| Frontend-main: `npm.cmd test` | 257 Tests in 22 Dateien erfolgreich |
| Frontend-main: `npm.cmd run build` | Exit 0, Initialbundle 770,99 kB, Shopping-Bundle 151,28 kB |
| `tests/check_shared_contracts.py` und `scripts/sync_frontend_contracts.py --check` | OpenAPI, Mengen-Fixtures und Einheiten stimmen überein |
| `node tests/shopping_browser.mjs <isoliertes Frontend-main> <Chrome>` | 14 echte Chromium-Prüfungen mit zwei isolierten Kontexten bei 390 × 844 erfolgreich |

Der Browsercheck führt Anlage, Einladung/Annahme, gemeinsam sichtbare Artikel, Reservierung, Blur-Speichern, Purchased mit Tastatur/Fokus, Entfernen/Undo, Einstellungen und bestätigtes Gesamtlöschen mit erhaltenem fremdem Entwurf aus. [Aktueller Screenshot](screenshots/shopping-main-mobile.png). Das historische Bild des ursprünglichen Feature-Berichts wurde separat erhalten.

## Grenzen und Review

Nicht neu geprüft: PostgreSQL-/Render-Deployment, echte iOS-/Android-Geräte, längere Unterbrechungen oder Last mehrerer API-Instanzen. In-Memory-Abonnements unterstützen weiterhin einen API-Prozess. Ereignisse sind best-effort; 30-Sekunden-Refresh bei sichtbarer Seite, Fokus und Reconnect dienen der Wiederherstellung eines aktuellen autorisierten Stands.

Rezeptübernahme, Mengenaggregation, Offline-Schreiben und Entwurfswiederherstellung nach Reload sind nicht implementiert. Der Funktionsvergleich behauptet diese Fähigkeiten nicht. Die [Story-Kriterien](../projekt/user-stories/SHARED-SHOPPING.md) bleiben als Review-/Abnahmecheckliste offen, auch wenn automatisierte Teilnachweise vorliegen.

Arbeitsbranch: `docs/shared-shopping-list-review`, von RLP-Main abgezweigt. Wiki-Ergänzungen und Issue-Texte liegen ausschließlich als Branch-Entwürfe vor. Der Draft-MR soll manuell geprüft, ergänzt und vom Nutzer gemergt werden. Vor späterem Wiki-Publishing erneut mit den Live-Seiten vergleichen.
