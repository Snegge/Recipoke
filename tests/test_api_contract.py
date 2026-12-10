"""Guard contract validation and the non-destructive runtime comparison."""
import copy
from pathlib import Path
import sys
import unittest
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from api_contract import load_contract, compare_runtime
from openapi_spec_validator import validate


class ContractChecks(unittest.TestCase):
    def setUp(self):
        self.contract = load_contract()

    def test_runtime_shape_change_is_rejected(self):
        runtime = copy.deepcopy(self.contract)
        runtime['components']['schemas']['RecipeResponse']['properties']['title']['type'] = 'integer'
        with self.assertRaisesRegex(ValueError, 'runtime value differs'):
            compare_runtime(runtime, self.contract)

    def test_new_runtime_endpoint_requires_contract_update(self):
        runtime = copy.deepcopy(self.contract)
        runtime['paths']['/unexpected'] = runtime['paths']['/health']
        with self.assertRaisesRegex(ValueError, 'Operation drift'):
            compare_runtime(runtime, self.contract)

    def test_broken_reference_is_rejected(self):
        broken = copy.deepcopy(self.contract)
        broken['paths']['/health']['get']['responses']['200']['content']['application/json']['schema'] = {'$ref':'#/components/schemas/Missing'}
        with self.assertRaises(Exception):
            validate(broken)

    def test_runtime_comparison_preserves_authored_descriptions(self):
        runtime = copy.deepcopy(self.contract)
        del runtime['paths']['/health']['get']['description']
        before = copy.deepcopy(self.contract)
        compare_runtime(runtime, self.contract)
        self.assertEqual(self.contract, before)


if __name__ == '__main__':
    unittest.main()
