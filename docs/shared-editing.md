# Gemeinsames Bearbeiten: Vertrag, Betrieb und Prüfung

## Ausgangspunkt und Verantwortung

[ADR 014](architecture/adr/014-optimistic-concurrency.md) begründet die unabhängigen Rezept-/Kochbuchversionen. EF-Versionsvergleich und Transaktionen schützen Schreibzugriffe; der Client entscheidet ausdrücklich über einen neuen Versuch. Versionen gewähren keine Rechte. Verträge und Releases beider Anwendungen müssen zusammenpassen.

```mermaid
sequenceDiagram
  participant A as Editor A
  participant B as Editor B
  participant API as Anwendungsoperation
  participant DB as Datenbank
  A->>API: GET Rezept
  API-->>A: Inhalt + Version v1
  B->>API: GET Rezept
  API-->>B: Inhalt + Version v1
  A->>API: PUT expectedVersion=v1
  API->>DB: Schreibtransaktion, Rechteprüfung, UPDATE WHERE Version=v1
  DB-->>API: 1 Zeile, Commit mit v2
  API-->>A: Inhalt + v2
  B->>API: PUT expectedVersion=v1
  API->>DB: Rechteprüfung, versionierter Schreibzugriff
  DB-->>API: 0 Zeilen
  API->>DB: Rollback, frische Rechte-/Existenzprüfung
  API-->>B: 409 concurrency_conflict, keine Inhaltsdaten
  B->>API: autorisiertes GET
  API-->>B: Inhalt + v2
  Note over B: Explizit vergleichen/anwenden, danach explizit speichern
```

## Mutationstabelle

Routen bleiben vorhanden; Cookie, `X-RecipeAtlas: 1`, Rollen, Mengenstrings/Units und Nullability bestehender Felder bleiben erhalten.

| Operation | Erwartung | Erfolg |
|---|---|---|
| Rezept-PUT | JSON `expectedVersion` | 200 Rezept mit `version` |
| Rezept-DELETE | starkes `If-Match` | 204 |
| Rezeptbild PUT/DELETE | starkes `If-Match` | 200 `{ imageUrl, version, updatedAtUtc }` |
| Kochbuch-PUT | JSON `expectedVersion` | 200 Kochbuch mit `version` (bisher 204) |
| Kochbuch-DELETE | starkes `If-Match` | 204 |
| Kochbuch-Cover PUT/DELETE | starkes `If-Match` | 200 Kochbuch (DELETE bisher 204) |
| Member-POST, Rollen-PUT | JSON `expectedVersion` | 200 `{ version }` (bisher 204) |
| Member-/Invite-DELETE | starkes `If-Match` | 200 `{ version }`; Selbstentfernung 204 |
| Leave-POST | JSON `expectedVersion` | 204, keine Inhalte nach Zugriffsentzug |
| Invite-Antwort POST | JSON `accept`, `expectedVersion` aus `cookbookVersion` der Inbox | 204 |

Rezept- und Kochbuch-GET/POST liefern zusätzlich `version`; Members-GET liefert jetzt `{ cookbook, members }`. Inbox-Repräsentationen enthalten `cookbookVersion`. Rezeptlisten bleiben effiziente reine Lesekarten ohne Update-Token; vor Bearbeitung wird die Detailrepräsentation geladen. Initiale Einladungen bei Kochbuch-Erstellung gehören zur Erstellung, nicht zu einem Schreibzugriff an einem bestehenden Aggregat.

Fehlender Token führt zu 428, ein ungültiger/leer übergebener JSON-Token zu 400. Einzelner starker Header: `If-Match: "aabbccdd-...."`, keine Wildcard, kein `W/`, keine Liste. JSON-Konflikt: 409; Headerkonflikt: 412; beide `code: concurrency_conflict` im bestehenden Fehlerformat. 401/403/404 für Session, Rolle und unzugänglichen Scope bleiben maßgeblich. Auth-Prüfungen werden nach fehlgeschlagenem CAS und Rollback wiederholt. Transportfehler, Mengenvalidierung und vorhandene Bildgrößen-/Signaturprüfungen bleiben eigene Fehlerfälle. Kein pauschales Umdeuten anderer DB-Fehler.

## Clientzustand und partielle Speicherung

