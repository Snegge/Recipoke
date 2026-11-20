# ADR 010: Einmalige Kontoeinladungen

Status: umgesetzt. ADR 013 ergänzt später Kontakt-E-Mail, weiterhin ohne Versanddienst.

## Kontext

Nur Administratoren sollen gewöhnliche Konten anlegen lassen. Gleichzeitige Einlösung oder Widerruf darf keine doppelten oder unvollständigen Konten erzeugen.

## Alternativen

Öffentliche Registrierung, gemeinsame Passwörter, E-Mail-Provider, Klartexttokens in der Datenbank oder getrennte Commits für Konto und Kochbuch.

## Entscheidung und Begründung

`Invitations` erzeugt 32 kryptographisch zufällige Bytes als Base64url-Token; gespeichert wird nur SHA-256 mit eindeutigem Index. Der Link wird einmal bei Erstellung ausgegeben. `Accounts:PublicAppUrl` ist die Vertrauensquelle, kein Host-Header. Gültigkeit standardmäßig 72 Stunden, konfigurierbar 1–720. `TimeProvider` und `InvitationRules` bestimmen offen, abgelaufen, widerrufen oder verbraucht.

`/invite#token=...` hält den Token aus Webserver-/Referrerübertragung fern. Der Client entfernt das Fragment und prüft per POST, ohne Verbrauch. Keine Drittinhalte/Analysewerkzeuge, `no-referrer` und API-`no-store`; Links privat teilen, nicht wieder abrufen.

SQLite-Schreibtransaktion beginnt vor Prüfung und Kontoanlage. `UserManager.CreateAsync`, persönliches Kochbuch und Verbrauch werden gemeinsam committed; interne Identity-Speicherungen bleiben in dieser äußeren Transaktion. Fehler, auch doppelte normalisierte Namen, rollen alles zurück. Datenbankeindeutigkeit bleibt letzte Grenze. Gewinnt Widerruf zuerst, scheitert Einlösung mit 400; gewinnt Einlösung, scheitert Widerruf mit 409. Endzustände werden nicht umgedeutet.

## Konsequenzen

Linkbesitz berechtigt zu genau einem gewöhnlichen Konto, nicht zu fremden Kochbüchern. Verlorene Links widerrufen und neu erstellen; kein öffentliches Kontoverzeichnis. Validierung/Einlösung teilen 30 Anfragen pro Minute, ohne dauerhafte Warteschlange. Anfrage-/Antwortinhalte dürfen nicht protokolliert werden. Passwort-Hashing innerhalb der SQLite-Transaktion begrenzt Schreibparallelität zugunsten atomarer Anlage. PostgreSQL-Reihenfolge: [ADR 017](017-cloud-deployment.md).

## Verifikation

HTTP prüft Vorschau ohne Verbrauch, alle Endzustände, Administratorgrenze, Namenskonflikte/Rollback, parallele Einlösung, Widerrufskonflikt, Hashspeicherung, konfigurierte URL trotz fremdem Host, Limits und geheimnisfreie Standardlogs. Clienttests ergänzen Tokenbereinigung und verspätete Antworten nach Abmeldung.

## Erneut entscheiden, wenn

E-Mail-Zustellung, Kontoverifikation, Einladungsaufbewahrung oder höhere Last konkrete Anforderungen werden.
