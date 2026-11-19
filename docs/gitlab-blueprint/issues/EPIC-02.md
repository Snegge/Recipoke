# EPIC-02 – Kochbücher organisieren und gezielt teilen

**Ziel:** Nutzer führen zusätzliche Sammlungen und bestimmen bewusst, wer sie lesen oder ändern darf.

**Priorität / Labels:** P2; `epic`, `extension`, `priority:P2`, `area:cookbooks`, `verification:pending`. Normales Issue mit Label `epic`.

**Grober Umfang:** Vorhandene Kochbuchanlage, Name/Beschreibung/Cover, Einladung mit Zustimmung, Rollen Editor/Viewer, Mitgliederverwaltung, Austritt und bestätigte Löschung durch Owner. Rechte-/Versionsprüfung bleibt für bestehende geteilte Daten auch im Core Pflicht.

**Abgrenzung:** Core US-02 wählt nur einen vorhandenen Kontext. Kein öffentliches Rezeptportal und kein neuer Rollenbaukasten. Kochbuch-Ownership-Transfer ist laut README zurückgestellt; Shopping-Ownership-Transfer ist davon unabhängig bereits im Code.

**Entwicklungsstand:** im Code vorhanden; [Kochbuch-DTOs, Endpunkte und Rollen Q-03](../nachweise/QUELLEN.md#q-03--kochbuchkontext-und-rechte), [Accounts-Runbook Q-07](../nachweise/QUELLEN.md#q-07--erweiterungen). Prüfstatus: statisch geprüft; offen.

**Abhängigkeiten:** US-01, US-02; Konten aus EPIC-04. QS-03/QS-04 sichern die gemeinsamen Inhalte ab. Erweiterungsaktionen und Einladungsbox liegen außerhalb der geplanten Core-Ansicht WF-02; sie bleiben in der Anwendung erhalten.
