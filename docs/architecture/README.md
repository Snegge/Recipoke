# Architektur

Recipoke ist ein featureorientierter Monolith mit einer unabhängigen `Recipoke.Domain`-Assembly. Endpunkte übernehmen HTTP-Bindung und Antwortabbildung; konkrete Anwendungsoperationen verwenden EF Core direkt und besitzen ihre Transaktionen. Diese bewusste Kopplung vermeidet zusätzliche Repository- und Unit-of-Work-Schichten. Die [ADRs](adr/) begründen Alternativen und Grenzen.

## Komponenten und Abhängigkeiten

```mermaid
flowchart TD
  Client[Client] -->|Cookie, /api, X-RecipeAtlas| HTTP[Feature-Endpunkte]
  HTTP --> Ops[Anwendungsoperationen]
  Ops --> Access[Aktuelle Konto- und Zugriffsprüfung]
  Ops --> Domain[Recipoke.Domain]
  Ops --> EF[RecipeDb / EF Core]
  Access --> EF
  EF --> DB[(SQLite oder PostgreSQL)]
  Ops --> Ports[Importverträge]
  Adapter[Website / yt-dlp / Gemini] -. implementieren .-> Ports
  Ops --> Events[SignalR-Invalidierungen nach Commit]
  Events --> Client
```

| Bereich | Verantwortung |
|---|---|
| `backend/Recipoke.Domain` | Rezept-, Kochbuch- und Einkaufslistenentitäten, Mengen-/Einheitenregeln, reine Berechtigungs- und Einladungsregeln; keine EF-/ASP.NET-Abhängigkeit |
| `backend/RecipeAtlas.Api/Program.cs` | Registrierung, Konfiguration und providerspezifischer Start |
| `Features/Authentication`, `Accounts` | Identity-Sitzungen, Konten, Einladungen und Administratorbefehle |
| `Features/Cookbooks`, `Recipes` | Zugriffsprüfung, Daten-/Bildoperationen und explizite Antwortabbildung |
| `Features/Shopping` | Listen, Einträge, Reservierungen, Operationsbelege und Benachrichtigungen |
| `Features/RecipeImports` | Auswahl, Ausführungsrichtlinie, Entwurfsinterpretation und externe Adapter |
| `Infrastructure/Persistence` | DbContexts, Identity-Speichertypen, EF-Konfiguration, getrennte Migrationen und Transaktionshilfen |
| `Common/Application`, `Common/Http` | Gemeinsame Fehler-/Versionsregeln, HTTP-Abbildung und Schreibschutz |
| `contracts`, `scripts`, `tests` | OpenAPI-Datenstand, explizite Synchronisation und reproduzierbare Prüfungen |

`RecipeAtlas.Api` bleibt als Verzeichnisname erhalten, weil sein Content Root relative Datenpfade bestimmt. Entitäten sind für EF veränderbar; DTOs, Importentwürfe und EF-Mappings liegen außerhalb der Domain. Die eingebettete Einheitenquelle wird aus der Domain-Assembly gelesen. Eingabelängen und Ressourcenexistenz prüft die Anwendungsgrenze.

## Zugriff und Sitzungen

Identity prüft Aktivität und Security Stamp bei jeder geschützten Anfrage. `ICurrentUser` liefert eine ID, `ISessionCookies` kapselt Sitzungsoperationen; Anwendungsoperationen benötigen keinen `HttpContext`. Globale Administration und Inhaltsrechte sind unabhängig.

`Cookbook.OwnerUserId` bestimmt das Eigentum; Mitgliedschaften speichern `Editor` oder `Viewer`. `CookbookAccess` gilt für Rezept-, Bild- und Mitgliederpfade; verschachtelte Abfragen filtern zusätzlich nach Kochbuch-ID. Einkaufslisten haben eine eigene `ShoppingAccess`-Grenze mit `Owner` und `Member`. Offene Einladungen allein erlauben keinen Inhaltszugriff. Rollen, Widerruf, Bildsichtbarkeit und Einladungslebenszyklen: [Kontenanleitung](../accounts-and-cookbooks.md), ADR [009](adr/009-identity-sessions.md) bis [013](adr/013-cookbook-consent-and-profiles.md).

