# ADR 011: Eindeutiges Eigentum und zentrale Kochbuchrechte

Status: umgesetzt; [ADR 013](013-cookbook-consent-and-profiles.md) ergänzt Zustimmung und Kochbuchlöschung.

## Kontext

Ein Rezept gehört genau einem Kochbuch. Globale Kontoadministration gewährt keinen Inhaltszugriff; Rechte können sich während einer Bearbeitung ändern.

## Alternativen

Doppelte Owner-Mitgliedschaft, Administratorvollmacht, Rollen im Cookie, allgemeine Rechteplattform, getrennte Mandantendatenbanken oder Rechteprüfung außerhalb der Schreibtransaktion.

## Entscheidung und Begründung

`Cookbook.OwnerUserId` ist die einzige Eigentumsquelle. `CookbookMembership` speichert nur Editor/Viewer mit zusammengesetztem Schlüssel und Rollen-Constraint. `CookbookPermissions` definiert Lesen/Schreiben/Verwalten; unbekannte Werte gewähren nichts. Owner ist unveränderlich und kann nicht austreten. Jedes aktive Konto darf eigene Kochbücher erstellen.

`CookbookAccess` liest aktuelle Identität/Mitgliedschaft. Rezept-/Bildabfragen filtern zusätzlich nach Kochbuch-ID; Routen verwenden `/api/cookbooks/{cookbookId}/recipes/{id}`. Body-IDs erlauben keinen Umzug. Kein Identity-/EF-Modell wird serialisiert. Ohne Sitzung 401, außerhalb zugänglicher Ressourcen 404, bei unzureichender Rolle innerhalb des Kochbuchs 403.

SQLite-`BEGIN IMMEDIATE` beginnt vor Rechteprüfung; Änderung und Prüfung stehen dadurch in derselben Reihenfolge wie Rechteänderungen. Ein bereits autorisierter Schreibzugriff darf vor wartendem Entzug abschließen; der nächste sieht neue Rechte. Versionskonflikte sind eine separate Entscheidung ([ADR 014](014-optimistic-concurrency.md)); PostgreSQL erhält diese Reihenfolge über [ADR 017](017-cloud-deployment.md).

## Konsequenzen

Deaktivierung des Owners löscht keine Inhalte; aktive Mitglieder behalten ihre Rechte. Reaktivierung verlangt neue Anmeldung. Bilder sind private DB-Blobs; API-`no-store` und autorisierte bedingte Bildabfragen verhindern Umgehung. Import erzeugt nur einen Entwurf; Speichern prüft Rechte am Zielkochbuch erneut.

Clientkontext ist keine Autorität. Sitzungswechsel beendet Requests; Epoch-Prüfungen verhindern spätes Wiederbefüllen privater Zustände. Rechteverlust erhält lokale Eingaben/Fotos kopierbar, ausdrücklicher Kontowechsel leert sie. Sitzungsablauf allein verwirft keine ungesicherten Texte.

Einkaufslisten haben eigene Rechte und Eigentumsübertragung ([ADR 015](015-shared-shopping-lists.md)); Kochbuchübertragung, Organisationen und konfigurierbare Rollen bleiben außerhalb des Umfangs.

## Verifikation

HTTP mit Owner, Editor, Viewer, Außenstehendem und fremdem Administrator prüft Daten/Bilder, Suche, falsche verschachtelte IDs, alte Routen, Rollenänderungen, Austritt und Deaktivierung. SQLite-Interceptor pausiert nach Rechteprüfung: parallele Herabstufung überholt den autorisierten Schreibzugriff nicht, nächster Zugriff erhält 403. Clienttests prüfen Rollenanzeige, Navigation und Sitzungslebenszyklus.

## Erneut entscheiden, wenn

Kochbuchübertragung, mehrere Kochbücher pro Rezept, konfigurierbare Rechte oder größere Schreiblast benötigt werden.
