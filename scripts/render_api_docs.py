"""Render reviewable endpoint documentation/examples from the maintained YAML contract.

Run only when deliberately updating the Wiki intermediate snapshot. --check is read-only.
Publishing to GitLab is a separate, explicitly authorized action.
"""
import argparse
import json
import re
from api_contract import load_contract, ROOT

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--check', action='store_true')
args = parser.parse_args()
contract = load_contract()
archive = 'https://gitlab.rlp.net/mab-ws2026/recipoke/-/wikis/API-Entwurf-Stand-2026-12-10'
wiki = ['# API-Entwurf', '',
        'Überarbeiteter Zwischenstand vom 10.12.2026. Ab jetzt wird der Vertrag in '
        '[docs/api/openapi.yaml](../../api/openapi.yaml) gepflegt. Diese Wiki-Fassung bleibt als Zwischenstand erhalten.', '',
        '## Sicherung des bisherigen Entwurfs', '',
        f'Der zuvor veröffentlichte Entwurf wurde **vor der Änderung unverändert gesichert**: [Wiki-Sicherung]({archive}) '
        'und [versionierbare lokale Kopie](../../api/history/API-Entwurf-2026-12-10.md). '
        'Die bestehende Seitenhistorie bleibt erhalten. Die Sicherung bezeichnet den tatsächlich vorgefundenen Stand; '
        'sie behauptet keine nachträgliche Zuordnung zu einem unbekannten ursprünglichen Worksheet-3-Commit.', '',
        '## Langfristiger Vertrag', '',
        contract['info']['description'], '',
        'Alle IDs sind UUIDs. Geschützte Aufrufe verwenden das HttpOnly-Cookie `Recipoke.Session`. '
        'Schreibende API-Aufrufe benötigen `X-RecipeAtlas: 1`. JSON: `application/json`; Bilder: rohe JPEG/PNG/WebP-Bytes, kein Multipart. '
        'Versions-UUIDs kommen aus dem zuletzt angezeigten autorisierten GET; `If-Match` wird stark zitiert. '
        'Eine Version ist keine Berechtigung. Unzugängliche Ressourcen werden mit 404 verborgen.', '',
        'Fehler: `application/problem+json` mit `type`, `title`, `status` und optional `detail`, `instance`, `code`; '
        'Feldvalidierung ergänzt `errors`. Clients werten HTTP-Status und vorhandenes `code` aus, nicht übersetzbare Texte. '
        'Auch unbekannte Fehler-Erweiterungen müssen toleriert werden. 204 hat keinen Antwortbody.', '',
        'Beispiel Konflikt: `{"type":"about:blank","title":"Resource changed",'
        '"status":409,"code":"concurrency_conflict"}`. Der konkrete type/title-Text kann abweichen.', '',
        'Die Rezeptliste ist paginiert. Andere derzeit vollständige Listen werden unten ausdrücklich als Prototypgrenze ausgewiesen; '
        'für unbeschränkt große Bestände besteht keine Vollständigkeits-/Performancezusage. '
        'Die Einladungswarteschlange liefert fünf Einträge; das ist keine frei navigierbare Pagination.', '',
        '## Prüfbarkeit', '',
        'Je HTTP-Operation stehen Status- und Antwortinhaltprüfungen in [api_contract_smoke.py](../../../tests/api_contract_smoke.py), '
        'Beispielanfragen in [requests.http](../../api/requests.http). Der Test meldet fehlende Operationen als Fehler. '
        'Der externe Import wird lokal deterministisch mit 503 `ai_not_configured` geprüft, ohne kostenpflichtigen Anbieter. '
        'Start, Prüfbefehle und offene Zusagen: [README](../../../README.md#api-abgabe-und-prüfbarkeit).', '',
        'Die drei Fälle betreffen Rezept-PUT: [verlorene Antwort](../../api/issues/retry.md), '
        '[konkurrierende Clients](../../api/issues/concurrency.md), [neues optionales Antwortfeld](../../api/issues/optional-field.md). '
        'Veröffentlichte Issue-Links stehen im [Veröffentlichungsnachweis](../../api/publication.json).', '',
        '## Endpunkte', '',
        'Die bestehende [Zuordnung zu Stories und Wireframes](../../api/history/API-Entwurf-2026-12-10.md) bleibt im gesicherten Entwurf nachvollziehbar. '
        'Die folgenden Einträge umfassen zusätzlich Konten- und Verwaltungsoperationen. Maßgeblich für Schemas und Pflichtfelder ist OpenAPI.', '']
