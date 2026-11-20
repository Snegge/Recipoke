# Gemeinsame Einkaufslisten

Unabhängige Listen mit `Owner`-/`Member`-Rechten; weder Kochbuchzugriff noch Administration gewähren Mitgliedschaft. Erst angenommene Einladungen an bestehende aktive Konten erlauben Lesen und Schreiben. Beide Rollen bearbeiten Textartikel; Owner verwalten Name, Einladungen, Mitglieder, Eigentum und Löschung.

## Konsistenz und Grenzen

- Eintragsversionen sind von der administrativen Listenversion getrennt. Textbearbeitung reserviert genau einen Eintrag **15 Sekunden ohne Verlängerung**; andere Einträge bleiben unabhängig. Nach Ablauf ist ein neuer Token auf geprüftem Stand nötig.
- Gekaufte Artikel bleiben erhalten. Entfernte Artikel kann nur der löschende Nutzer binnen **fünf Sekunden** wiederherstellen; Bezug ist die ursprüngliche Löschoperation. Wiederholen verlängert die Frist nicht.
- Eine ungewisse Aktion wird mit derselben Operations-ID und unverändertem Inhalt wiederholt. Wirkung und Beleg sind atomar gespeichert; ein Beleg ist kein aktueller Datenstand. Eine neue bewusste Aktion erhält eine neue ID.
- HTTP schreibt; SignalR-LongPolling liefert Invalidierungen. Autorisierte Abfragen nach Ereignis, Öffnen, Fokus, Wiederverbindung und alle 30 Sekunden bei sichtbarer Seite gleichen verpasste Meldungen aus. Benachrichtigung ist keine Zustellgarantie.
- Eine API-Instanz: Abonnements liegen im Prozess, bestätigte Wirkungen/Belege in der Datenbank. Belege bleiben bis zur Listenlöschung und können früheren Artikeltext enthalten. Abgelaufene Wiederherstellungsdaten werden bei späteren Änderungen bereinigt; verbrauchte IDs verhindern verspätete Neuanlage.

Keine Rezeptübernahme, Mengenaggregation, Offline-Bearbeitung oder Entwurfswiederherstellung nach Neuladen. Gesamtlöschung ist dauerhaft und überstimmt Reservierungen. Entscheidungen und Grenzfälle: [ADR 015](architecture/adr/015-shared-shopping-lists.md); Routen und Felder: [API-Entwurf](projekt/SHARED-SHOPPING-API.md).

## Bereitstellung und Wiederherstellung

1. API und Schreibzugriffe stoppen; konsistentes vollständiges SQLite-Backup samt Journals/WAL, Data-Protection-Schlüsseln und Konfiguration sichern. Keine einzelne laufende Datenbankdatei kopieren.
2. Passende Revisionen beider Anwendungen bauen. Das Feature ist auf Main enthalten ([Vergleich](verification/shared-shopping-main.md)); Paketstände aus den Lockdateien übernehmen.
3. SQLite ergänzt `20261021125240_SharedShoppingLists` beim Start. Absolutes `DataDirectory` prüfen; bestehende Konten, Rezepte und Bilder bleiben unverändert. Für PostgreSQL ausschließlich dessen [Migrations- und Sicherungsablauf](cloud-deployment.md) verwenden. `WriteTransaction` erhält die Schreibreihenfolge beider Provider.
4. Same-Origin-Proxy für `/api` einschließlich `/api/shopping-events` und dessen Aushandlung/Long-Polling erhalten. Schreibheader weiterleiten; Proxy-Zeitlimit darf gehaltene Polls nicht vorzeitig abbrechen. Kein WebSocket-Proxy erforderlich.
5. Synthetische Zwei-Konten-Prüfung durchführen. `Down` verweigert den Rückbau; Wiederherstellung verlangt vollständiges Vor-Upgrade-Backup und passende alte Anwendungsversionen. Spätere Schreibdaten vorher berücksichtigen.

## Reproduzierbare Prüfungen

```sh
dotnet build --no-restore
dotnet run --no-build --project tests/Recipoke.Tests
python tests/shopping_integration.py
dotnet ef migrations has-pending-model-changes --no-build --context RecipeDb --project backend/RecipeAtlas.Api
python scripts/export_openapi.py --check
python tests/check_shared_contracts.py ../RecipeAtlasFrontend
python scripts/sync_frontend_contracts.py ../RecipeAtlasFrontend --check
node tests/shopping_events.mjs ../RecipeAtlasFrontend
node tests/shopping_browser.mjs ../RecipeAtlasFrontend /absolute/path/to/chromium
```

SDK-/Python-Voraussetzungen: [README](../README.md#einstieg). Node-Prüfungen benötigen installierte Frontend-Abhängigkeiten; Chromium wird separat bereitgestellt. Alle Runner verwenden temporäre Daten. Ereignis-/Browserprüfungen sind lokale Prüfungen beider Repositories, keine eigenständige Backend-CI-Abdeckung. Im Frontend ergänzen `npm run check:contracts`, `npm test` und `npm run build` die Prüfung.

## Abnahmefälle

Mit zwei synthetischen Konten und getrennten Sitzungen:

1. Liste anlegen, einladen und annehmen: vorher kein Inhalt, danach Zugriff unabhängig von Kochbuchrollen.
2. Verschiedene Artikel gleichzeitig ergänzen; denselben Artikel reservieren: nur ein Bearbeiter, kein fremdes Ändern/Abhaken/Entfernen während der Reservierung.
3. Nach 15 Sekunden alten Token ablehnen; erst neue Reservierung auf geprüftem Stand erlaubt Speichern. Kein stilles Überschreiben.
4. Entfernen und Wiederherstellen: alter Löschauftrag nach Wiederherstellung bleibt wirkungslos; alte Wiederherstellung hebt keine spätere Löschung auf.
5. Antwort nach Commit verlieren: identischer Wiederholungsauftrag bestätigt genau eine Wirkung. Bewusst neuer Auftrag mit gleichem Text erzeugt einen eigenen Artikel.
6. Mitglied entfernen, Konto deaktivieren oder Liste löschen: weitere Zugriffe/Wiederholungen abweisen; keine verspätete Neuanlage.
7. Client ergänzend: Text bei ungewissem Ergebnis/Zugriffsverlust kopierbar, Enter/Fokusverlust speichert, Rücknahme erreichbar; auf 390 × 844 px Fokus und lange Texte prüfen. Kein Wiederanlauf nach Neuladen zugesagt.

Ergebnisse: [ursprüngliche Umsetzung](verification/shared-shoppinglist.md), [Main-Prüfung vom 20.11.2026](verification/shared-shopping-main.md). Produktzuordnung: [Stories und Wireframes](projekt/SHARED-SHOPPING-LISTE.md). Diese Prüfschritte allein belegen keine neue Ausführung.
