# User Stories: gemeinsame Einkaufsliste

Stand: 20.11.2026. **In GitLab veröffentlicht; fachliche Abnahme offen.** US-09 bis US-14 konkretisieren [EPIC-03](EPIC-03.md) als Erweiterung. Die US-IDs sind Dokumentations-IDs; GitLab-IIDs sind im Backlog zugeordnet. Feldschema, AK-Nummern und Testfalltabellen folgen [US-01 bis US-08](CORE.md). Automatisierte Nachweise gelten nur für die angegebenen Revisionen; fachliche Abnahme und Geräteprüfung bleiben offen.

## US-09 – Eine eigene Einkaufsliste anlegen und wiederfinden

**Story:** Als angemeldete Person möchte ich benannte Listen mit einer Vorschau sehen und eine eigene Liste anlegen, damit ich Einkäufe getrennt organisieren kann.

**Nutzen:** Einkäufe bleiben getrennt organisiert und die passende Liste ist schnell erreichbar.

| Feld | Inhalt |
|---|---|
| Use-Case | [UC-05 – Gemeinsam einkaufen](../wiki/Vision.md) |
| Priorität / Labels | P2; `extension`, `story`, `priority:P2`, `area:shopping`, `verification:pending` |
| Entwicklungsstand | im Code vorhanden; [Main-/Feature-Vergleich und Q-09](../../verification/shared-shopping-main.md) |
| Prüfstatus | Lokale automatisierte Teilnachweise vorhanden; fachliche Abnahme offen |
| Geplante Ansichten / API | [WF-08; API-16, API-17, API-22](../SHARED-SHOPPING-API.md) |
| Voraussetzungen | Aktives eingeladenes Testkonto; synthetische Listennamen |
| Abhängigkeiten | US-01; Kontobereitstellung durch EPIC-04 |

### Umfang und Abgrenzung

Benannte Liste erstellen, eigene Übersicht mit Vorschau und Öffnen. Keine Rezeptübernahme oder automatische Mengenaggregation.

### Akzeptanzkriterien

- AK1: Gültige Anlage speichert genau eine Liste mit dem anfragenden Konto als Owner; die autorisierte Übersicht liefert sie zurück.
- AK2: Leerer Name oder mehr als 100 Zeichen wird serverseitig ohne Anlage abgewiesen.
- AK3: Die Übersicht zeigt nur zugängliche Listen mit offenen/gekauften Anzahlen und Vorschau; fremde Listen sind nicht sichtbar.
- AK4: Detailzugriff prüft aktuelle Mitgliedschaft; identische ungewisse Anlage wird mit derselben Operations-ID ohne Duplikat bestätigt.

### Anmerkungen: Details und Testfälle

| Eingaben / Ausgangslage | Aktion | Erwartetes Ergebnis |
|---|---|---|
| Keine Listen; Name „Wocheneinkauf“ | Liste anlegen | Neue Liste mit eigener Owner-Rolle und leerem Inhalt |
| Name leer oder länger als 100 Zeichen | Speichern | Validierung; keine neue Liste |
| Antwort nach Anlage verloren | Identische Aktion erneut senden | Genau eine Liste, keine zweite Wirkung |

**Ergänzende Clientreferenz:** Übersicht und `/shopping-lists/{id}` verwenden die gelieferten Daten; Namensentwurf bei Fehler erhalten.

### Entwicklungsaufgaben

AK1–AK4 über API-/Operationstests einschließlich Rechte- und Fehlerfällen abgleichen; [Nachweise](../../verification/shared-shopping-main.md) zuordnen.

### Definition of Done

Abgeschlossen, wenn Kriterien einschließlich Rechte, Konflikte und Wiederholungen mit synthetischen Konten belegt und fachlich freigegeben sind. Abnahme offen.

### Offene Fragen

Priorisierung und fachliche Abnahme offen; Grenzen des [Prüfberichts](../../verification/shared-shopping-main.md) beachten.

## US-10 – Eine Einladung bewusst annehmen

**Story:** Als Owner möchte ich ein vorhandenes aktives Konto einladen; als eingeladene Person möchte ich zustimmen oder ablehnen, damit gemeinsamer Zugriff bewusst entsteht.

**Nutzen:** Gemeinsamer Zugriff entsteht bewusst und unabhängig von Kochbuchrechten.

