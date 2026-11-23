"""Regression tests for evidence integrity and false-clean preflight risks."""
import importlib.util
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location('validator', Path(__file__).parents[1] / 'validate.py')
validator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validator)


class ValidationTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.root = Path(self.directory.name)

    def report(self, body):
        path = self.root / 'report.tex'
        path.write_text(r'\newcommand{\placeholder}[1]{#1}' + '\n' +
                        r'\begin{document}' + '\n' + body + '\n' + r'\end{document}')
        return path

    def test_macro_and_commented_placeholders_are_not_answers(self):
        findings, _ = validator.inspect_report(self.report('% \\placeholder{not active}'))
        self.assertFalse(any('Unfinished' in f['message'] for f in findings))
        self.assertTrue(any(f['status'] == 'incomplete' for f in findings))

    def test_empty_and_duplicate_answers_and_missing_figure(self):
        (self.root / 'questions').mkdir()
        (self.root / 'questions/q1.tex').write_text(
            r'\begin{answer}{a} \end{answer}'
            r'\begin{answer}{b}One\end{answer}\begin{answer}{b}Two\end{answer}'
            r'\plotfile{figures/missing.pdf}')
        findings, _ = validator.inspect_report(self.report(r'\input{questions/q1}'))
        messages = [f['message'] for f in findings]
        self.assertIn('Empty answer.', messages)
        self.assertIn('Duplicate answer environments.', messages)
        self.assertTrue(any('Missing figure' in m for m in messages))

    def test_cycles_and_outside_includes_do_not_expand(self):
        findings, _ = validator.inspect_report(self.report(r'\input{report}\input{../private}'))
        self.assertTrue(any('Cyclic' in f['message'] for f in findings))
        self.assertTrue(any('outside' in f['message'] for f in findings))

    def test_changed_split_is_not_initialisation_change(self):
        (self.root / 'fit.py').write_text('def split(x,y,seed=0): pass\ndef train(x,y,seed=0): pass\n')
        (self.root / 'exercise2.py').write_text('fit.split(x,y)\nfit.train(x,y)\n')
        (self.root / 'exercise2d.py').write_text('fit.split(x,y,seed=1)\nfit.train(x,y)\n')
        errors = [f for f in validator.seed_checks(self.root) if f['status'] == 'error']
        self.assertEqual(len(errors), 2)
        (self.root / 'exercise2d.py').write_text('fit.split(x,y)\nfit.train(x,y,seed=1)\n')
        self.assertFalse(any(f['status'] == 'error' for f in validator.seed_checks(self.root)))

    def test_dynamic_seed_stays_unverified(self):
        (self.root / 'exercise2d.py').write_text('fit.split(x,y,seed=SPLIT)\nfit.train(x,y,seed=SEED)')
        findings = validator.seed_checks(self.root)
        self.assertTrue(all(f['status'] == 'unverified' for f in findings))

    def test_consolidated_exercise_requires_both_training_seeds(self):
        (self.root / 'fit.py').write_text('def split(x,y,seed=0): pass\ndef train(x,y,seed=0): pass\n')
        script = self.root / 'exercise2.py'
        setup = 'fit.split(x,y)\nfit.train(x,y)\n'
        script.write_text(setup + 'fit.train(x,y,seed=1)\n')
        findings = validator.seed_checks(self.root)
        self.assertEqual([f['status'] for f in findings], ['checked'] * 3)

        script.write_text(setup + 'fit.train(x,y,seed=0)\n')
        findings = validator.seed_checks(self.root)
        self.assertTrue(any(f['status'] == 'error' and 'seed=1' in f['message'] for f in findings))

    def test_nonempty_prose_never_receives_correctness_pass(self):
        (self.root / 'questions').mkdir()
        (self.root / 'questions/q1.tex').write_text(r'\begin{answer}{a}Clearly false claim.\end{answer}')
        findings, _ = validator.inspect_report(self.report(r'\input{questions/q1}'))
        answer = next(f for f in findings if f['location'] == 'Q1(a)')
        self.assertEqual(answer['status'], 'unverified')

    def test_positional_seed_and_kwargs_are_not_defaulted(self):
        (self.root / 'fit.py').write_text('def split(x,y,n_train,n_val,seed=0): pass\ndef train(x,y,seed=0): pass\n')
        (self.root / 'exercise2d.py').write_text('fit.split(x,y,30,30,1)\nfit.train(x,y,seed=1)')
        findings = validator.seed_checks(self.root)
        self.assertTrue(any(f['status'] == 'error' and 'fit.split' in f['message'] for f in findings))
        (self.root / 'exercise2d.py').write_text('fit.split(x,y,**options)\nfit.train(x,y,seed=1)')
        findings = validator.seed_checks(self.root)
        self.assertTrue(any(f['status'] == 'unverified' and 'fit.split' in f['message'] for f in findings))

    def test_source_snapshot_preserves_crlf_for_hashes(self):
        path = self.root / 'report.tex'
        raw = b'\\begin{document}\r\nText\r\n\\end{document}'
        path.write_bytes(raw)
        _, sources = validator.inspect_report(path)
        self.assertEqual(sources[str(path.resolve())].encode(), raw)

    def test_unextractable_figure_does_not_abort_bundle(self):
        report = self.report('Text')
        (self.root / 'figures').mkdir()
        (self.root / 'figures/image.pdf').write_bytes(b'image only placeholder')
        def extract(path):
            if path.name == 'image.pdf':
                raise RuntimeError('No extractable text')
            return ['Source evidence']
        with patch.object(validator, 'extract_pdf', side_effect=extract), patch.object(validator, 'digest', return_value='hash'):
            result = validator.bundle(report, self.root / 'output')
        self.assertEqual(result, 1)
        import json
        payload = json.loads((self.root / 'output/evidence.json').read_text())
        self.assertEqual(payload['figure_text'][0]['status'], 'unverified')


if __name__ == '__main__':
    unittest.main()
