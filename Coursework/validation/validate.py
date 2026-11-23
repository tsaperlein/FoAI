"""Local preflight and evidence bundle; never a semantic correctness certificate."""
from __future__ import annotations

import argparse
import ast
import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
WEEKS = [
    'Mathematical preliminaries', 'Linear Regression', 'Linear Classification',
    'Neural Networks', 'Backpropagation',
]
PARTS = {1: 'abcd', 2: 'abcd', 3: 'abc', 4: 'ab', 5: 'abc', 6: 'abcd', 7: 'abc'}


def uncomment(text: str) -> str:
    """Preserve line positions while removing ordinary TeX comments (not verbatim)."""
    return '\n'.join(re.split(r'(?<!\\)%', line, maxsplit=1)[0]
                     for line in text.split('\n'))


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def inspect_report(report: Path) -> tuple[list[dict], dict[str, str]]:
    """Inspect the repository's literal input/answer/plotfile template, without TeX execution."""
    findings: list[dict] = []
    sources: dict[str, str] = {}
    visited: set[Path] = set()
    root = report.parent.resolve()

    def add(status: str, location: str, message: str) -> None:
        findings.append(dict(status=status, location=location, message=message))

    def read(path: Path, stack: tuple[Path, ...] = ()) -> str:
        path = path.resolve()
        if not path.is_relative_to(root):
            add('unverified', str(path), 'Include outside report directory: inspect manually.')
            return ''
        if path in stack:
            add('error', str(path), 'Cyclic TeX input.')
            return ''
        if not path.is_file():
            add('error', str(path), 'Missing report source.')
            return ''
        if path in visited:
            add('error', str(path), 'Source included more than once.')
        visited.add(path)
        raw = path.read_bytes().decode('utf-8')
        sources[str(path)] = raw
        text = uncomment(raw)
        if path == report.resolve():
            # Exclude macro definitions from placeholder/figure/answer detection.
            if r'\begin{document}' not in text:
                add('unverified', str(path), 'No document environment; expected template unsupported.')
            text = text.split(r'\begin{document}', 1)[-1]
        for match in re.finditer(r'\\(?:input|include)\s*\{([^{}]+)\}', text):
            target = root / match[1]
            if not target.suffix:
                target = target.with_suffix('.tex')
            read(target, (*stack, path))
        for match in re.finditer(r'\\placeholder\s*\{|\b(?:TODO|TBD)\b', text):
            add('incomplete', str(path), 'Unfinished answer/placeholder: ' + text[match.start():match.start()+90].split('\n')[0])
        for match in re.finditer(r'\\(?:plotfile|includegraphics)(?:\[[^\]]*\])?\s*\{([^{}]+)\}', text):
            target = root / match[1]
            if not target.is_file():
                add('error', str(path), f'Missing figure or unsupported nonliteral path: {match[1]}')
        return text

    read(report)
    for q in range(1, 9):
        path = (root / 'questions' / f'q{q}.tex').resolve()
        if str(path) not in sources:
            add('incomplete', f'Q{q}', 'Expected question file not included; reorganised reports require manual mapping.')
            continue
        text = uncomment(sources[str(path)])
        answers = re.findall(r'\\begin\{answer\}\s*\{([^{}]+)\}(.*?)\\end\{answer\}', text, re.S)
        if q in PARTS:
            for part in PARTS[q]:
                bodies = [body for letter, body in answers if letter == part]
                if not bodies:
                    add('incomplete', f'Q{q}({part})', 'Missing answer environment.')
                elif len(bodies) != 1:
                    add('error', f'Q{q}({part})', 'Duplicate answer environments.')
                elif not bodies[0].strip():
                    add('incomplete', f'Q{q}({part})', 'Empty answer.')
                else:
                    add('unverified', f'Q{q}({part})', 'Answer present; claims require the REVIEW.md evidence review.')
            for letter, _ in answers:
                if letter not in PARTS[q]:
                    add('error', f'Q{q}({letter})', 'Unexpected answer label.')
        else:
            add('unverified', 'Q8', 'Manually assess question, motivation, design, evidence, conclusion and originality.')
    add('unverified', 'Submission', 'PDF page budgets, visual quality, code submission and factual correctness require review.')
    return findings, sources