| Feld | Inhalt |
|---|---|
| Use-Case | [UC-05 – Gemeinsam einkaufen](../wiki/Vision.md) |
| Priorität / Labels | P2; `extension`, `story`, `priority:P2`, `area:shopping`, `verification:pending` |
| Entwicklungsstand | im Code vorhanden; [Main-/Feature-Vergleich und Q-09](../../verification/shared-shopping-main.md) |
| Prüfstatus | Lokale automatisierte Teilnachweise vorhanden; fachliche Abnahme offen |
| Geplante Ansichten / API | [WF-08, WF-10; API-18 bis API-21](../SHARED-SHOPPING-API.md) |
| Voraussetzungen | Zwei bestehende aktive Testkonten; Owner-Liste |
| Abhängigkeiten | US-09; US-01; keine Kochbuchmitgliedschaft erforderlich |

### Umfang und Abgrenzung

Einladen, eigene Einladung annehmen/ablehnen und offene Einladung widerrufen. Kein öffentlicher Link und keine automatische Inhaltsfreigabe.

### Akzeptanzkriterien

- AK1: Nur der Owner kann per Benutzername einladen und eine offene Einladung widerrufen.
- AK2: Eine offene Einladung allein erlaubt keinen Inhaltszugriff.
- AK3: Annahme macht die Person zum Member; Ablehnung gewährt keinen Zugriff.
- AK4: Eine fremde oder widerrufene Einladung kann nicht angenommen werden; Kochbuch- oder Administratorrechte umgehen diese Grenze nicht.

### Anmerkungen: Details und Testfälle

| Eingaben / Ausgangslage | Aktion | Erwartetes Ergebnis |
|---|---|---|
| Aktives Konto koch_b; Owner koch_a | Einladen, vor Annahme Inhalt lesen | Einladung sichtbar; Listeninhalt noch gesperrt |
| Eigene offene Einladung | Annehmen | Member-Zugriff auf die Liste |
| Widerrufene oder fremde Einladung | Annahme versuchen | Kein unberechtigter Zugriff |

**Ergänzende Clientreferenz:** Eigene Einladungen mit Annahme/Ablehnung anbieten; vor Annahme keinen Listeninhalt anzeigen.

### Entwicklungsaufgaben

AK1–AK4 über API-/Operationstests einschließlich Rechte- und Fehlerfällen abgleichen; [Nachweise](../../verification/shared-shopping-main.md) zuordnen.

### Definition of Done

Abgeschlossen, wenn Kriterien einschließlich Rechte, Konflikte und Wiederholungen mit synthetischen Konten belegt und fachlich freigegeben sind. Abnahme offen.

### Offene Fragen

Priorisierung und fachliche Abnahme offen; Grenzen des [Prüfberichts](../../verification/shared-shopping-main.md) beachten.

## US-11 – Gemeinsam Einträge ergänzen und abhaken

**Story:** Als Mitglied möchte ich Textartikel ergänzen und als gekauft markieren, damit alle wissen, was noch fehlt.

**Nutzen:** Alle Beteiligten sehen, was noch fehlt, ohne gekaufte Artikel zu verlieren.

| Feld | Inhalt |
|---|---|
| Use-Case | [UC-05 – Gemeinsam einkaufen](../wiki/Vision.md) |
| Priorität / Labels | P2; `extension`, `story`, `priority:P2`, `area:shopping`, `verification:pending` |
| Entwicklungsstand | im Code vorhanden; [Main-/Feature-Vergleich und Q-09](../../verification/shared-shopping-main.md) |
| Prüfstatus | Lokale automatisierte Teilnachweise vorhanden; fachliche Abnahme offen |
| Geplante Ansichten / API | [WF-09; API-22, API-23, API-27, API-35](../SHARED-SHOPPING-API.md) |
| Voraussetzungen | Zwei angenommene Mitglieder; synthetische Artikeltexte |
| Abhängigkeiten | US-09, US-10 |

### Umfang und Abgrenzung

Freitext ergänzen, gekauft/offen umschalten und autorisierte Datenstände aktualisieren. Keine Zuordnung zu Rezeptzutaten und kein Offline-Schreiben.

### Akzeptanzkriterien