Ausgangsversion, neu geladener Serverstand und lokaler Entwurf bleiben getrennt; Formularfelder enthalten keine Version. Zutaten/Schritte werden als vollständige geordnete Abschnitte gewählt, nicht automatisch zusammengeführt. Auch ungültige Rohtexte bleiben beim Vergleich unverändert. Fehlgeschlagenes GET löst keinen Konflikt auf. Bei 403/404 bleiben lokale Felder/Bilder kopierbar; ausdrücklicher Kontowechsel verwirft private Zustände. Keine private Browserstorage-Kopie; verspätete Antworten werden anhand Sitzungsstand und Lebensdauer ignoriert.

Text und Bild sind zwei HTTP-Aufrufe. Nach erfolgreichem Textsave bleibt dessen ID/Version gültig, auch wenn das Bild wegen Netzwerk, Rechten oder Version scheitert. Ohne neue Textänderung wiederholt ein ausdrücklicher Versuch nur das Bild. Entsprechendes gilt für Kochbuchdetails/Cover. Ein Vergleich speichert nicht; wählbare Quellen verlangen ausdrückliche Auswahl. Unter 600 px stehen sie untereinander, mit Scrollen und Tastaturbedienung.

Mitgliedsaktionen verwenden die Version der angezeigten Liste, keinen unmittelbar vorher heimlich erneuerten Token. Ungesicherte Metadaten/Cover sperren sie bis Speichern oder bestätigtem Verwerfen. Ein Konflikt erneuert nur die Anzeige; jede Aktion muss neu gewählt werden. Veraltete Löschung verlangt aktuelles Lesen und neue Bestätigung. Kochbuchlöschung umfasst alle enthaltenen Rezepte, ohne deren Einzelversionen zu prüfen; die angezeigte Anzahl ist kein eingefrorener Rezeptbestand.

## Upgrade und Rollback

1. Schreibzugriffe stoppen und alte API-Prozesse beenden. Ein konsistentes vollständiges Backup von `recipes.db` und dem bestehenden Data-Protection-Key-Verzeichnis anlegen; bei WAL-Betrieb ein SQLite-Backupverfahren oder einen vollständig beendeten/checkpointed Datenbestand verwenden. Auch Deploymentkonfiguration sichern. Nicht nur einzelne Tabellen kopieren.
2. Zusammengehörige Backend-/Frontend-Versionen bauen und prüfen. Konfiguration und `DataDirectory` erhalten.
3. SQLite-Migration `20261018164322_OptimisticAggregateVersions` auf den gesicherten Bestand anwenden; SQLite migriert auch beim Start. PostgreSQL folgt ausschließlich der [Cloud-Anleitung](cloud-deployment.md). Für SQLite alternativ vor dem Start:

   ```sh
   dotnet ef database update --context RecipeDb --project backend/RecipeAtlas.Api --connection 'Data Source=/absolute/existing/data/recipes.db;Foreign Keys=True'
   ```

   Dieser Befehl ist ein bewusster Deployment-Schritt, **kein** Testbefehl für Benutzerdaten.
4. Passendes Frontend und Backend gemeinsam bereitstellen. Bereits angemeldete Sitzungen/Keyring bleiben verwendbar; alte Browser-Tabs müssen neu geladen werden. Alte Clients ohne Version erhalten 428 und dürfen nicht auf unbedingte Schreibzugriffe zurückfallen.
5. Smoke mit synthetischem Inhalt durchführen, danach Schreibzugriff freigeben. Nie die alte Backendversion neben der neuen ausführen: sie würde Versionen nicht beachten. `Down` verweigert einen Schemarollback. Rückkehr erfordert die zusammengehörigen alten Binaries/SPA **und** das vollständige Vor-Upgrade-Backup; nach dem Backup entstandene Daten würden dabei verloren gehen und müssen betrieblich behandelt werden.

## Automatisierte Verifikation

