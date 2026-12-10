"""Exercise every documented HTTP operation with status AND response assertions.

Default: disposable local API/SQLite. --base-url: dedicated local Compose instance
with an already bootstrapped administrator; password only via environment.
No external import provider is called. No real account data is used.
"""
import argparse
import base64
from contextlib import contextmanager
import http.cookiejar
import json
import os
from pathlib import Path
import re
import secrets
import socket
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from api_contract import load_contract, ROOT
from jsonschema import Draft202012Validator

PNG = base64.b64decode('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+aWZkAAAAASUVORK5CYII=')
new_id = lambda: str(uuid.uuid4())
client = lambda: urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))


@contextmanager
def server(args, password):
    if args.base_url:
        url = urllib.parse.urlsplit(args.base_url)
        if url.scheme != 'http' or url.hostname not in ('127.0.0.1', 'localhost'):
            raise ValueError('Only a dedicated local HTTP test instance is allowed.')
        yield args.base_url.rstrip('/')
        return
    dll = Path(os.environ.get('RECIPOKE_DLL', ROOT/'backend/RecipeAtlas.Api/bin/Debug/net10.0/Recipoke.Api.dll'))
    dotnet = os.environ.get('RECIPOKE_DOTNET', 'dotnet')
    with tempfile.TemporaryDirectory(prefix='recipoke-contract-') as directory:
        with socket.socket() as sock:
            sock.bind(('127.0.0.1', 0))
            base = f'http://127.0.0.1:{sock.getsockname()[1]}'
        env = dict(os.environ, ASPNETCORE_ENVIRONMENT='Development', ASPNETCORE_URLS=base,
                   DataDirectory=directory, Accounts__PublicAppUrl=base, RecipeText__ApiKey='')
        setup = subprocess.run([dotnet, str(dll), '--bootstrap-admin'], cwd=ROOT, env=env,
                               input=f'{args.username}\nCourse administrator\n{password}\n',
                               text=True, capture_output=True)
        if setup.returncode:
            raise RuntimeError('Disposable administrator bootstrap failed.')
        with (Path(directory)/'server.log').open('w', encoding='utf-8') as log:
            process = subprocess.Popen([dotnet, str(dll)], cwd=ROOT, env=env, stdout=log, stderr=subprocess.STDOUT)
            try:
                for _ in range(150):
                    if process.poll() is not None:
                        raise RuntimeError('Disposable API exited during startup.')
                    try:
                        with urllib.request.urlopen(base+'/health', timeout=1):
                            break
                    except OSError:
                        time.sleep(.1)
                else:
                    raise RuntimeError('Disposable API startup deadline exceeded.')
                yield base
            finally:
                process.terminate()
                process.wait(timeout=15)