http = ['# HTTP-Client-Beispiele (IntelliJ HTTP Client / VS Code REST Client)',
        '# Nur gegen die eigene lokale Compose-Prüfumgebung ausführen.',
        '# IDs/Versionen/Einladungstoken aus vorangehenden Antworten übernehmen; neue operationId pro neuer Aktion.',
        '# Cookie nach Login im Client-Cookie-Jar verwenden oder sessionCookie explizit setzen.',
        '# Jeder Block ist eine einzelne Beispielanfrage, kein blind sequenziell auszuführendes Skript.',
        '@baseUrl = http://localhost:5080', '@password = REPLACE_WITH_YOUR_BOOTSTRAP_PASSWORD',
        '@newPassword = REPLACE_WITH_A_NEW_PASSWORD', '@sessionCookie = REPLACE_WITH_LOGIN_COOKIE',
        '@cookbookId = 11111111-1111-4111-8111-111111111111',
        '@id = 22222222-2222-4222-8222-222222222222',
        '@listId = 33333333-3333-4333-8333-333333333333',
        '@userId = 44444444-4444-4444-8444-444444444444',
        '@itemId = 55555555-5555-4555-8555-555555555555',
        '@version = 66666666-6666-4666-8666-666666666666',
        '@itemVersion = 77777777-7777-4777-8777-777777777777',
        '@operationId = 88888888-8888-4888-8888-888888888888',
        '@reservationToken = 99999999-9999-4999-8999-999999999999',
        '@deletionOperationId = aaaaaaaa-aaaa-4aaa-8aaa-aaaaaaaaaaaa',
        '@invitationToken = REPLACE_WITH_INVITATION_FRAGMENT_TOKEN', '']
matrix=['# Endpunktnachweise', '', 'Generiert aus `openapi.yaml`; alle Zeilen werden von `tests/api_contract_smoke.py` '
        'gegen echte HTTP-Antworten geprüft. 204: leerer Body; JSON: Schema plus fachliche Assertions; Bilder: erwartete Bytes. '
        'Der Coverage-Abgleich verlangt jede der untenstehenden Operationen.', '',
        '| Operation | Beispielblock in requests.http | Automatisierter Nachweis |', '|---|---|---|']
for path, methods in contract['paths'].items():
    for method, op in methods.items():
        key=op['operationId']
        success=', '.join(c for c in op['responses'] if c.startswith('2'))
        failures='; '.join(f'{c}: {r["description"]}' for c,r in sorted(op['responses'].items()) if not c.startswith('2'))
        wiki.extend([f'### `{method.upper()} {path}`', '', f'**Erfolg:** {success}.', '',
                     f'**Wichtigste Fehler:** {failures}', '', op['description'], '',
                     f'**Beispiel/Test:** Block `{key}` in requests.http; api_contract_smoke.py.', ''])
        matrix.append(f'| `{method.upper()} {path}` | `{key}` | '+
                      ('503 + `code=ai_not_configured` (lokaler Anbieter-Ausfall)' if path=='/api/recipes/import' else 'Erfolgscode + Antwortinhalt')+' |')
        url=re.sub(r'\{([^}]+)\}',r'{{\1}}',path)
        if method=='get' and path=='/api/cookbooks/{cookbookId}/recipes':url+='?page=1&pageSize=20&search=Pasta'
        http.extend([f'### {key}', f'# Erfolg: {success}; weitere Antworten siehe openapi.yaml', f'{method.upper()} {{{{baseUrl}}}}{url}'])
        if op.get('security'):http.append('Cookie: Recipoke.Session={{sessionCookie}}')
        for param in op.get('parameters',[]):
            if param['in']=='header':
                value={'X-RecipeAtlas':'1','If-Match':'"{{itemVersion}}"' if '/items/' in path else '"{{version}}"','X-Operation-Id':'{{operationId}}'}.get(param['name'],'REPLACE')
                http.append(f'{param["name"]}: {value}')
        content=op.get('requestBody',{}).get('content',{})
        if 'application/json' in content:
            http.extend(['Content-Type: application/json', '', json.dumps(content['application/json']['example'],indent=2,ensure_ascii=False)])
        elif content:
            http.extend(['Content-Type: image/png', '', '< ./example.png'])
        http.extend(['',''])
wiki.extend(['## Realtime und frühere Pfade', '',
             '`/api/shopping-events` ist ein SignalR-Hub mit Transportaushandlung, keine zusätzliche CRUD-Operation. '
             'HTTP führt Änderungen aus; `Changed`/`AccessLost` invalidieren autorisiert. Keine Ereignis-Zustellgarantie; '
             'erneutes GET gleicht Verlust aus. Beispiel und automatisierter Protokolltest: `tests/shopping_events.mjs`. '
             'Stillgelegte ungebundene `/api/recipes/{id}`-Pfade bleiben 404 und werden nicht wiederverwendet.', ''])
outputs={'docs/projekt/wiki/API-Entwurf.md':'\n'.join(wiki),
         'docs/api/requests.http':'\n'.join(http).rstrip()+'\n', 'docs/api/endpoint-checks.md':'\n'.join(matrix)+'\n'}
for path, text in outputs.items():
    target=ROOT/path
    if args.check:
        if not target.exists() or target.read_text(encoding='utf-8') != text:
            raise SystemExit(f'Stale generated documentation: {path}')
    else:
        target.write_text(text,encoding='utf-8')
print('API documentation/examples match YAML.' if args.check else 'Rendered Wiki snapshot, request examples and endpoint checks.')
