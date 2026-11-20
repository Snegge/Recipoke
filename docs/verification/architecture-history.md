# Historische Architektur- und Ausbauprüfungen

Die folgenden Zahlen gelten für die damaligen Arbeitsstände, nicht als erneute Abnahme des aktuellen Branches. Sie wurden aus der Architekturübersicht und der Anleitung zur gemeinsamen Bearbeitung zusammengeführt.

## Refactoring

Ausgangscommits: Backend `580fce9b8fb8c272b1acc70e6d698f4b94a61f3b`, Frontend `9cdc6e03accd8765cfd49394f152ebf26bf71d14`, jeweils sauberes Main mit Umbenennung und Importen.

| Prüfung | Vorher | Danach |
|---|---|---|
| Backend-Konsolenprüfungen | 567 | 595 |
| HTTP-Prüfungen | 62 | 63 |
| Frontend-Tests | 134 | 137 |
| Builds, gemeinsame Testdaten, EF-Modell | Erfolgreich / konsistent | Erfolgreich / konsistent |

Zusätzlich: echter archivierter Vorversions-Publish bewahrte Cookies, Schlüssel, Rezept-/Bilddaten und Migrationshistorie. OpenAPI-/Vertragsvergleich erfolgreich; HTTP-Test prüfte Bildsignatur statt behauptetem MIME-Typ. Keine neue visuelle Vermessung, Live-Anbieter-, bezahlte Modell- oder öffentliche TLS-Prüfung.

## Konten und Kochbücher

Ausgangscommits auf `feature/accounts-and-cookbooks`: Backend `3dfedcf7ce87cffdbae127346be91ce429496f85`, Frontend `add4bc4a3ff57cf34d95b42b8e0298670e576119`. Ausgangsprüfungen: 595 Backend-, 63 HTTP-, 137 Frontendprüfungen und beide Builds erfolgreich.

Abschluss: 621 Konsolen-, 63 bestehende und 153 Konten-/Kochbuch-HTTP-Prüfungen plus Nebenläufigkeits-/Hashassertions; 166 Frontendtests, 146 Transportprüfungen. Echtes Alt-Binär-Upgrade prüfte Daten/Schlüssel, gesperrte Setup-Phase, abgewiesene Owner-Cookies, Recovery und Production-Cookieattribute.

Chromium 154: 21 Prüfungen bei 320/1280 px für Einladungen, Profile, Freigaben, Rollen, Umbenennung, verweigertes Speichern mit Entwurfserhalt, Verwerfen, Logout, Deaktivierung/Reaktivierung, Passwortwechsel, Widerruf und Kochbuchanlage. Horizontaler Überlauf gemessen, keine vollständige visuelle Abnahme. Gehostete CI, Container/TLS und Live-Anbieter nicht daraus ableitbar.

## Profile und Einladungszustimmung

Ausgangscommits: Backend `31ffa9c7d5b43ac4aa4fe83af506033379adde9b`, Frontend `a1fe16e4c2035b55de78d070ad58fc5115d4c2b8`. Neue Verantwortlichkeiten: `CookbookInvitations`, `CookbookMedia`, `AccountProfiles`, gemeinsame `ImageTypes`-Prüfung; Entscheidung [ADR 013](../architecture/adr/013-cookbook-consent-and-profiles.md).

Abschluss: 621 Konsolen-/Architekturprüfungen, 63 + 159 + 78 = 300 HTTP-Prüfungen, 175 Frontendtests, 163 Transportprüfungen. Migrationserkennung/Modell konsistent. Beide Alt-Binär-Upgrades erfolgreich: Einzelbenutzerstand und Kontenstand vor Profilerweiterung, einschließlich Cookies und akzeptierter Mitgliedschaften.

Chromium: 35 Prüfungen bei 320/390/1280 px; ausgewählte synthetische Screenshots angesehen. Keine gehostete CI, physischen Geräte, TLS/Container oder Live-Anbieter geprüft.

## Tatsächlich ausgeführte Nachweise (2026-10-18)

Gemeinsame Bearbeitung, Ausgangscommits: Backend `0ce197661b0760d1300cce3efcff097715f2e492`, Frontend `8e841b24d8285deefeb8c116b75c02fb0b42728c`, jeweils `feature/shared-editing`. Ausgangsstand: beide Builds, 621 Konsolen-, 300 HTTP- und 181 Frontendprüfungen erfolgreich.

| Bereich | Ergebnis |
|---|---|
| Backend | Build ohne Warnungen/Fehler; 627 Konsolenprüfungen mit SQLite/Versionsvergleich/Architektur |
| HTTP | 63 + 159 + 78 + 111 = 411; koordinierte Rechte-/Mitgliederraces, Einladungs-Versionen, Bild-/Kind-Rollback |
| Upgrade | Gepinnte echte Vorversion aus Git und archivierter Publish erfolgreich; Einzelbenutzer-Upgrade einschließlich Recovery/Production-Cookieattribute ebenfalls erfolgreich |
| EF / Vertrag | Fünf Migrationen, keine Modellabweichung; vier Pfadtests, Development-OpenAPI/Production-404, beide lokalen Vertragsvergleiche erfolgreich |
| Frontend | 191 Typ-/Nullability-Prüfungen; 202 Tests in 16 Dateien; Build 757,00 kB unter unveränderter Grenze |
| Chromium | 78 Prüfungen bei 320/390/899/900/1280 px mit getrennten Sitzungen; echter Versionskonflikt, lokale Felder, Abbruch/Übernahme, ganze Schrittsektion, explizites Speichern, Tastatur und Fokus |

Der 320-px-Konfliktvergleich wurde visuell geprüft. Browserprüfung fand veraltete FormArray-Kinddarstellung nach Übernahme der Server-Schrittsektion; `IngredientEditorComponent`/`StepEditorComponent` verwenden deshalb `ChangeDetectionStrategy.Eager`, ohne zusätzlichen Synchronisationszustand. Sitzungsablauf erhält lokale Felder/Bilder, entfernt private Serverbaselines und sperrt Schreiben; ausdrücklicher Kontowechsel verwirft private Zustände. Rechteverlust beim Bildupload verschweigt erfolgreiches Textspeichern nicht.

Der ältere Konten-vor-Profilen-Upgrade-Test wurde angepasst, in diesem Schritt mangels Publish nicht erneut ausgeführt. Nicht jede injizierte Komponenten-/HTTP-Fehlervariante wurde im Browser nachgestellt. Keine Benutzerdatenbank, neuen Pakete, gehostete CI, physischen Geräte, Live-Importanbieter oder öffentliches Deployment. Spätere Fehler/Korrekturen: [Audit vom 21.10.2026](shared-editing-audit.md).