def run(base, username, password):
    contract = load_contract()
    operations = {(method.upper(), path): operation for path, methods in contract['paths'].items()
                  for method, operation in methods.items()}
    covered = set()
    checks = 0

    def call(actor, method, path, status, body=None, headers=None):
        nonlocal checks
        route = urllib.parse.urlsplit(path).path
        matches = [(key, op) for key, op in operations.items() if key[0] == method and
                   re.fullmatch(re.sub(r'\{[^}]+\}', '[^/]+', key[1]), route)]
        assert len(matches) == 1, (method, route, 'Undocumented/ambiguous route')
        key, operation = matches[0]
        request_headers = {'X-RecipeAtlas': '1', **(headers or {})}
        if isinstance(body, dict):
            body = json.dumps(body).encode()
            request_headers['Content-Type'] = 'application/json'
        elif isinstance(body, bytes):
            request_headers['Content-Type'] = 'image/png'
        request = urllib.request.Request(base+path, data=body, headers=request_headers, method=method)
        try:
            response = actor.open(request, timeout=30)
        except urllib.error.HTTPError as error:
            response = error
        with response:
            raw = response.read()
            assert response.status == status, (method, path, response.status, status, raw[:200])
            assert str(status) in operation['responses'], (key, status, 'Undocumented status')
            if status == 204:
                assert raw == b'', (key, '204 must have no body')
                data = None
            elif 'json' in response.headers.get('Content-Type', ''):
                data = json.loads(raw)
                media = 'application/problem+json' if status >= 400 else 'application/json'
                assert media in response.headers.get('Content-Type', ''), (key, media)
                schema = operation['responses'][str(status)]['content'][media]['schema']
                Draft202012Validator({**schema, 'components': contract['components']}).validate(data)
                if status >= 400:
                    assert data['status'] == status and isinstance(data['title'], str) and data['title']
                else:
                    assert isinstance(data, (dict, list))
            else:
                assert status == 200 and raw == PNG, (key, 'Binary response differs')
                data = raw
            if path.startswith('/api/'):
                assert 'no-store' in response.headers.get('Cache-Control', '')
            # Every operation needs a success body check, except external import:
            # its deterministic missing-provider error is the documented local case.
            if status < 300 or key == ('POST', '/api/recipes/import') and status == 503:
                covered.add(key)
            checks += 1
            return data

    public, admin = client(), client()
    assert call(public, 'GET', '/health', 200)['status'] == 'ok'
    call(admin, 'POST', '/api/auth/login', 204, {'username': username, 'password': password})
    me = call(admin, 'GET', '/api/auth/me', 200)
    assert me['username'] == username and me['isAdministrator']
    suffix = secrets.token_hex(4)

    def invitation():
        result = call(admin, 'POST', '/api/admin/invitations', 200)
        token = urllib.parse.parse_qs(urllib.parse.urlsplit(result['link']).fragment)['token'][0]
        return result['invitation']['id'], token

    def register(name):
        name += suffix
        _, token = invitation()
        assert call(public, 'POST', '/api/invitations/validate', 200, {'token': token})['status'] == 'Pending'
        call(public, 'POST', '/api/invitations/redeem', 204,
             {'token': token, 'username': name, 'displayName': name, 'email': name+'@example.test', 'password': password})
        actor = client()
        call(actor, 'POST', '/api/auth/login', 204, {'username': name, 'password': password})
        return actor, call(actor, 'GET', '/api/auth/me', 200)

    member, member_me = register('member')
    other, other_me = register('other')
    assert len(call(admin, 'GET', '/api/admin/accounts', 200)) >= 3
    assert isinstance(call(admin, 'GET', '/api/admin/invitations', 200), list)
    revoke_id, _ = invitation()
    call(admin, 'DELETE', '/api/admin/invitations/'+revoke_id, 204)
    call(admin, 'PUT', '/api/admin/accounts/'+other_me['id']+'/status', 204, {'isActive': False})
    call(other, 'GET', '/api/auth/me', 401)
    call(admin, 'PUT', '/api/admin/accounts/'+other_me['id']+'/status', 204, {'isActive': True})
    call(other, 'POST', '/api/auth/login', 204, {'username': other_me['username'], 'password': password})
    assert call(admin, 'PUT', '/api/account/profile', 200,
                {'displayName': 'Course admin', 'email': 'admin'+suffix+'@example.test'})['displayName'] == 'Course admin'
    avatar = call(admin, 'PUT', '/api/account/avatar', 200, PNG)['avatarUrl']
    assert call(admin, 'GET', avatar, 200) == PNG
    call(admin, 'DELETE', '/api/account/avatar', 204)
    assert call(admin, 'GET', '/api/auth/me', 200)['avatarUrl'] is None
    assert any(unit['code'] == 'g' for unit in call(admin, 'GET', '/api/units', 200))

    book = call(admin, 'POST', '/api/cookbooks', 201, {'name': 'Contract '+suffix, 'members': []})
    bp = '/api/cookbooks/'+book['id']
    assert any(b['id'] == book['id'] for b in call(admin, 'GET', '/api/cookbooks', 200))
    bv = lambda: call(admin, 'GET', bp, 200)['version']
    assert call(admin, 'PUT', bp, 200, {'name': 'Reviewed book', 'expectedVersion': bv()})['name'] == 'Reviewed book'
    call(admin, 'PUT', bp+'/image', 200, PNG, {'If-Match': '"'+bv()+'"'})
    assert call(admin, 'GET', bp+'/image', 200) == PNG
    call(admin, 'DELETE', bp+'/image', 200, headers={'If-Match': '"'+bv()+'"'})
    assert call(admin, 'GET', bp, 200)['imageUrl'] is None

    def join_book(actor, account):
        call(admin, 'POST', bp+'/members', 200, {'username': account['username'], 'role': 'Editor', 'expectedVersion': bv()})
        pending = next(i for i in call(actor, 'GET', '/api/cookbook-invitations', 200) if i['cookbookId'] == book['id'])
        call(actor, 'POST', '/api/cookbook-invitations/'+pending['id'], 204,
             {'accept': True, 'expectedVersion': pending['cookbookVersion']})

    join_book(member, member_me)
    assert any(m['userId'] == member_me['id'] for m in call(admin, 'GET', bp+'/members', 200)['members'])
    call(admin, 'PUT', bp+'/members/'+member_me['id'], 200, {'role': 'Viewer', 'expectedVersion': bv()})
    call(admin, 'PUT', bp+'/members/'+member_me['id'], 200, {'role': 'Editor', 'expectedVersion': bv()})
    call(admin, 'POST', bp+'/members', 200, {'username': other_me['username'], 'role': 'Viewer', 'expectedVersion': bv()})
    call(admin, 'DELETE', bp+'/invitations/'+other_me['id'], 200, headers={'If-Match': '"'+bv()+'"'})

    payload = json.loads((ROOT/'sample-recipe.json').read_text(encoding='utf-8'))
    recipe = call(admin, 'POST', bp+'/recipes', 201, payload)
    rp = bp+'/recipes/'+recipe['id']
    assert recipe['title'] == payload['title']
    page = call(admin, 'GET', bp+'/recipes?page=1&pageSize=1', 200)
    assert page['total'] == 1 and page['pageSize'] == 1 and page['items'][0]['id'] == recipe['id']
    assert call(admin, 'GET', bp+'/recipes?page=2&pageSize=1', 200)['items'] == []
    # Case 1: the successful response is not available to the caller; same request again.
    command = {**payload, 'title': 'First accepted change', 'expectedVersion': recipe['version']}
    first = call(admin, 'PUT', rp, 200, command)
    lost_retry = call(admin, 'PUT', rp, 409, command)
    assert lost_retry['code'] == 'concurrency_conflict'
    after = call(admin, 'GET', rp, 200)
    assert after['version'] == first['version'] and after['title'] == command['title']
    # Case 2: two clients use the same read version. Separate sessions and bodies.
    version = after['version']
    winner = call(admin, 'PUT', rp, 200, {**payload, 'title': 'Winner', 'expectedVersion': version})
    assert call(member, 'PUT', rp, 409, {**payload, 'title': 'Loser', 'expectedVersion': version})['code'] == 'concurrency_conflict'
    assert call(member, 'GET', rp, 200)['title'] == 'Winner'
    # Case 3: emulate an old reader's known-field projection, not a historical app binary.
    old_fields = ('id', 'title', 'description', 'sourceUrl', 'servings', 'ingredients',
                  'steps', 'imageUrl', 'createdAtUtc', 'updatedAtUtc', 'version')
    wire = json.dumps({**winner, 'preparationHint': 'New optional response field'})
    old_read = {key: json.loads(wire)[key] for key in old_fields}
    assert old_read == winner and call(admin, 'GET', rp, 200)['version'] == winner['version']
    rv = lambda: call(admin, 'GET', rp, 200)['version']
    call(admin, 'PUT', rp+'/image', 200, PNG, {'If-Match': '"'+rv()+'"'})
    assert call(member, 'GET', rp+'/image', 200) == PNG
    call(admin, 'DELETE', rp+'/image', 200, headers={'If-Match': '"'+rv()+'"'})
    assert call(admin, 'GET', rp, 200)['imageUrl'] is None
    call(admin, 'DELETE', rp, 204, headers={'If-Match': '"'+rv()+'"'})
    call(admin, 'GET', rp, 404)
    assert call(admin, 'POST', '/api/recipes/import', 503, {'text': 'Eggs\n2 eggs\nCook.'})['code'] == 'ai_not_configured'
    call(admin, 'DELETE', bp+'/members/'+member_me['id'], 200, headers={'If-Match': '"'+bv()+'"'})
    join_book(member, member_me)
    call(member, 'POST', bp+'/leave', 204, {'expectedVersion': bv()})
    call(admin, 'DELETE', bp, 204, headers={'If-Match': '"'+bv()+'"'})

    lid = new_id()
    lp = '/api/shopping-lists/'+lid
    create = {'listId': lid, 'name': 'Contract list', 'operationId': new_id()}
    made = call(admin, 'POST', '/api/shopping-lists', 200, create)
    assert call(admin, 'POST', '/api/shopping-lists', 200, create) == made
    assert any(l['id'] == lid for l in call(admin, 'GET', '/api/shopping-lists', 200))
    lv = lambda: call(admin, 'GET', lp, 200)['version']
    call(admin, 'PUT', lp, 200, {'name': 'Reviewed list', 'expectedVersion': lv(), 'operationId': new_id()})

    def invite_list(actor, account, accept):
        call(admin, 'POST', lp+'/invitations', 200,
             {'username': account['username'], 'expectedVersion': lv(), 'operationId': new_id()})
        pending = next(i for i in call(actor, 'GET', '/api/shopping-list-invitations', 200) if i['listId'] == lid)
        if accept:
            call(actor, 'POST', lp+'/invitations/'+pending['id']+'/respond', 200,
                 {'accept': True, 'expectedVersion': pending['listVersion'], 'operationId': new_id()})
        else:
            call(admin, 'DELETE', lp+'/invitations/'+pending['id'], 200,
                 headers={'If-Match': '"'+lv()+'"', 'X-Operation-Id': new_id()})

    invite_list(member, member_me, True)
    invite_list(other, other_me, False)
    iid = new_id()
    ip = lp+'/items/'+iid
    item = call(admin, 'POST', lp+'/items', 200, {'id': iid, 'text': '2 apples', 'operationId': new_id()})['item']
    token = new_id()
    assert call(member, 'POST', ip+'/reservation', 200, {'token': token, 'expectedVersion': item['version']})['token'] == token
    call(member, 'DELETE', ip+'/reservation', 204, {'token': token})
    token = new_id()
    call(member, 'POST', ip+'/reservation', 200, {'token': token, 'expectedVersion': item['version']})
    item = call(member, 'PUT', ip, 200,
                {'text': '3 apples', 'expectedVersion': item['version'], 'token': token, 'operationId': new_id()})['item']
    assert item['text'] == '3 apples'
    item = call(admin, 'PUT', ip+'/purchased', 200,
                {'purchased': True, 'expectedVersion': item['version'], 'operationId': new_id()})['item']
    assert item['purchased'] is True
    deletion = new_id()
    call(admin, 'DELETE', ip, 200, headers={'If-Match': '"'+item['version']+'"', 'X-Operation-Id': deletion})
    assert call(admin, 'POST', ip+'/restore', 200,
                {'deletionOperationId': deletion, 'operationId': new_id()})['item']['text'] == '3 apples'
    call(admin, 'DELETE', lp+'/members/'+member_me['id'], 200,
         headers={'If-Match': '"'+lv()+'"', 'X-Operation-Id': new_id()})
    invite_list(member, member_me, True)
    call(member, 'POST', lp+'/leave', 200, {'expectedVersion': lv(), 'operationId': new_id()})
    invite_list(member, member_me, True)
    call(admin, 'POST', lp+'/transfer', 200,
         {'newOwnerUserId': member_me['id'], 'expectedVersion': lv(), 'operationId': new_id()})
    assert call(member, 'GET', lp, 200)['role'] == 'Owner'
    call(member, 'DELETE', lp, 204, headers={'If-Match': '"'+lv()+'"', 'X-Operation-Id': new_id()})
    call(admin, 'GET', lp, 404)
    call(admin, 'POST', '/api/auth/password', 204, {'currentPassword': password, 'newPassword': password+'-new'})
    call(admin, 'POST', '/api/auth/logout', 204)
    call(admin, 'GET', '/api/auth/me', 401)
    missing = set(operations) - covered
    assert not missing, f'Operations without status/body checks: {sorted(missing)}'
    print(f'Passed {checks} HTTP status/body checks across all {len(covered)} documented operations; '
          'retry/conflict/optional-field fixture passed. Import: deterministic 503, no live provider.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base-url')
    parser.add_argument('--username', default='course-admin')
    args = parser.parse_args()
    password = os.environ['RECIPOKE_TEST_PASSWORD'] if args.base_url else secrets.token_urlsafe(24)
    with server(args, password) as base:
        run(base, args.username, password)
