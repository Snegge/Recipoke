# Prüfprotokoll des lokalen Blueprints

Stand: 19.11.2026. Die Abschnitte ab „Historische Prüfungen vom 18.11.2026“ dokumentieren den damaligen Zustand vor Entfernung der Wireframes. Geprüft werden Dokumentationsartefakte und Erhalt des Arbeitsstands, nicht die Anwendung als funktionsfähiges Gesamtsystem.

## GitLab-Übernahme vom 19.11.2026

Die spätere Prüfung über glab mit bestehender Keyring-Anmeldung war außerhalb der Sandbox erfolgreich. Der vollständige Issue-Bestand (offen und geschlossen) und das Wiki waren leer. 16 Blueprint-Labels und 14 offene Issues wurden angelegt. Die früheren Zugriffsfehler unten beschreiben den historischen Vorbereitungsstand. Aktuelle Zuordnung und Übertragung: [Übernahmeprotokoll](GITLAB-UEBERNAHME.md).

## Frühere lokale Vorbereitung vom 19.11.2026

Die fünf SVG-Dateien und fünf PNG-Vorschauen wurden auf Wunsch entfernt. Die Seite Wireframes enthält fünf ausdrücklich offene Zeichnungen und die bestehende fachliche Zuordnung. README, Stories, Validierung und API-Entwurf wurden entsprechend angepasst. Der Prüfhelfer prüft jetzt die fünf Screen-IDs statt der entfernten Grafiken.

GitLab-Git-Lesezugriff war erfolgreich; API-Zugriff mit der gespeicherten Anmeldung scheiterte zweimal mit HTTP 401. Für das Wiki meldete GitLab ein noch nicht vorhandenes Repository. Keine Issues, Labels oder Wiki-Seiten wurden erstellt; kein Commit oder Push ausgeführt. Die Anleitung und die lokalen Importdateien stehen unter [GitLab-Übernahme](GITLAB-UEBERNAHME.md).

Der CSV-/Wiki-Export prüft seine Links, alle 14 IDs, Label-Zuordnungen und den CSV-Roundtrip. Der Dokumentationscheck prüft weiterhin lokale Links/Anker, Pflichtfelder, API-Vertrag und den historischen SHA256-Ausgangszustand.

Beide Prüfungen liefen am 19.11.2026 mit dem vorhandenen Python 3.12 erfolgreich:

```text
OK: 14 CSV-Issues und 4 Wiki-Seiten lokal erzeugt; Links, Labels und CSV-Roundtrip geprüft.
OK: 29 Markdown-Dateien, 262 lokale Links/Anker, 4 Visionssätze.
OK: 8 Core-Stories, 6 Epics, 5 Szenarien, 5 Screen-Zuordnungen, 15 API-Operationen.
OK: 437 Ausgangsdateien außerhalb Blueprint unverändert (SHA256).
```

Die Import-URLs sind vorbereitete Zielpfade, keine bestätigten veröffentlichten Seiten. GitLab-Rendering, vorhandene Issues/Labels und der tatsächliche CSV-Import bleiben ungeprüft. Die Anleitung nennt deshalb die nötige Reihenfolge (Repository, Wiki, Labels, Issues) und den Duplikatabgleich. Es wurden keine Anwendungstests oder Builds gestartet.

## Historische Prüfungen vom 18.11.2026

