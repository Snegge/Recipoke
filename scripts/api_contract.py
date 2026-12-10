"""Read and validate the authoritative, hand-maintained API contract."""
from pathlib import Path
import yaml
from openapi_spec_validator import validate

ROOT = Path(__file__).resolve().parents[1]
CONTRACT = ROOT / 'docs/api/openapi.yaml'


def load_contract():
    with CONTRACT.open(encoding='utf-8') as stream:
        document = yaml.safe_load(stream)
    validate(document)
    ids = set()
    for path, methods in document['paths'].items():
        for method, operation in methods.items():
            identifier = operation['operationId']
            if identifier in ids:
                raise ValueError(f'Duplicate operationId: {identifier}')
            ids.add(identifier)
            for rule in ('Berechtigung:', 'Wiederholung:', 'Gleichzeitige Änderung:', 'Pagination:'):
                if rule not in operation.get('description', ''):
                    raise ValueError(f'{method} {path}: missing {rule}')
    return document


def compare_runtime(runtime, contract):
    """Runtime must expose the same operations and its declared shapes/statuses.

    The contract may add validation constraints, examples, explanatory errors and
    error bodies missing from ASP.NET metadata. It must not be overwritten by it.
    Actual response bodies are separately checked by api_contract_smoke.py.
    """
    ignored = {'description', 'summary', 'operationId', 'tags', 'servers', 'info'}

    def contains(actual, declared, location):
        if isinstance(actual, dict):
            if not isinstance(declared, dict):
                raise ValueError(f'{location}: expected mapping')
            for key, value in actual.items():
                if key in ignored:
                    continue
                if key not in declared:
                    raise ValueError(f'{location}/{key}: runtime field missing from contract')
                contains(value, declared[key], f'{location}/{key}')
        elif isinstance(actual, list):
            if actual != declared:
                # Parameters have added explanatory/schema metadata; match by name/in.
                if location.endswith('/parameters'):
                    for parameter in actual:
                        target = next((p for p in declared if (p['name'], p['in']) ==
                                       (parameter['name'], parameter['in'])), None)
                        contains(parameter, target, location + '/' + parameter['name'])
                else:
                    raise ValueError(f'{location}: runtime array differs from contract')
        elif actual != declared:
            raise ValueError(f'{location}: runtime value differs from contract')

    operations = lambda d: {(p, m) for p, methods in d['paths'].items() for m in methods}
    if operations(runtime) != operations(contract):
        raise ValueError(f'Operation drift: {operations(runtime) ^ operations(contract)}')
    contains(runtime, contract, '#')


if __name__ == '__main__':
    document = load_contract()
    print(f'Valid OpenAPI {document["openapi"]}; '
          f'{sum(len(v) for v in document["paths"].values())} described operations; references resolved.')