- AK1: Owner und Member können gültigen Freitext bis 500 Zeichen ergänzen; leere Eingaben werden abgewiesen.
- AK2: Gleichzeitig neu angelegte unterschiedliche Einträge bleiben beide erhalten.
- AK3: `purchased` speichert den gewünschten Zustand; erneutes Umschalten macht den Eintrag offen, ohne ihn zu löschen.
- AK4: Nach Commit erhalten berechtigte Abonnenten eine Invalidierung; erneuter autorisierter GET liefert den aktuellen Stand. Ereignisausfall rollt keinen Commit zurück.
- AK5: Dieselbe ungewisse Aktion erzeugt bei Wiederholung keine zweite Wirkung. Bewusst erneut eingegebener gleicher Text ist dagegen ein neuer Artikel.

### Anmerkungen: Details und Testfälle

| Eingaben / Ausgangslage | Aktion | Erwartetes Ergebnis |
|---|---|---|
| Zwei Mitglieder in derselben Liste | Gleichzeitig verschiedene Artikel ergänzen | Beide Einträge bleiben erhalten |
| Offener Artikel | Abhaken und erneut umschalten | Wechsel zwischen offen und gekauft; kein Löschen |
| Schreibantwort ungewiss | Mit identischer Operations-ID wiederholen | Genau eine Wirkung; erneute bewusste Aktion bleibt möglich |

**Ergänzende Clientreferenz:** Gekaufte Einträge getrennt anzeigen; nach Ereignis/Fokus/Wiederverbindung bzw. sichtbar alle 30 Sekunden lesen. Tastaturfokus erreichbar halten.

### Entwicklungsaufgaben

AK1–AK5 über API-/Operationstests einschließlich Rechte- und Fehlerfällen abgleichen; [Nachweise](../../verification/shared-shopping-main.md) zuordnen.

### Definition of Done

Abgeschlossen, wenn Kriterien einschließlich Rechte, Konflikte und Wiederholungen mit synthetischen Konten belegt und fachlich freigegeben sind. Abnahme offen.

### Offene Fragen

Priorisierung und fachliche Abnahme offen; Grenzen des [Prüfberichts](../../verification/shared-shopping-main.md) beachten.

## US-12 – Einen Artikel ohne stilles Überschreiben bearbeiten

**Story:** Als Mitglied möchte ich einen Artikel kurz für meine Bearbeitung schützen, damit parallele Änderungen nicht verloren gehen.

**Nutzen:** Parallele Textänderungen überschreiben sich nicht unbemerkt.

| Feld | Inhalt |
|---|---|
| Use-Case | [UC-05 – Gemeinsam einkaufen](../wiki/Vision.md) |
| Priorität / Labels | P2; `extension`, `story`, `priority:P2`, `area:shopping`, `verification:pending` |
| Entwicklungsstand | im Code vorhanden; [Main-/Feature-Vergleich und Q-09](../../verification/shared-shopping-main.md) |
| Prüfstatus | Lokale automatisierte Teilnachweise vorhanden; fachliche Abnahme offen |
| Geplante Ansichten / API | [WF-09; API-22, API-24 bis API-26, API-35](../SHARED-SHOPPING-API.md) |
| Voraussetzungen | Zwei Mitglieder; ein bestehender Artikel; Uhr/Timeout im Test kontrollierbar |
| Abhängigkeiten | US-11 |

### Umfang und Abgrenzung

Eintragsreservierung und versionsgeprüftes Speichern. Schutz gilt 15 Sekunden ohne Verlängerung; keine dauerhafte Sperre oder Entwurfswiederherstellung nach Neuladen.

### Akzeptanzkriterien

- AK1: Textbearbeitung reserviert nur den betroffenen Eintrag; andere Einträge bleiben nutzbar.
- AK2: Autorisierte Antwort nennt Bearbeiter/Ablaufzeit, nie den geheimen Reservierungstoken. Konkurrierendes Ändern, Abhaken oder Entfernen wird während des Schutzes abgewiesen.
- AK3: Speichern verlangt passende Eintragsversion und aktive eigene Reservierung; Textänderung und Freigabe werden atomar gespeichert.
- AK4: Nach 15 Sekunden wird der alte Token ungültig; derselbe Token verlängert oder erneuert den Schutz nicht. Neue Reservierung verlangt neuen Token und geprüfte Eintragsversion.
- AK5: Konflikt, Rechteverlust oder entfernte Liste erzeugt keine Schreibwirkung; eine verspätete Anfrage stellt keine gelöschte Liste wieder her.