## Persistenz und Transaktionen

Schreibtransaktionen beginnen **vor** der aktuellen Rechteprüfung. `WriteTransaction` verwendet SQLite-Serializable bzw. PostgreSQL-ReadCommitted mit transaktionsgebundener Advisory Lock. So können bereits autorisierte Änderungen vor einem wartenden Widerruf abschließen; spätere Änderungen prüfen die neuen Rechte. PostgreSQL wartet höchstens 15 Sekunden auf die Schreibsperre. Die Anwendung serialisiert fachliche Schreibzugriffe auch dort.

Rezeptänderungen speichern Metadaten, geordnete Zutaten/Schritte und Version atomar. Bilder gehören zum Rezeptlebenszyklus, werden aber über einen eigenen HTTP-Aufruf geändert. Ein erfolgreicher Textaufruf wird durch einen späteren Bildfehler nicht zurückgerollt. Löschungen nutzen Fremdschlüsselkaskaden innerhalb der Rechte-/Schreibtransaktion. Listenabfragen projizieren Kartenfelder, ohne vollständige Zutaten oder Bildbytes zu laden.

SQLite migriert beim Start; PostgreSQL verwendet einen eigenen Context, Migrationsverlauf und ausdrückliche Migrationsbefehle. Bilder liegen bei beiden Providern in der Datenbank. Lokal liegen Data-Protection-Schlüssel im Datenverzeichnis, im Cloud-Pfad verschlüsselt in PostgreSQL. [ADR 005](adr/005-sqlite-images.md), [ADR 017](adr/017-cloud-deployment.md) und [Cloud-Anleitung](../cloud-deployment.md) beschreiben Betrieb, Sicherung und Rotation.

## Versionen und gemeinsame Bearbeitung

`Recipe.Version` umfasst Rezept, Zutaten, Schritte und Foto; `Cookbook.Version` umfasst Metadaten, Cover, Mitgliedschaften und offene Einladungen. Rezeptänderungen erhöhen keine Kochbuchversion. `ConcurrencyWrites` setzt EF-Originalwert und neue Version, behandelt fehlgeschlagenen Vergleich durch Rollback, Tracking-Reset und erneute Rechteprüfung. Nur `DbUpdateConcurrencyException` wird als Versionskonflikt übersetzt. `ReadSnapshot` hält Inhalte und Version zusammengehöriger Leseantworten konsistent.

Einkaufslisten trennen administrative Listenversion und Eintragsversion. Reservierungen schützen einen Eintrag 15 Sekunden ohne Verlängerung. Operationsbeleg und Wirkung werden gemeinsam gespeichert; identische Wiederholung bestätigt die frühere Wirkung nach erneuter Autorisierung. SignalR-LongPolling meldet Änderungen, autorisierte HTTP-Abfragen liefern den Stand. Es gibt keine Zustellgarantie oder dauerhafte Client-Warteschlange. Details: [ADR 014](adr/014-optimistic-concurrency.md), [ADR 015](adr/015-shared-shopping-lists.md), [Schreibvertrag](../shared-editing.md) und [Einkaufslisten](../shared-shopping-lists.md).

## Importgrenze

`IRecipeImporter.CanHandle` wählt ohne externe Seiteneffekte; höhere Priorität gewinnt. `RecipeImporterRegistration` verbindet Anbieter und `ImportExecutionPolicy`. Die Ports `ISocialDescriptionRetriever`, `IMetadataProcessRunner` und `IRecipeTextModel` trennen Abruf, Prozess und Modell. Importe erzeugen ausschließlich prüfbare Entwürfe, ohne Rezeptpersistenz aufzurufen.

Zeitgrenzen: Website 20 s, Social 80 s, Text 50 s, Modell 45 s, Metadatenprozess 30 s. Abbruch und Fehler werden weitergegeben; fehlende Fakten bleiben offen. HTTP-Ziel-/Redirect-Prüfungen schützen nicht die späteren Netzwerkzugriffe von yt-dlp oder Node. Dafür ist eine ausgehende Netzwerksperre im Deployment erforderlich. [Importanleitung](../social-description-import.md) und [ADR 004](adr/004-import-policy.md) enthalten Limits und Fehlersemantik.

