# ADR 013: Kochbucheinladungen, Profile und geschützte Bilder

Status: umgesetzt; ergänzt ADR 009–012. Neue Mitgliedschaft verlangt Zustimmung; Kochbuchlöschung ist erlaubt. Bestehende Sitzungen, Mitgliedschaften und Daten bleiben erhalten.

## Kontext

Konten benötigen Anzeigename, Kontakt-E-Mail und Avatar; Kochbücher Beschreibung und Cover. Empfänger sollen Freigaben selbst annehmen. Owner sollen Kochbücher samt Inhalt ausdrücklich löschen können.

## Alternativen

Sofortige Mitgliedschaft, gemeinsames Tokenmodell für Kontoanlage/Freigabe, öffentliche Bilder, externe Speicher-/E-Mail-Dienste, Neuanlage aller Konten oder ausschließlich leere Kochbücher löschen.

## Entscheidung und Begründung

- **Einladung:** `CookbookInvitation` enthält offene Einladungen an aktive Konten; eindeutiger Kochbuch-/Nutzerschlüssel verhindert Duplikate. Annahme erzeugt Mitgliedschaft und entfernt Einladung atomar, Ablehnung entfernt nur Einladung. Widerruf/Annahme folgen derselben Schreibreihenfolge, erledigte ID liefert 404. Offene Einladung gewährt keinen Rezeptzugriff. Eingangsabfrage liefert deterministisch höchstens fünf Einträge; nach Entscheidung neu lesen.
- **Anlage:** Metadaten und initiale Einladungen sind eine Transaktion. `StageAsync` verlangt deren Kontext und speichert nicht unabhängig. Cover ist ein nachfolgender Upload; eine Wiederholung verwendet die erzeugte ID, keine zweite Kochbuchanlage.
- **Bilder:** Begrenzte JPEG/PNG/WebP-Blobs, gemeinsame Signaturprüfung mit Rezeptbildern; keine vollständige Dekodierung. Private versionierte URLs und `no-store`. Covervorschau nur für Mitglieder und konkreten Einladungsempfänger. Avatarzugriff für sich selbst, Kontoadministration, gemeinsame Mitglieder oder konkrete Owner-/Einladungsbeziehung.
- **Profil:** Anzeigename und syntaktisch gültige, normalisierte, eindeutige E-Mail serverseitig validieren. Neue Kontoeinlösung verlangt E-Mail; Altbestand/Bootstrap darf zunächst null behalten. Kontakt-E-Mail ist nur selbst/admin sichtbar, kein Loginmerkmal; kein Versand oder Verifikationsversprechen. Profiländerung beendet nicht unnötig die Sitzung.
- **Löschung:** Owner-Prüfung und gesamte Kaskade in einer Transaktion: Rezepte samt Kindern/Bildern, Mitgliedschaften, Kochbuch samt Cover/Einladungen. Fehler rollt alles zurück. Globale Administration erhält keine Eigentumsrechte. Clientbestätigung benennt Name, Rezeptanzahl und Verlustumfang.
- **Client:** Vorhandene Navigation und Schutz ungesicherter Eingaben verwenden. Bildauswahl ist lokal, ohne eigene HTTP-/Persistenzverantwortung. Gestaltung und Komponentenaufteilung liegen im Frontend-Repository.

## Konsequenzen

Additive Migration erzeugt drei Tabellen, Beschreibung und eindeutigen E-Mail-Index. Akzeptierte Mitgliedschaften bleiben akzeptiert; keine rückwirkende Zustimmung. Neue Mitglieder-POSTs erzeugen nun Einladungen, weshalb beide Anwendungen gemeinsam ausgerollt werden müssen. Cookie, Schlüssel und vorhandene Rezept-/Mengenverträge bleiben erhalten. Andere Fenster aktualisieren Mitgliedschaften beim erneuten Lesen; keine neue Echtzeit-Mitgliedschaftssynchronisation.

Rückkehr nur über vollständiges Backup und passende alte Binärversionen; `Down` verweigert Datenverlust. Ursprüngliche SQLite-Reihenfolge gilt mit PostgreSQL-Anpassung aus [ADR 017](017-cloud-deployment.md).

## Verifikation

`ui_support_integration.py`: Zustimmung, Fünferliste, Duplikate, erneute Einladung/Widerruf, atomare Anlage, private Bilder, E-Mail-Eindeutigkeit und Löschrollback durch echten SQLite-Triggerfehler. `ui_upgrade.py`: alle alten Spalten, Cookies, akzeptierte Mitgliedschaften und Schlüssel. Clienttests ergänzen Rollen, Bestätigung, Bildwiederholung und Antwortalter; Chromium prüft Abläufe bei 320/390/1280 px. Ergebnisse stehen getrennt in [Verification](../../verification/README.md).

## Erneut entscheiden, wenn

E-Mail-Zustellung/-Verifikation, Echtzeit-Mitgliedschaften, Einladungsaufbewahrung/-ablauf, größere Bilder, Kochbuchübertragung oder Papierkorb verlangt werden.