### Anmerkungen: Details und Testfälle

| Eingaben / Ausgangslage | Aktion | Erwartetes Ergebnis |
|---|---|---|
| Mara bearbeitet einen Artikel | Sam versucht denselben Artikel zu ändern | Reservierung sichtbar; fremde Änderung abgewiesen |
| Ungespeicherter Text; Schutz abgelaufen | Aktuellen Stand prüfen und neu reservieren | Text bleibt erhalten; kein blindes Überschreiben |
| Zugriff wird während der Bearbeitung entzogen | Speichern versuchen | Schreibstopp; Text bleibt kopierbar |

**Ergänzende Clientreferenz:** Enter/Fokusverlust löst Speichern aus. Bei Ablauf aktuellen Stand prüfen und neu reservieren; Text bei Konflikt/Zugriffsverlust kopierbar halten. Kein Entwurfserhalt nach Neuladen.

### Entwicklungsaufgaben

AK1–AK5 über API-/Operationstests einschließlich Rechte- und Fehlerfällen abgleichen; [Nachweise](../../verification/shared-shopping-main.md) zuordnen.

### Definition of Done

Abgeschlossen, wenn Kriterien einschließlich Rechte, Konflikte und Wiederholungen mit synthetischen Konten belegt und fachlich freigegeben sind. Abnahme offen.

### Offene Fragen

Priorisierung und fachliche Abnahme offen; Grenzen des [Prüfberichts](../../verification/shared-shopping-main.md) beachten.

## US-13 – Entfernen kurz rückgängig machen

**Story:** Als Mitglied möchte ich einen versehentlich entfernten Artikel kurz wiederherstellen, damit ein Fehlklick korrigierbar ist.

**Nutzen:** Ein versehentliches Entfernen kann kurz korrigiert werden, ohne doppelte Wirkungen.

| Feld | Inhalt |
|---|---|
| Use-Case | [UC-05 – Gemeinsam einkaufen](../wiki/Vision.md) |
| Priorität / Labels | P2; `extension`, `story`, `priority:P2`, `area:shopping`, `verification:pending` |
| Entwicklungsstand | im Code vorhanden; [Main-/Feature-Vergleich und Q-09](../../verification/shared-shopping-main.md) |
| Prüfstatus | Lokale automatisierte Teilnachweise vorhanden; fachliche Abnahme offen |
| Geplante Ansichten / API | [WF-09; API-28, API-29](../SHARED-SHOPPING-API.md) |
| Voraussetzungen | Zugänglicher Artikel ohne fremde Reservierung |
| Abhängigkeiten | US-11 |

### Umfang und Abgrenzung

Artikel entfernen und für fünf Sekunden rückgängig machen. Kein dauerhafter Papierkorb und keine Wiederherstellung einer gelöschten Gesamtliste.

### Akzeptanzkriterien

- AK1: Ein autorisiertes Entfernen berücksichtigt Version und fremde Reservierung.
- AK2: Nur der löschende Nutzer darf binnen fünf Sekunden ab ursprünglichem Commit dieselbe ID samt Text/Gekauft-Zustand wiederherstellen; Bezug ist die Löschoperation. Wiederholung verlängert die Frist nicht.
- AK3: Ein verspäteter Wiederholung des Löschens entfernt einen bereits wiederhergestellten Eintrag nicht erneut.
- AK4: Nach Ablauf wird kein dauerhafter Papierkorb versprochen; die gelöschte Gesamtliste wird durch Artikel-Rücknahme nicht wieder angelegt.

### Anmerkungen: Details und Testfälle

| Eingaben / Ausgangslage | Aktion | Erwartetes Ergebnis |
|---|---|---|
| Artikel vorhanden; passende Version | Entfernen und sofort Rücknahme | Artikel wird entfernt und wiederhergestellt |
| Artikel bereits per Rücknahme wiederhergestellt | Alten Löschauftrag erneut zustellen | Wiederhergestellter Artikel bleibt erhalten |
| Rücknahme-Frist abgelaufen oder ganze Liste gelöscht | Wiederherstellung versuchen | Keine unerlaubte Wiederanlage |

