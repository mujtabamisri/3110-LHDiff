import unittest
from pathlib import Path
from evaluate import evaluate
from src.report import export
import tempfile,json

class EvaluationTests(unittest.TestCase):
    def test_new_dataset(self):
        summary,rows=evaluate(Path('dataset'))
        self.assertEqual(summary['pairs'],25)
        self.assertEqual(summary['total'],133)
        self.assertEqual(summary['correct']+summary['incorrect'],133)
    def test_deleted_export(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/'out.json'
            export([{'old':1,'new':[],'type':'deleted','score':0}],str(p))
            self.assertEqual(json.loads(p.read_text())[0]['new'],[-1])