| Prüfung | Methode | Ergebnis |
|---|---|---|
| Geltende AGENTS.md und bestehender Blueprint | Suche in beiden Repositories und übergeordneten Workspace-Verzeichnissen, einschließlich versteckter Dateien | Keine geltende AGENTS.md gefunden; kein vorbestehender Blueprint |
| Vorlagenabgleich | PDF-Textströme mit vorhandener Python-Standardbibliothek/Unicode-Tabellen gelesen | Alle drei PDFs inhaltlich berücksichtigt; Layout/Fettmarkierungen nicht vollständig rekonstruiert |
| Vision | Satzanzahl und manuelle Prüfung von Problem, Zielgruppe, Nutzen | Vier Sätze, vier Kern-Use-Cases |
| Core-Stories | Strukturcheck und inhaltlicher Abgleich mit Endpunkten, DTOs, Validierung, Templates und Abläufen | Acht getrennte Dateien, Akzeptanzkriterien, konkrete Eingaben/Aktionen/Ergebnisse; zusätzliche Template-Felder vorhanden |
| Erweiterungen | Dateicheck/Labels | Sechs grobe normale Issue-Entwürfe mit `epic`, keine erfundenen GitLab-Nummern |
| Qualitätsszenarien | Strukturcheck und inhaltliche Prüfung gegen Spickzettel | Fünf Szenarien mit sechs Feldern, Zielmaßen und H/M/L; zwei Modifiability-Szenarien |
| Wireframes | XML-Parser, PNG-Dateiköpfe und lokale Chrome-Rasterung; alle fünf PNGs visuell angesehen | Fünf gültige SVGs und fünf PNGs, Daten/Eingaben markiert; Zeichnungen bei 390 Pixeln lesbar |
| API-Abdeckung | Manuell Screenaktion → API-Tabelle; maschinell Methode/Pfad → lokaler OpenAPI-Snapshot | 15 vorhandene Operationen; lokale Aktionen korrekt ohne Write; keine API-Erweiterung erforderlich |
| Stack-ADR | Projektdateien, Lockfile, vorhandene ADRs | Belegte Versionen, SQLite/PostgreSQL-Differenzierung, heutige Alternativen; fehlender SDK-Pin ausdrücklich dokumentiert |
| IDs und Links | Rein lesender Python-Check | IDs, lokale Dateien und explizite Markdown-Anker geprüft; keine externe Linkprüfung |
| Bestehende lokale Dateien | SHA256-Vergleich gegen Ausgangszustand | Ergebnis des abschließenden Prüflaufs unten |
| Änderungsumfang / Git | Abschließender lesender Status-/HEAD-Vergleich beider Repositories | Ergebnis des abschließenden Prüflaufs unten |
| Externe Aktionen | Kontrolle der ausgeführten Arbeitsschritte | Keine Pushes, API-Schreibzugriffe, Issues, Wiki-Änderungen, PRs, Deployments oder sonstige externe Anlagen |

Die PNGs wurden mit installiertem Chrome aus lokalen `file:`-SVGs erzeugt, unsichtbar mit neuem temporärem Profil, deaktivierten Hintergrunddiensten und blockierter externer Namensauflösung. Es wurde weder eine Recipoke-Instanz gestartet noch ein bestehendes Browserprofil verwendet. Beim ersten SVG-Export wurde ein Umlaut-Encodingproblem sichtbar; die SVG-Texte wurden vor dem endgültigen Export korrigiert. Diese Korrektur betrifft ausschließlich Blueprint-Grafiken.

Der vorhandene MiKTeX-pdftotext-Aufruf scheiterte in der Sandbox an seiner Initialisierung; keine Installation oder Einrichtung wurde vorgenommen. Der anschließende PDF-Abgleich nutzte vorhandenes Python ohne zusätzliche Pakete. Die Standard-python-/py-Aliase waren nicht ausführbar; verwendet wurde das vorhandene Python 3.12 über seinen absoluten Pfad.

## Reproduzierbare reine Dokumentationsprüfung

Mit vorhandenem Python im Repository-Stamm:

```text
python docs/gitlab-blueprint/nachweise/pruefen.py
```

Falls der Windows-Alias nicht funktioniert, den installierten Python-Interpreter direkt verwenden. Der Check liest nur Dateien: Linkziele/Anker, IDs, Pflichtabschnitte, Screen-IDs, Import-CSV, dokumentierte API-Operationen im vorhandenen Snapshot und SHA256-Ausgangsdateien. Er startet keine App, greift auf keine Datenbank zu und schreibt weder Git noch externe Dienste. Seine Link-/Slug-Funktionen enthalten kleine Selbstprüfungen. Bei später absichtlich geänderten Anwendungsdateien schlägt der historische Hashvergleich erwartungsgemäß fehl.

## Historischer abschließender Prüflauf vom 18.11.2026

Der lokale Dokumentationscheck lief erfolgreich mit dem installierten Python 3.12:

```text
OK: 25 Markdown-Dateien, 285 lokale Links/Anker, 4 Visionssätze.
OK: 8 Core-Stories, 6 Epics, 5 Szenarien, 5 SVG/PNG-Paare, 15 API-Operationen.
OK: 437 Ausgangsdateien außerhalb Blueprint unverändert (SHA256).
```

