# ADR 009: Identity und unmittelbar widerrufbare Cookie-Sitzungen

Status: umgesetzt; ersetzt ADR 006 für Passwort, Cookie und Identitätsmodell. Same-Origin, Schreibheader und Data-Protection-Identität bleiben erhalten.

## Kontext

Individuelle Konten benötigen zuordenbare Sitzungen. Deaktivierung muss weitere Requests sperren, Reaktivierung darf alte Cookies nicht reaktivieren; Passwortwechsel muss andere Sitzungen widerrufen.

## Alternativen

Eigene Passwort-/Kontoverwaltung auf dem alten Owner-Hash, Browser-JWTs, vollständige Identity-UI mit öffentlicher Registrierung oder nur periodische Security-Stamp-Prüfung.

## Entscheidung und Begründung

`AppUser : IdentityUser<Guid>` und `IdentityUserContext` liegen außerhalb der Domain. `UserManager`/`SignInManager` übernehmen Hashing, Validierung und Sperren. `AccountAuthentication` koordiniert, `ISessionCookies` kapselt Anmeldung/Abmeldung, `ICurrentUser` liefert nur eine ID.

`Recipoke.Session` verwendet Identity: HttpOnly, SameSite Strict, Secure in Production, 14 Tage ohne gleitende Verlängerung. Neuer Name und neues Schema machen alte Owner-Cookies absichtlich ungültig. `ActiveSessionValidation` prüft Stamp/Aktivität bei jeder Anfrage; `AccountAccess` prüft Aktivität zusätzlich in der Operation, bei Änderungen innerhalb der Transaktion.

Deaktivierung und Reaktivierung ändern jeweils den Stamp. Passwortwechsel prüft das bisherige Passwort und erneuert nur die aufrufende Sitzung. Recovery nutzt Identity-Reset-Tokens ausschließlich serverintern und setzt Sperren zurück. Neue Passwörter: 12–256 Zeichen ohne zusätzliche Zusammensetzungsregel. Loginfehler bleiben generisch; fünf Fehlversuche sperren 15 Minuten, das gemeinsame Anmeldelimit bleibt bestehen.

## Konsequenzen

Zusätzliche Datenbankabfragen ermöglichen unmittelbaren Widerruf; bereits laufende Requests werden nicht rückwirkend abgebrochen. Keine Rollenlisten im Cookie, kein Browser-Tokenspeicher und keine öffentliche Registrierung. Administration ist ein separat geschütztes Kontoattribut. Gemeinsame Anmeldelimits können andere Nutzer blockieren; ohne verlässliche Proxyidentität wird kein IP-basiertes Ersatzmodell behauptet.

Data-Protection-Name `RecipeAtlas` und vorhandene Schlüssel bleiben erhalten. PostgreSQL ergänzt die Persistenz-/Transaktionsimplementierung in [ADR 017](017-cloud-deployment.md).

## Verifikation

`accounts_integration.py`: Sitzung, generische Fehler, Sperren, Schreibschutz, 401 statt Redirect, Passwortwechsel mit zwei Cookies und Deaktivierung/Reaktivierung. `upgrade_compatibility.py`: alte Cookies abgewiesen, Recovery widerruft Sitzungen, Production-Cookieattribute. Architekturtests sichern Frameworkfreiheit der Domain und HTTP-Freiheit der Anwendungsoperationen.

## Erneut entscheiden, wenn

SSO, externe Clients, mehrere Instanzen oder Last andere Sitzungs-/Limitregeln benötigen. E-Mail-Reset und öffentliche Registrierung sind nicht enthalten.
