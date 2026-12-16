"""Re-evaluate the eight classroom proposals on a temporary copy of the SMS project."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
# Phase, feature unit, largest n-gram, C, classroom FP and FN.
TRIALS = [
    ('quality baseline', 'word', 1, 1, 2, 43),
    ('quality bigrams', 'word', 2, 1, 0, 49),
    ('quality larger C', 'word', 2, 10, 2, 18),
    ('quality characters', 'char_wb', 5, 10, 0, 14),
    ('speed reference', 'char_wb', 5, 10, 0, 14),
    ('speed max 4', 'char_wb', 4, 10, 0, 12),
    ('speed max 3', 'char_wb', 3, 10, 0, 13),
    ('speed max 2', 'char_wb', 2, 10, 2, 17),
]

with tempfile.TemporaryDirectory() as temp:
    project = Path(temp) / 'project'
    shutil.copytree(ROOT / 'project', project)
    candidate = project / 'candidate.json'
    config = json.loads(candidate.read_text())
    print('Trial                   measured FP/FN   class FP/FN   predict ms', flush=True)
    for name, analyzer, largest, c, fp, fn in TRIALS:
        config.update(analyzer=analyzer, ngram_max=largest, C=c)
        candidate.write_text(json.dumps(config))
        subprocess.run([sys.executable, 'evaluate.py'], cwd=project, check=True, stdout=subprocess.DEVNULL)
        result = json.loads((project / 'feedback/latest.json').read_text())
        measured = f"{result['false_positives']}/{result['false_negatives']}"
        print(f'{name:22s}  {measured:14s}   {fp}/{fn:<9}   {result["predict_ms"]:.2f}', flush=True)
