# EPIC-04 – Konten per Einladung bereitstellen und pflegen

**Ziel:** Zugang zur privaten Installation lässt sich kontrolliert vergeben, entziehen und persönlich pflegen.

**Priorität / Labels:** P2; `epic`, `extension`, `priority:P2`, `area:auth`, `verification:pending`. Normales Issue mit Label `epic`.

**Grober Umfang:** Bestehende Administrator-Einladungen, Einladungsannahme mit persönlichem Kochbuch, Aktivierung/Deaktivierung, Profilname/E-Mail/Avatar und Passwortwechsel. Initiales Administrator-Setup ist eine vorhandene betriebliche Voraussetzung des Cores.

**Abgrenzung:** US-01 deckt nur Login/Sitzung/Logout ab. Keine öffentliche Registrierung, kein automatischer E-Mail-Versand und keine behauptete E-Mail-Verifikation. Account-Löschung, Promotion-UI und Passwortreset-Zustellung sind laut README zurückgestellt.

**Entwicklungsstand:** im Code vorhanden für die genannten Basisabläufe; zurückgestellte Teile geplant ohne Termin. [Auth-/Account-Quellen Q-02](../nachweise/QUELLEN.md#q-02--routen-und-sitzungen), [Runbook Q-07](../nachweise/QUELLEN.md#q-07--erweiterungen). Prüfstatus: statisch geprüft; offen.

**Abhängigkeiten:** Bestehendes Administrator-Setup; US-01 für angemeldete Pflege, öffentliche Einladungsannahme ist ein separater bestehender Einstieg. Keine tatsächliche Kontoanlage im Rahmen dieses Blueprints.