**Ergänzende Clientreferenz:** Rücknahmefrist aus Serverantwort anzeigen; kein dauerhafter Papierkorb und keine Wiederanlage gelöschter Listen.

### Entwicklungsaufgaben

AK1–AK4 über API-/Operationstests einschließlich Rechte- und Fehlerfällen abgleichen; [Nachweise](../../verification/shared-shopping-main.md) zuordnen.

### Definition of Done

Abgeschlossen, wenn Kriterien einschließlich Rechte, Konflikte und Wiederholungen mit synthetischen Konten belegt und fachlich freigegeben sind. Abnahme offen.

### Offene Fragen

Priorisierung und fachliche Abnahme offen; Grenzen des [Prüfberichts](../../verification/shared-shopping-main.md) beachten.

## US-14 – Mitglieder und Lebenszyklus verwalten

**Story:** Als Owner möchte ich Name, Mitglieder und Eigentum verwalten; als Member möchte ich austreten können.

**Nutzen:** Verantwortung und Zugriffsrechte bleiben beim Teilen und Beenden einer Liste eindeutig.

| Feld | Inhalt |
|---|---|
| Use-Case | [UC-05 – Gemeinsam einkaufen](../wiki/Vision.md) |
| Priorität / Labels | P2; `extension`, `story`, `priority:P2`, `area:shopping`, `verification:pending` |
| Entwicklungsstand | im Code vorhanden; [Main-/Feature-Vergleich und Q-09](../../verification/shared-shopping-main.md) |
| Prüfstatus | Lokale automatisierte Teilnachweise vorhanden; fachliche Abnahme offen |
| Geplante Ansichten / API | [WF-10; API-30 bis API-34](../SHARED-SHOPPING-API.md) |
| Voraussetzungen | Owner und angenommenes Member; synthetische Liste |
| Abhängigkeiten | US-09, US-10 |

### Umfang und Abgrenzung

Umbenennen, Mitglieder entfernen, Eigentum übertragen, austreten und bestätigtes Gesamtlöschen. Owner-Rechte gelten nur für die jeweilige Liste; Gesamtlöschen überstimmt aktive Artikelreservierungen.

### Akzeptanzkriterien

- AK1: Nur der Owner benennt um, entfernt andere Mitglieder oder überträgt Eigentum an ein bestehendes Mitglied.
- AK2: Ein Member kann selbst austreten. Der Owner überträgt vorher das Eigentum oder löscht die Liste bewusst.
- AK3: Gesamtlöschen prüft Owner-Recht, administrative Version und Operations-ID; aktive Artikelreservierungen verhindern diese Aktion nicht.
- AK4: Nach Entzug/Löschen können Betroffene weder Inhalte lesen/schreiben noch historische Operationsbelege als Zugriffsersatz verwenden.
- AK5: Administrative Änderungen und ihr Beleg sind atomar; alte Versionen oder wiederverwendete Operations-IDs mit anderer Nutzlast ändern keine Rechte.

### Anmerkungen: Details und Testfälle

| Eingaben / Ausgangslage | Aktion | Erwartetes Ergebnis |
|---|---|---|
| Owner und Member | Eigentum an Member übertragen | Neuer Owner; bisheriger Owner kann als Member austreten |
| Member ohne Owner-Rolle | Liste umbenennen oder fremdes Mitglied entfernen | Server verweigert Owner-Aktion |
| Owner; aktuelle/alte Listenversion | DELETE mit jeweiligem If-Match | Aktuell löscht atomar; veraltet erhält den Bestand |

**Ergänzende Clientreferenz:** Löschbestätigung abbrechbar; Zugriffsverlust erklären, lokalen Text kopierbar halten. Tastatur, beschriftete Aktionen, lange Texte und mobile Breite ergänzend abnehmen.

### Entwicklungsaufgaben

AK1–AK5 über API-/Operationstests einschließlich Rechte- und Fehlerfällen abgleichen; [Nachweise](../../verification/shared-shopping-main.md) zuordnen.

### Definition of Done

Abgeschlossen, wenn Kriterien einschließlich Rechte, Konflikte und Wiederholungen mit synthetischen Konten belegt und fachlich freigegeben sind. Abnahme offen.

### Offene Fragen

Priorisierung und fachliche Abnahme offen; Grenzen des [Prüfberichts](../../verification/shared-shopping-main.md) beachten.