Die Vision beantwortet manuell geprüft Problem (verstreute Rezepte), Zielgruppe (zu Hause kochende Menschen) und Nutzen (finden, portionieren, mobil zusammenhängend nutzen). Alle 15 Methoden-/Pfadpaare existieren im vorhandenen OpenAPI-Snapshot; Feldnamen wurden zusätzlich gegen DTOs und Client-Services gelesen. Die Quellenprüfung korrigierte das erste Änderungsszenario auf die tatsächlich noch nicht kanonische Einheit `bunch`/„Bund“; `pinch` existiert bereits und wird nicht als neu vorgeschlagen.

Alle fünf endgültigen PNGs wurden nach der Umlautkorrektur erneut exportiert und visuell angesehen: lesbare Beschriftungen, vollständige Kästen, keine abgeschnittenen Randtexte. Maße: WF-01 390×664, WF-02 390×884, WF-03 390×1092, WF-04 390×1654, WF-05 390×1276 Pixel. Längere Ansichten sind ausdrücklich scrollbare Inhaltszeichnungen mit alternativen Zuständen. Die SVGs enthalten editierbare Text-/Rechteckelemente und wurden als XML geparst.

Der separate lesende Git-Abgleich bestätigte in **beiden** Repositories unveränderte HEADs und einen unveränderten Status außerhalb `docs/gitlab-blueprint/`. Die aktuelle Git-Dateiliste enthält außerhalb dieses Ordners keine neuen nicht ignorierten Pfade. `git diff --check` bestand in beiden Repositories; vorhandene LF/CRLF-Hinweise wurden ausgegeben, ohne Dateien oder Einstellungen zu ändern. Der neue Ordner ist unversioniert; es erfolgte kein Staging.

Backend-Status am Ende: `?? Hochschulvorlagen/` (vorbestehend) und `?? docs/gitlab-blueprint/` (neu). Frontend-Status entspricht vollständig der gesicherten Baseline. Insgesamt entstanden **40 Dateien ausschließlich im Blueprint-Ordner**: 25 Markdown-Dateien, 5 SVGs, 5 PNGs, 3 PDF-Textauszüge, 1 Ausgangszustands-JSON und 1 rein lesender Prüfhelfer.

Die Hashaussage umfasst 437 Git-bekannte bzw. nicht ignorierte Ausgangsdateien. Ignorierte Datenbanken, Secrets und Build-Caches wurden nicht vollständig gehasht; sie wurden weder geöffnet noch durch Anwendungsstarts/Builds beschrieben. Temporäre isolierte Chrome-Profile dienen nur dem Grafikexport und sind keine Projekt-/Abgabedateien. Anwendungscode, Tests, Konfiguration, Abhängigkeiten, Lockfiles, Migrationen und CI blieben unverändert. Nichts wurde committed, gestaged, gepusht oder extern angelegt.

## Prüflücken der ursprünglichen Prüfung vom 18.11.2026

- Keine Anwendungstests, Builds, Installation, Migrationen, Seed-Vorgänge oder Datenbankzugriffe. Der SQLite-Start migriert automatisch; Code und bestehende Screenshots reichen für diese Dokumentationsaufgabe.
- Keine neue funktionale Abnahme der Story-Kriterien, keine Provider-Live-Tests, Lastmessungen, repräsentative Usabilitystudie oder Prüfung auf physischen Mobilgeräten. Historische Berichte sind nicht als aktuelle Testergebnisse übernommen.
- Mermaid-Quelltext strukturell gelesen; kein lokaler Mermaid-Renderer festgestellt oder installiert. Darstellung und tatsächliche Anker/Assetpfade im späteren GitLab-Wiki bleiben zu prüfen.
- SVGs/PNGs sind statische Skizzen; Tastatur, Screenreader und tatsächliche Touchbedienung müssen an einer später autorisiert geprüften Anwendung bewertet werden.
- GitLab-Bestand und Importresultat wurden nicht abgefragt. Duplikatabgleich, Nummernzuordnung und Übertragung bleiben gemäß [GITLAB-UEBERNAHME.md](GITLAB-UEBERNAHME.md) offen.
- Core-Abgrenzung und persönliche Technologieerfahrung bleiben markierte Annahmen A-01/A-02. Keine grundlegende fachliche Entscheidung blockiert den lokalen Blueprint.
