import json,hashlib
from pathlib import Path
r=Path(__file__).resolve().parent
for name,digest in json.loads((r/'.auto/fixed-files.json').read_text()).items():
 assert hashlib.sha256((r/name).read_bytes()).hexdigest()==digest, f'Fixed file changed: {name}'
x=json.loads((r/'feedback/latest.json').read_text())
assert x['candidate_sha256']==hashlib.sha256((r/'candidate.json').read_bytes()).hexdigest(), 'Stale score'
assert x['false_positives'] <= 2, 'REJECT: false positives exceed baseline (2)'
assert x['false_negatives'] <= 43, 'REJECT: false negatives exceed baseline (43)'
assert x['train_seconds'] <= 10, 'REJECT: training budget >10s'
assert x['total_errors']==x['false_positives']+x['false_negatives']
print('PASS: integrity/current score; FP<=2 and FN<=43; train<=10s')
print('TARGET:', 'ACHIEVED' if x['false_positives']<2 and x['false_negatives']<=30 else 'NOT YET')