## Verträge über Repository-Grenzen

Das Backend verantwortet Routen, JSON, Mengenregeln und `tests/fixtures`; das Frontend Darstellung, Formularzustand und Transporttypen. Ein Compiler-Check prüft den generierten OpenAPI-Datenstand gegen diese Typen, ohne zusätzliche Typgenerierung. Befehlsmodelle dürfen strenger sein als nullable Transportparameter, die serverseitig validiert werden. Numerische Eingaben können wegen `AllowReadingFromString` zusätzlich als Strings beschrieben sein; Antwortfelder bleiben numerisch.

Der Export startet eine temporäre, nicht eingerichtete SQLite-Instanz und prüft Development sowie die fehlende Dokumentroute in Production. Frontend-CI prüft ihre mitgelieferte Vertragskopie; nur der ausdrückliche Vergleich beider Checkouts erkennt einen noch nicht synchronisierten Backend-Stand. Befehle: [README](../../README.md#prüfungen-und-vertragssynchronisation), Entscheidung: [ADR 007](adr/007-contracts.md).

Clientseitige Konfliktentwürfe bleiben komponentenlokal. Ein Vergleich speichert nicht; Text-/Bildteilerfolge und verspätete Antworten müssen getrennt behandelt werden. Die interne Angular-Komponentenaufteilung gehört in die Architektur des Frontend-Repositories. Die öffentliche PWA-Hülle darf zwischengespeichert werden, private APIs bleiben onlinepflichtig ([ADR 016](adr/016-installable-webapp.md)).

## Anwendungsfälle ergänzen

1. HTTP-Vertrag und Rechte festlegen; Domain-Entitäten nicht direkt serialisieren.
2. Konkrete Operation im vorhandenen Feature ergänzen; Mengen-/Zugriffsregeln wiederverwenden.
3. Bei Änderungen Transaktion vor Rechteprüfung starten, erwartete Version atomar durchsetzen und neue Version zurückgeben. Benutzer-ID aus `ICurrentUser`, nicht aus dem Befehl lesen.
4. Endpunkt auf Bindung und Ergebnisabbildung begrenzen.
5. Erfolg, Ablehnung und Rollback mit echter Datenbank prüfen; OpenAPI und Client-Vertrag gemeinsam aktualisieren.

Neue Importe implementieren `IRecipeImporter` mit expliziter Richtlinie. Auswahl, Abbruch, unsichere Ziele, Größenlimits und ungültige Ausgaben mit kontrollierten Testadaptern prüfen; Live-Anbieter separat testen.

## Absicherung und Grenzen

Architekturtests untersuchen CLR-Signaturen und IL-Verweise einschließlich asynchroner Zustandsautomaten. Sie verbieten Frameworkzugriffe in der Domain, Persistenz in Endpunkten, HTTP in Anwendungsoperationen und Rezeptpersistenz in Importen. Eine negative Probe prüft den Scanner. Dynamische Reflection-/String-Zugriffe bleiben eine Prüfgrenze.

Reale SQLite-Tests belegen Fehler-Rollback, Migrationen und Rechte-/Schreibreihenfolge. PostgreSQL-Containerprüfungen ergänzen den zweiten Provider. Ergebnisse mit Revision und Grenzen stehen in [Verification](../verification/README.md); frühere Ausbauzahlen in der [Historie](../verification/architecture-history.md).

Eine API-Instanz, gemeinsame Anmeldelimits, wachsende Bild-/Belegtabellen und koordinierte Releases bleiben Betriebsgrenzen. Zusätzliche Dienste, generische Repositories oder eine Synchronisationsplattform sind erst bei nachgewiesenem Bedarf sinnvoll. Offline-Synchronisation, E-Mail-Reset, Kontolöschung und Kochbuch-Eigentumsübertragung sind nicht implementiert; Einkaufslisten-Eigentumsübertragung ist vorhanden.
