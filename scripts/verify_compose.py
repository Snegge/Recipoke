"""Build/start the classroom Compose app, run HTTP checks, remove only its own test project."""
import os
from pathlib import Path
import secrets
import socket
import subprocess
import sys
import time
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
project = 'recipoke-course-check-' + secrets.token_hex(5)
password = secrets.token_urlsafe(24)
with socket.socket() as sock:
    sock.bind(('127.0.0.1', 0))
    port = sock.getsockname()[1]
env = dict(os.environ, RECIPOKE_CLASSROOM_PORT=str(port), RECIPOKE_TEST_PASSWORD=password)
command = ['docker', 'compose', '-p', project, '-f', 'compose.classroom.yaml']

def compose(*args, **kwargs):
    return subprocess.run([*command, *args], cwd=ROOT, env=env, check=True, **kwargs)

try:
    compose('build')
    compose('run', '--rm', '--no-deps', '-T', 'api', '--bootstrap-admin',
            input=f'course-admin\nCourse administrator\n{password}\n', text=True, capture_output=True)
    compose('up', '-d')
    base = f'http://127.0.0.1:{port}'
    for _ in range(120):
        try:
            with urllib.request.urlopen(base+'/health', timeout=1):
                break
        except OSError:
            time.sleep(.5)
    else:
        raise RuntimeError('Compose health deadline exceeded')
    subprocess.run([sys.executable, 'tests/api_contract_smoke.py', '--base-url', base],
                   cwd=ROOT, env=env, check=True)
    print('Compose build, bootstrap, startup and all documented HTTP operation checks passed.')
finally:
    # Unique project generated above; never touches normal development/production volumes.
    compose('down', '--volumes', '--remove-orphans')
