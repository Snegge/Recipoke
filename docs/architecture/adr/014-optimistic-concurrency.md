# ADR 014: Explizite optimistische Konkurrenzkontrolle

## Status und Kontext

Angenommen; ersetzt das unbedingte Überschreiben durch den letzten Schreibzugriff. ADR 003/005/009/011/013 gelten weiter. Zwei berechtigte Personen können dasselbe Rezept oder dieselben Kochbuchdaten laden und anschließend widersprüchliche Änderungen senden.

## Alternativen

Zeitstempel sind auflösungs-/uhrabhängig, SQL-Server-`rowversion` ist in SQLite nicht verfügbar. Ein Vergleich im Speicher vor unbedingtem UPDATE ist nicht atomar. Reservierungen, SignalR, CRDTs, automatische Feldzusammenführung oder allgemeine Konfliktplattform wären zusätzliche Produktentscheidungen. Neue Repositories/Mediatoren lösen den Versionsvergleich nicht.

## Entscheidung

`Recipe.Version` und `Cookbook.Version` sind unabhängige, nichtleere GUIDs, als opake Strings übertragen. EF nutzt sie als Concurrency-Token; `ConcurrencyWrites.Advance` setzt erwarteten Originalwert und neuen Wert. UPDATE/DELETE vergleicht den Originalwert atomar. Domain enthält nur die Eigenschaft, keine EF-/HTTP-Abhängigkeit oder zusätzliche Aggregatbasisklasse.

Rezeptversion umfasst Metadaten, geordnete Zutaten/Schritte und Foto; Kochbuchversion umfasst Metadaten, Cover, Mitglieder und offene Einladungen samt Antworten. Rezeptanlage/-änderung/-löschung erhöht die Kochbuchversion nicht. Unterschiedliche Rezepte bleiben unabhängig, Mitgliedsänderung und Umbenennung können dagegen konkurrieren.

SQLite-Schreibtransaktion beginnt vor aktueller Rechteprüfung. Der zuerst autorisierte Schreibzugriff darf vor wartendem Widerruf abschließen, spätere Zugriffe prüfen neue Rechte. Kochbuchlöschung umfasst Kindlöschungen und abschließenden versionierten DELETE. Scheitert der Vergleich, folgen vollständiger Rollback, Tracking-Reset und frische Aktivitäts-/Rechte-/Existenzprüfung. Nur `DbUpdateConcurrencyException` wird übersetzt; andere Provider-/Integritätsfehler bleiben eigene Fehler. Keine automatische inhaltliche Wiederholung. PostgreSQL übernimmt diese Reihenfolge gemäß [ADR 017](017-cloud-deployment.md).

`ReadSnapshot` hält mehrteilige GET-Repräsentationen in einem Lesesnapshot, damit Inhalt und Version zusammenpassen. Die Hilfe besitzt technische Ressourcen, keine fachlichen Commits.

## Vertrag und Begründung

JSON-Änderungen vorhandener Aggregate verlangen `expectedVersion`; DELETE und rohe Bild-PUTs genau ein starkes `If-Match: "<version>"`. Anlage benötigt keine Vorversion. Rohbilder behalten ihren Binärbody statt eines neuen Uploadprotokolls.

| Fall | Antwort |
|---|---|
| Vorbedingung fehlt | 428, `concurrency_precondition_required` |
| Ungültig, Wildcard, schwaches oder mehrere Tags | 400, `invalid_concurrency_precondition` |
| JSON-Version veraltet | 409, `concurrency_conflict` |
| Header-Version veraltet | 412, `concurrency_conflict` |

Kein allgemeines Cacheprotokoll. Fehler enthalten keine aktuelle Ressource/Version; Sitzung, zugänglicher Bereich und Rolle haben Vorrang. Version ist keine Zugriffsberechtigung.

Mitglieder-GET liefert `{ cookbook, members }` kohärent. Kochbuch-/Coveränderung liefert aktuelle Repräsentation, Mitgliederänderung `{ version }`, Austritt/Selbstentfernung 204 ohne geschützte Inhalte. Bildänderung/-entfernung liefert 200 mit `{ imageUrl, version, updatedAtUtc }`. Vollständige Zuordnung: [Mutationstabelle](../../shared-editing.md#mutationstabelle).

Client hält Ausgangsstand, neue Serverfassung und lokale Werte getrennt. Vergleich wählt Felder bzw. ganze geordnete Zutaten-/Schrittabschnitte, übernimmt die geprüfte Version, speichert aber nicht. Serverfassung laden verlangt Verwerfbestätigung; erneute Fremdänderung führt erneut zu Konflikt. Text und Foto bleiben getrennte Requests; Bild nutzt die Version des erfolgreichen Texts. Bei Bildfehler bleibt Text gespeichert, Bild ausstehend; ohne neue Textänderung nur Bild wiederholen. Ungesicherte Kochbuchmetadaten/Cover sperren Mitgliederaktionen; deren Konflikt erneuert nur Anzeige, nicht den Auftrag.

## Konsequenzen

Zusammengehörige Releases und Neuladen alter Tabs erforderlich; alte Clients erhalten keinen unbedingten Schreibpfad. Konservativer Vergleich kann auch unterschiedliche Felder oder semantisch gleiche PUTs ablehnen. Kochbuchlöschung prüft keine Einzelrezeptversionen und entfernt alle dann enthaltenen Rezepte; deren angezeigte Anzahl ist informativ.

Migration gibt jeder Altzeile eine eigene zufällige Version, ohne alte Spalten/IDs/Bilder zu ändern. `Down` verweigert den Rückfall auf unbedingtes Schreiben. Vollständiges Backup und passende alte Anwendungsversionen sind für Wiederherstellung nötig. Tokens lösen keine Last-/Offline-Anforderung.

## Verifikation

`ConcurrencyTests`: unabhängige SQLite-Verbindungen, echter Versionsfehler, Kindrollback und Rechtewechsel nach Rollback. Transaktionsinterceptor statt zeitabhängigem Warten. `concurrency_integration.py`: Status/Codes, Bild-/Kindatomarität, getrennte Aggregate, Mitgliedskonflikte und Widerruf. `concurrency_upgrade.py`: echter gepinnter Vorversions-Publish, alte Spalten/Bilder/Schlüssel/Cookies/Historie. Clienttests prüfen Vergleich, Teilerfolge und Antwortalter; Browserprüfung verwendet zwei Sitzungen. Datierte Ergebnisse: [Verification](../../verification/README.md).

## Erneut entscheiden, wenn

Schreiblast, mehrere Instanzen, externe Clients mit vollständiger ETag-Semantik oder Offline-Zusammenarbeit konkrete Anforderungen werden. Feinere Mitgliedschaftstokens erst bei belegten unnötigen Konflikten.