def seed_checks(coursework: Path) -> list[dict]:
    """Check literal direct fit calls only; never execute coursework or touch test data."""
    results: list[dict] = []
    scripts = [('exercise2.py', {0, 1})]
    if (coursework / 'exercise2d.py').is_file():
        scripts = [('exercise2.py', {0}), ('exercise2d.py', {1})]
    for filename, training_seeds in scripts:
        path = coursework / filename
        if not path.exists():
            results.append(dict(status='unverified', location=str(path), message='No script available for seed check.'))
            continue
        tree = ast.parse(path.read_text(encoding='utf-8'))
        for name, wanted in [('split', {0}), ('train', training_seeds)]:
            expected = ' or '.join(map(str, sorted(wanted)))
            calls = [n for n in ast.walk(tree) if isinstance(n, ast.Call)
                     and isinstance(n.func, ast.Attribute) and isinstance(n.func.value, ast.Name)
                     and n.func.value.id == 'fit' and n.func.attr == name]
            if not calls:
                results.append(dict(status='unverified', location=str(path), message=f'No direct fit.{name} call; inspect manually.'))
            observed_seeds = set()
            unresolved_seed = False
            for call in calls:
                keywords = {k.arg: k.value for k in call.keywords}
                observed = None
                fit_path = coursework / 'fit.py'
                ambiguous = any(isinstance(arg, ast.Starred) for arg in call.args) or None in keywords
                if fit_path.exists() and not ambiguous:
                    module = ast.parse(fit_path.read_text(encoding='utf-8'))
                    fn = next((n for n in module.body if isinstance(n, ast.FunctionDef) and n.name == name), None)
                    if fn:
                        positional = [a.arg for a in fn.args.posonlyargs + fn.args.args]
                        bound = dict(zip(positional, call.args))
                        duplicate = any(key in bound for key in keywords)
                        bound.update(keywords)
                        defaults = dict(zip(positional[len(positional)-len(fn.args.defaults):], fn.args.defaults))
                        defaults.update(zip([a.arg for a in fn.args.kwonlyargs], fn.args.kw_defaults))
                        value = bound.get('seed', defaults.get('seed'))
                        if not duplicate and isinstance(value, ast.Constant):
                            observed = value.value
                if observed is None:
                    unresolved_seed = True
                else:
                    observed_seeds.add(observed)
                status = 'unverified' if observed is None else ('checked' if observed in wanted else 'error')
                results.append(dict(status=status, location=f'{path}:{call.lineno}', message=(
                    f'Q2 seed protocol: fit.{name} seed={observed!r}; expected {expected}. '
                    'Only train initialisation changes in Q2(d); keep the original split. '
                    'Static direct-call check only; runtime behaviour remains unverified.')))
            if len(wanted) > 1 and calls and not unresolved_seed:
                for missing in sorted(wanted - observed_seeds):
                    results.append(dict(status='error', location=str(path), message=(
                        f'Q2 seed protocol: no direct fit.train call with seed={missing}.')))
    return results


def extract_pdf(path: Path) -> list[str]:
    try:
        from pypdf import PdfReader
    except ImportError as exc:
        raise RuntimeError('PDF extraction requires an existing Python environment with pypdf; nothing was installed.') from exc
    pages = [page.extract_text() or '' for page in PdfReader(path).pages]
    if not pages or any(not text.strip() for text in pages):
        raise RuntimeError(f'Empty/unextractable PDF pages in {path}; visual review or OCR is required.')
    return pages


