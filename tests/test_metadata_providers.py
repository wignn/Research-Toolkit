import importlib.util
import json
import unittest
import urllib.parse
from pathlib import Path
from unittest.mock import patch

SCRIPT = Path(__file__).resolve().parents[1] / 'tools/research_toolkit.py'
spec = importlib.util.spec_from_file_location('research_toolkit', SCRIPT)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class Response:
    def __init__(self, value):
        self.value = value
    def __enter__(self): return self
    def __exit__(self, *args): return False
    def read(self): return json.dumps(self.value).encode()


class ProviderTests(unittest.TestCase):
    def test_crossref_request_url_encodes_doi_slashes(self):
        captured = []
        def open_request(request, timeout):
            captured.append(request.full_url)
            return Response({'message': {'title': ['Verified'], 'DOI': '10.1000/example'}})
        with patch.object(module.urllib.request, 'urlopen', open_request):
            result = module.lookup_crossref('10.1000/example', 3)
        self.assertEqual(result['title'], ['Verified'])
        self.assertIn('10.1000%2Fexample', captured[0])

    def test_openalex_records_are_normalized(self):
        with patch.object(module.urllib.request, 'urlopen', lambda request, timeout: Response({'display_name': 'A title', 'doi': 'https://doi.org/10.1000/x'})):
            result = module.lookup_openalex('10.1000/x', 3)
        self.assertEqual(result['title'], 'A title')
        self.assertEqual(result['doi'], '10.1000/x')


if __name__ == '__main__':
    unittest.main(verbosity=2)
