# ADR 012: Geschlossenes Upgrade und Administrator-Bootstrap

Status: umgesetzt; ergänzt ADR 008 für notwendige Authentifizierungs-, API- und Schemaänderungen.

## Kontext

Bestehende IDs, Rezepte, Mengen und Bilder müssen erhalten bleiben. Alter Owner-Hash ist kein Identity-Hash. Zwischen Migration und Passwortwahl darf der Altbestand nicht öffentlich werden.

## Alternativen

Neue Datenbank, stille Hashübernahme, öffentliches Erst-Adminformular, zeitweise ungeschützte Altrezepte, Standardpasswort oder destruktiver Rückbau.

## Entscheidung und Begründung

`20261016082127_AccountsAndCookbooks` ergänzt unverändert auf historischen Migrationen: deaktivierte passwortlose Übergangsidentität, deren Kochbuch und Zuordnung aller alten Rezepte bei gleichen IDs. Rezept-Kochbuch-Fremdschlüssel ist NOT NULL/Restrict ohne künftigen Standardwert; Kind-/Bildkaskaden bleiben erhalten.

Ohne `AccountSetups`-Singleton antwortet `/api` mit 503; Prozessprüfung und Development-OpenAPI sind getrennt. `--bootstrap-admin` migriert SQLite und aktiviert/benennt Identität und Kochbuch samt Passwort/Setup-Marker atomar. Unterbrechung rollt zurück; Wiederholung nach Abschluss verändert nichts. Verdeckte Eingabe oder geschütztes stdin, keine Passwortargumente. `--recover-admin` gilt ausschließlich für bestehende Administratoren, nicht zur Beförderung normaler Konten.

## Konsequenzen

Wartungsfenster, vollständiges Backup von DB/Journals/WAL, Schlüsseln und Konfiguration sowie passende Backend-/Frontend-Versionen erforderlich. Alte Owner-Cookies und ungebundene Rezeptpfade entfallen bewusst. Rezept-/Import-/Mengenfelder, Content Root, `DataDirectory`, Dateinamen und Volumes bleiben erhalten.

SQLite migriert beim Start mit entsprechendem Verfügbarkeitsrisiko; PostgreSQL später ausdrücklich gemäß [ADR 017](017-cloud-deployment.md). `Down` verweigert Verlust von Konten-/Rechtebeziehungen. Wiederherstellung braucht vollständiges Vor-Upgrade-Backup und alte Binärversionen; spätere Daten fehlen darin. [Betriebsanleitung](../../accounts-and-cookbooks.md).

## Verifikation

Migration gefüllter Altbestände und injizierter Bootstrapfehler nach echtem Write belegen Erhalt/Rollback. Echter Vorversions-Publish vergleicht alte Spalten, Bilder, IDs, Mengen/Reihenfolge, Rollen, Schlüssel und Historie; prüft geschlossene Zwischenphase, abgewiesene alte Cookies, neue Anmeldung und Recovery. Modell-/Migrationserkennung separat; keine Benutzerdatenbank im Test.

## Erneut entscheiden, wenn

Mehrere Instanzen oder eine weitere inkompatible Identitätsumstellung benötigt werden. Bootstrap bleibt kein allgemeiner Mechanismus zur Kontobereitstellung.