def bundle(report: Path, output: Path) -> int:
    required = [ROOT / 'Coursework/coursework.pdf'] + [
        ROOT / f'Week_{i:02d}/Notes/Week_{i:02d} - {title}.pdf'
        for i, title in enumerate(WEEKS, 1)
    ]
    # Read everything before writing so missing dependencies do not produce a partial bundle.
    documents = [dict(path=str(p), sha256=digest(p), pages=extract_pdf(p)) for p in required]
    findings, sources = inspect_report(report)
    findings.extend(seed_checks(ROOT / 'Coursework'))
    evidence_files = [ROOT / 'Coursework/fit.py', *sorted((ROOT / 'Coursework').glob('exercise*.py'))]
    evidence = [dict(path=str(p), sha256=digest(p), text=p.read_text(encoding='utf-8'))
                for p in evidence_files if p.is_file()]
    # Include figures as text evidence, explicitly without claiming visual verification.
    figures = []
    for path in sorted((report.parent / 'figures').glob('*.pdf')):
        figure = dict(path=str(path), sha256=digest(path))
        try:
            figure['pages'] = extract_pdf(path)
            figure['status'] = 'text_extracted_visual_review_required'
        except Exception as exc:
            # Image-only and malformed figures must not hide the rest of the review.
            figure.update(pages=[], status='unverified', extraction_error=str(exc))
            findings.append(dict(status='unverified', location=str(path),
                                 message='Figure text unavailable; inspect original PDF visually.'))
        figures.append(figure)
    payload = dict(schema_version=1, verdict='REVIEW_REQUIRED', findings=findings,
                   sources=[dict(path=p, sha256=hashlib.sha256(t.encode()).hexdigest(), text=t)
                            for p, t in sources.items()], documents=documents,
                   code_evidence=evidence, figure_text=figures)
    output.mkdir(parents=True, exist_ok=True)
    (output / 'evidence.json').write_text(json.dumps(payload, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    lines = ['# Automated preflight', '', '**REVIEW REQUIRED — this does not certify correctness.**', '',
             'Source text, PDF pages and hashes are in evidence.json. PDF page numbers are one-based.', '',
             'No training, test-set evaluation, PDF compilation, network requests or source edits were performed.', '']
    for f in findings:
        lines.append(f"- **{f['status']}** `{f['location']}`: {f['message']}")
    lines += ['', 'Next: follow ../REVIEW.md and ../requirements.json; record every substantive claim',
              'and produce a cited review with corrections and taught-material suggestions.',
              'Use ../concepts.md for curated teaching links. Inspect original PDF pages when maths extraction is ambiguous.',
              'Regenerate after edits; hashes bind this snapshot, not future versions.', '']
    (output / 'preflight.md').write_text('\n'.join(lines), encoding='utf-8')
    print(f'Wrote {output / "preflight.md"} and {output / "evidence.json"}')
    print('REVIEW_REQUIRED: semantic and numerical verification is a separate review stage.')
    return 1 if any(f['status'] in {'error', 'incomplete'} for f in findings) else 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command', choices=['check', 'bundle', 'search'])
    parser.add_argument('--report', type=Path, default=ROOT / 'Coursework/report/report.tex')
    parser.add_argument('--output', type=Path, default=HERE / 'output')
    parser.add_argument('--query', help='Literal case-insensitive PDF text to find in an existing bundle')
    args = parser.parse_args()
    try:
        if args.command == 'bundle':
            return bundle(args.report.resolve(), args.output.resolve())
        if args.command == 'search':
            if not args.query:
                parser.error('search requires --query')
            payload = json.loads((args.output / 'evidence.json').read_text(encoding='utf-8'))
            matches = 0
            for doc in payload['documents']:
                for number, text in enumerate(doc['pages'], 1):
                    for match in re.finditer(re.escape(args.query), text, re.I):
                        print(f"{doc['path']} — PDF page {number}\n{text[max(0, match.start()-160):match.end()+320]}\n")
                        matches += 1
            print(f'{matches} text matches; absence of a match is not absence of a concept.')
            return 0
        findings, _ = inspect_report(args.report.resolve())
        findings.extend(seed_checks(ROOT / 'Coursework'))
        print(json.dumps(dict(verdict='REVIEW_REQUIRED', findings=findings), indent=2))
        return 1 if any(f['status'] in {'error', 'incomplete'} for f in findings) else 0
    except (OSError, ValueError, RuntimeError, SyntaxError) as exc:
        print(f'Validation could not complete: {exc}', file=sys.stderr)
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
