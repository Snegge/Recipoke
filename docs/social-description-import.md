# Website-, Social- und Textimport

`POST /api/recipes/import` nimmt Rezeptseiten, öffentliche YouTube-Videos/Shorts, TikTok-Videos, Instagram-Reels oder eingefügten Text entgegen. Social-Import liest ausschließlich yt-dlps vollständiges `description`-Feld: keine Medien, Titelersatz, Untertitel, Kommentare oder verfolgten Bio-Links. Import liefert einen prüfbaren Entwurf und speichert kein Rezept. Fotoimport ist nicht implementiert; Website-Bilder und manuelle Uploads bleiben verfügbar.

## Einrichtung

Dokumentierter Entwicklungsstand: .NET SDK 10.0.401, YoutubeDLSharp 1.2.0, Python 3.12.14, yt-dlp 2026.08.19, yt-dlp-ejs 0.8.0, Node 24.19.0. Installation benötigt Python 3.10+ und Node 24; kein FFmpeg. Abhängigkeiten werden beim Setup/Imagebau installiert, niemals während einer Importanfrage aktualisiert.

Im Backend-Verzeichnis, Bash:

```bash
dotnet restore
dotnet tool restore
python3 -m venv .tools/yt-dlp
.tools/yt-dlp/bin/python -m pip install -r tools/requirements-yt-dlp.txt
.tools/yt-dlp/bin/yt-dlp --version
export SocialImport__YtDlpPath="$PWD/.tools/yt-dlp/bin/yt-dlp"
export SocialImport__NodePath="$(command -v node)"
export RecipeText__Model=gemini-flash-latest
read -r -s -p 'Gemini-API-Schlüssel: ' RecipeText__ApiKey; printf '\n'
export RecipeText__ApiKey
dotnet build
dotnet run --project backend/RecipeAtlas.Api/Recipoke.Api.csproj --launch-profile http
```

Python-/Konfigurationsschritte unter PowerShell 7:

```powershell
py -3 -m venv .tools/yt-dlp
& .tools/yt-dlp/Scripts/python.exe -m pip install -r tools/requirements-yt-dlp.txt
& .tools/yt-dlp/Scripts/yt-dlp.exe --version
$env:SocialImport__YtDlpPath = Join-Path $PWD '.tools/yt-dlp/Scripts/yt-dlp.exe'
$env:SocialImport__NodePath = (Get-Command node).Source
$env:RecipeText__Model = 'gemini-flash-latest'
$env:RecipeText__ApiKey = Read-Host 'Gemini-API-Schlüssel' -MaskInput
```

Alternativ .NET-User-Secrets für `RecipeText:ApiKey`/`Model` nutzen. `SocialImport:YtDlpPath` und `NodePath` dürfen bestehende Installationen referenzieren; Standard ist `yt-dlp`/`node` aus PATH. Geheimnisse gehören weder in Git, Clientcode noch Protokolle. Produktiv die vorhandene Geheimnisverwaltung verwenden. Bootstrap und Bestandsschutz: [README](../README.md).

Fehlende Modellkonfiguration betrifft nur Social-/Textextraktion; Website-Import bleibt verfügbar. Gemini nutzt `POST https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent`, Header `x-goog-api-key`, `responseMimeType: application/json` und `responseJsonSchema`. `gemini-flash-latest` ist ein konfigurierbarer Alias, keine feste Modellrevision. Verfügbarkeit im eigenen Providerprojekt vor Einsatz prüfen; die Dokumentation behauptet keinen aktuellen Live-Test.

## Vertrag und Entwurfsprüfung

Anmeldung und `X-RecipeAtlas: 1` sind erforderlich. Beispiele mit vorhandener, lokal geschützter Cookie-Datei:

```bash
curl -b cookies.txt -H 'X-RecipeAtlas: 1' -H 'Content-Type: application/json' \
  --data '{"url":"https://youtu.be/BaW_jenozKc"}' \
  http://localhost:5080/api/recipes/import

curl -b cookies.txt -H 'X-RecipeAtlas: 1' -H 'Content-Type: application/json' \
  --data '{"text":"Eierpfanne\n2 Portionen\n3-4 Eier\n1/2 cup Milch\nSalz nach Geschmack\nAlles mischen.\nIn der Pfanne garen.","url":"https://youtu.be/BaW_jenozKc"}' \
  http://localhost:5080/api/recipes/import
```

Ohne `url` ist der zweite Aufruf reiner Textimport; bei manuellem Beschreibungstext kann die Social-URL als Quelle erhalten bleiben. PowerShell: `Invoke-RestMethod` mit `WebRequestSession`/`ConvertTo-Json` oder `curl.exe --data-binary @request.json` mit UTF-8. Private Testdateien nicht einchecken.

Das Modell darf nur belegte Quellangaben liefern. Textstellen werden nach Leerraumnormalisierung abgeglichen; explizite Portionen müssen dem Original entsprechen. Typen, Längen, Sammlungsgrößen und unbekannte Felder werden geprüft. Das belegt keine vollständige semantische Richtigkeit. Mehrere Rezepte werden zur Eingrenzung zurückgewiesen; ohne Rezept folgt `no_recipe`. Zutaten ohne Schritte bleiben ein Teilentwurf. Fehlende Pflichtangaben müssen vor Speicherung ergänzt, KI-Zutaten ausdrücklich geprüft werden.

Mengen werden anschließend durch den bestehenden Parser normalisiert ([Mengenregeln](quantity-strings.md)). lb/oz werden zu g, cups/fluid oz zu ml; unbestimmte Volumina nutzen US-Annahmen mit Prüfhinweis. Keine dichtefreie Umrechnung in Gramm. Der Client zeigt Quelltext als Text, nicht HTML; Auswahl eines beschreibbaren Kochbuchs und Entwurfsprüfung liegen vor dem getrennten Rezept-Speichern.