Grundprüfungen: [README](../README.md#prüfungen-und-vertragssynchronisation). `tests/test_sqlite_cleanup.py` führt Konten-, Profil- und Konkurrenz-HTTP-Prüfungen aus. Historisches Upgrade separat:

```sh
python3 scripts/publish_pre_concurrency.py /tmp/recipoke-before-concurrency
python3 tests/concurrency_upgrade.py /tmp/recipoke-before-concurrency/Recipoke.Api.dll
```

Der Publish benötigt ein leeres Ziel und den gepinnten Vorversionscommit in der Git-Historie. Geprüft werden alte Spalten/IDs, Mitgliedschaften, Mengen/Reihenfolge, Bilder, Schlüssel, verwendbare Cookies und die ergänzte Migration; keine Benutzerdatenbank. Frontend ergänzend: Vertragsprüfung, Tests, Build und optional `node tests/browser-accounts-smoke.mjs BACKEND CHROMIUM` mit beiden Checkouts und Chromium.

Datierte Ergebnisse: [18.10.2026](verification/architecture-history.md#tatsächlich-ausgeführte-nachweise-2026-10-18), [Audit](verification/shared-editing-audit.md), [Korrekturen](verification/shared-editing-fixes.md). Diese Dokumentationsbearbeitung wiederholt sie nicht.

## Zwei-Sitzungen-Demonstration

Zwei synthetische Konten mit angenommenem Owner-/Editor-Zugriff, getrennte Sitzungen und temporäre Daten verwenden. API und passendes Frontend nach der README starten.

| Ausgangslage / Aktion | Erwartetes Ergebnis |
|---|---|
| A/B lesen v1; A ändert Titel, Zutatenreihenfolge und Schritte; B schreibt v1 | Konflikt; A bleibt gespeichert, B behält Entwurf/Foto |
| B lädt aktuellen Stand und wählt lokale/Server-Abschnitte | Kein Schreibzugriff durch Auswahl; erst ausdrückliches Speichern verwendet geprüfte Version |
| A schreibt erneut vor Bs Speichern | Erneuter behandelbarer Konflikt, kein stiller Austausch |
| Textspeichern erfolgreich, Bildantwort unterbrochen oder inzwischen veraltet | Text bleibt gespeichert, Bild ausstehend; ohne neue Textänderung nur Bild erneut senden |
| Zwei Owner-Sitzungen: A ändert Mitgliedsrolle, B alte Metadaten oder Mitgliedschaft | Versionskonflikt; keine automatische Wiederholung. Ungesicherte Metadaten sperren Client-Mitgliederaktionen |
| Löschbestätigung v1, inzwischen v2 | 412, Bestand erhalten; neu lesen und neu bestätigen. Kochbuchlöschung prüft nicht jede enthaltene Rezeptversion |
| Herabstufung, Entzug oder Deaktivierung vor Speichern | 403/404/401 gemäß Rechten, keine privaten Konfliktdetails |

Ergänzende Clientprüfung: Serverfassung nur nach Verwerfbestätigung laden; Abbruch erhält Entwurf. Bei 320/390 px lange Zutaten/Schritte, scrollbarer Vergleich, Tab/Pfeile/Leertaste, beschriftete Quellwahl und Rückkehrfokus prüfen. Kontowechsel leert private Zustände. Diese Anleitung ist kein Ausführungsnachweis.

## Windows: SQLite-Verbindungen in Tests

`sqlite3.Connection.__exit__` beendet Transaktionen, schließt aber keine Verbindung. Die betroffenen HTTP-/Upgradetests nutzen deshalb `with closing(sqlite3.connect(...)) as db, db:`. Das erhält Commit/Rollback und verhindert Windows-Dateisperren beim Entfernen temporärer Daten. Fehler werden nicht unterdrückt.

`python tests/test_sqlite_cleanup.py` hält Verbindungen absichtlich referenziert und verlangt anschließend deren geschlossenen Zustand. Historischer Nachweis: drei erfolgreiche Ressourcenprüfungen mit 348 HTTP-Assertions (159/111/78) und zwei Binär-Upgrades; eine negative Probe mit unterlassener Schließung schlug erwartungsgemäß fehl. Linux-CI ruft die Suiten darüber einmalig auf, ein Windows-2025-Job mit Python 3.14 prüft native Sperren. Ein gehosteter Lauf ist nur durch dessen eigenes Ergebnis belegt.

<a id="tatsächlich-ausgeführte-nachweise-2026-10-18"></a>
Historische Ergebnisse vom 18.10.2026: [Prüfbericht](verification/architecture-history.md#tatsächlich-ausgeführte-nachweise-2026-10-18).
