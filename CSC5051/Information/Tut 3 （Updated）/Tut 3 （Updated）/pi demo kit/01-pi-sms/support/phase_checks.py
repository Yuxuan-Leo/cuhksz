from pathlib import Path
import json,subprocess,sys
p=Path.cwd()
subprocess.run([sys.executable,'verify.py'],check=True)
phase=json.loads((p/'.auto/phase.json').read_text());r=json.loads((p/'feedback/latest.json').read_text());base=phase['reference']
assert r['false_positives']<=base['false_positives'],'REJECT: false positives exceed retained reference'
assert r['false_negatives']<=base['false_negatives'],'REJECT: false negatives exceed retained reference'
print('PASS: phase-specific quality constraints. Compare speed against the remeasured phase reference; no speed gain is guaranteed.')