## Sicherheits- und Laufzeitgrenzen

| Bereich | Grenze |
|---|---|
| Social-URLs | HTTPS/443, keine Zugangsdaten; freigegebene Hosts/Pfade, keine Profile/Playlists |
| Kurzlinks | TikTok vm/vt/t und Instagram `/share/reel/`: höchstens vier geprüfte Weiterleitungen innerhalb derselben Plattform |
| HTTP-Abruf | Öffentliche DNS-Ziele, an geprüfte öffentliche IPv4-Adressen gebundene Verbindung; keine automatischen Redirects, Cookies oder Proxies |
| Prozesse | Keine Shell, Browser-Cookies, Plugins, entfernten JS-Komponenten, Updates oder Medien-/Untertiteldateien; Geheimnisse aus Kindumgebung entfernt |
| Parallelität | Höchstens zwei Metadatenprozesse und zwei Modellaufrufe; keine Warteschlange |
| Zeit | Prozess 30 s, Gemini 45 s, Social gesamt 80 s, Text 50 s, Browser 90 s |
| Größe | stdout 2 MiB, stderr 64 KiB, Eingabetext 20.000 Zeichen, strukturiertes Rezept-JSON 64 KiB |
| Abbruch | Anfrageabbruch beendet den Prozessbaum; vorhandenes authentifiziertes Importlimit bleibt bestehen |

HttpClient-Prüfungen schützen **nicht** yt-dlps spätere DNS-/Extractor-/Node-Verbindungen. Deployment muss private und Link-Local-Ziele für IPv4/IPv6 sperren. Ohne diese Isolation bleiben DNS-Rebinding und künftige Extractoränderungen Risiken. Es gibt keine Proxyrotation oder Umgehung von Anmeldesperren. Rohtexte, Modellantworten und stderr werden weder protokolliert noch als Fehlerdetail ausgegeben.

Private/gelöschte/altersbeschränkte Beiträge, Botprüfungen, Limits oder Plattformänderungen können Abrufe verhindern. Fehlermeldung und manuelles Einfügen bleiben der Rückweg; simulierte Tests belegen keine Live-Plattformunterstützung.

## Prüfungen und historischer Nachweis

Standard: Konsolenrunner, `tests/integration.py` und Vertragsvergleich beider Checkouts; keine externen oder bezahlten Modellaufrufe. Abgedeckt sind Deutsch/Englisch, Teilentwürfe, erfundene/ungültige Werte, Weiterleitungen, Zeitlimits, Abbruch, Prozessgrenzen und Website-Import.

Optionaler Metadatenabruf ohne KI-Aufruf:

```sh
dotnet run --no-build --project tests/Recipoke.Tests -- --live-social 'https://www.youtube.com/watch?v=BaW_jenozKc' 'https://www.tiktok.com/@leenabhushan/video/6748451240264420610' 'https://www.instagram.com/reel/Chunk8-jurw/'
```

Ausgabe enthält Ergebnis und Beschreibungslänge, keine Inhalte. Testlinks können entfallen. Historische Prüfung: Build ohne Warnungen/Fehler, 567 deterministische und 62 HTTP-Prüfungen, gleiche Mengen-/Einheitentestdaten, Frontend-Build und 134 Tests. Chromium: 35 Social-/Textübergaben und 51 bestehende UI-Prüfungen bei 320/390/600/1280 px mit simulierten APIs. Migrationsexport/-erhalt erfolgreich; SQLite unterstützt EF-`--idempotent` nicht.

Live-Versuche scheiterten an DNS/Netzwerk bzw. CONNECT 403 für alle drei Plattformen. TikTok meldete zusätzlich fehlende optionale Impersonation-Unterstützung; keine Umgehung ergänzt. Gemini und Social-Import wurden nicht vollständig live geprüft. Ein damaliger Containerbau scheiterte am Microsoft-Runtime-Download (403); spätere allgemeine Containernachweise stehen im [Cloud-Bericht](verification/cloud-deployment.md), sie ersetzen keinen Live-Importtest.

## Containerbetrieb

Docker installiert die gepinnten Python-/yt-dlp-/EJS-/Node-Abhängigkeiten beim Build. API läuft ohne root mit bestehendem Datenvolume. Compose übernimmt `RecipeText__ApiKey`/`RecipeText__Model` aus der geschützten Hostumgebung; leerer Schlüssel lässt Website-Import verfügbar. Bereitstellung: [README](../README.md#lokaler-containerbetrieb) bzw. [Cloud-Anleitung](cloud-deployment.md). Social-Import selbst benötigt keine Migration.


## Quellen

- [YoutubeDLSharp 1.2.0 package](https://www.nuget.org/packages/YoutubeDLSharp/1.2.0)
  und [Quellcode/API](https://github.com/Bluegrams/YoutubeDLSharp).
- [yt-dlp 2026.08.19 release](https://github.com/yt-dlp/yt-dlp/releases/tag/2026.08.19)
  und [Abhängigkeiten/EJS](https://github.com/yt-dlp/yt-dlp#dependencies).
- [Google-Gen-AI-SDK: strukturierte Ausgaben](https://github.com/googleapis/python-genai#json-response-schema),
  [REST-JSON-Beispiele](https://github.com/google-gemini/cookbook/blob/main/quickstarts/rest/JSON_mode_REST.ipynb),
  [REST-Dienstdefinitionen](https://github.com/googleapis/googleapis/blob/master/google/ai/generativelanguage/v1beta/generative_service.proto).
