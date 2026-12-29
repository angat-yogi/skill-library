import importlib.util
import pathlib
import unittest

path = pathlib.Path(__file__).resolve().parents[1] / 'server.py'
spec = importlib.util.spec_from_file_location('diff_server', path)
server = importlib.util.module_from_spec(spec)
spec.loader.exec_module(server)


def snapshot(objects, complete=False):
    return {'objects': objects, 'complete': complete}


def obj(kind, name, config):
    return {'type': kind, 'name': name, 'config': config}


class DiffTests(unittest.TestCase):
    def test_changed_paths_do_not_emit_values(self):
        source = snapshot([obj('SOURCE', 'Example', {'auth': {'password': 'secret-one'}, 'enabled': True})])
        target = snapshot([obj('SOURCE', 'Example', {'auth': {'password': 'secret-two'}, 'enabled': False})])
        result = server.compare_inventories(source, target)
        self.assertEqual(result['changes'][0]['status'], 'different')
        self.assertIn('$["auth"]["password"]', result['changes'][0]['changed_paths'])
        self.assertNotIn('secret-one', str(result))
        self.assertNotIn('secret-two', str(result))

    def test_partial_source_does_not_imply_deletion(self):
        result = server.compare_inventories(snapshot([]), snapshot([obj('ROLE', 'Finance', {})], True))
        self.assertEqual(result['changes'][0]['status'], 'target_only_source_incomplete')

    def test_duplicate_names_are_rejected(self):
        repeated = snapshot([obj('role', 'X', {}), obj('ROLE', 'X', {})])
        with self.assertRaises(ValueError):
            server.compare_inventories(repeated, snapshot([]))

    def test_equal_inventory_has_no_changes_and_arrays_are_ordered(self):
        first = snapshot([obj('ROLE', 'X', {'values': [1, 2]})], True)
        self.assertEqual(server.compare_inventories(first, first)['changes'], [])
        second = snapshot([obj('ROLE', 'X', {'values': [2, 1]})], True)
        self.assertEqual(server.compare_inventories(first, second)['changes'][0]['changed_paths'], ['$["values"]'])

    def test_invalid_contract_rejected(self):
        with self.assertRaises(ValueError):
            server.compare_inventories({'objects': []}, snapshot([]))


if __name__ == '__main__':
    unittest.main()
