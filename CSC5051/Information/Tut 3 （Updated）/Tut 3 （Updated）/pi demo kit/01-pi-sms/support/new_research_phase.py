"""Host-authorized phase transition; keeps historical evidence and current model."""
from pathlib import Path
import json,sys,datetime,hashlib,subprocess,shutil,shlex
HERE=Path(__file__).resolve().parent

def create(project):
 p=Path(project).resolve();auto=p/'.auto';phasepath=auto/'phase.json'
 if phasepath.exists() and not (auto/'completion.json').exists():raise RuntimeError('A phase is already active. Finish it before starting another.')
 evidence=p.parent/'evidence'/p.name;rows=[json.loads(l) for l in (evidence/'measurements.jsonl').read_text().splitlines()]
 candidate=json.loads((p/'candidate.json').read_text())
 reference=next((r['result'] for r in reversed(rows) if r.get('result',{}).get('candidate')==candidate),None)
 if not reference:raise RuntimeError('No measurement matches the retained model; phase not started.')
 ident=datetime.datetime.now().strftime('speed-%Y%m%d-%H%M%S-%f');archive=evidence/'phases'/ident;archive.mkdir(parents=True)
 for name in ['candidate.json','TASK.txt','.auto/prompt.md','.auto/config.json','.auto/fixed-files.json','.auto/checks.sh','.auto/log.jsonl','.auto/completion.json','.auto/phase.json']:
  src=p/name
  if src.exists():
   dest=archive/name;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(src,dest)
 phase={'id':ident,'objective':'Explore prediction speed while preserving retained classification quality','offset':len(rows),'max_evaluations':4,'reference':reference,'archive':str(archive)}
 phasepath.write_text(json.dumps(phase,indent=2))
 task=f'''Research phase {ident}: explore the prediction-speed / classification-quality tradeoff. Respond in English. Prior work is preserved; this phase starts from the retained classifier. At most FOUR measurements INCLUDING one unchanged reference remeasurement, leaving up to three new candidate trials. Initialize a NEW autoresearch segment with metric_name=predict_ms, metric_unit=ms, direction=lower. Use run_experiment with exactly bash .auto/measure.sh, and log every trial with log_experiment; include false_positives, false_negatives, total_errors, train_seconds, predict_ms. First measure and keep the unchanged reference. Thereafter retain only faster configurations that meet FP<={reference['false_positives']}, FN<={reference['false_negatives']} and train_seconds<=10. Reject and restore violations or slower proposals. Explain each hypothesis. The evaluator repeats timing and returns medians; small timing differences are uncertain. No improvement is a valid outcome. Quality already being achieved is NOT a stop condition in this phase: explore within the four-measurement budget. Only candidate.json is editable; keep all other files unchanged. Use the same allowed parameter choices as the evaluator. Do not access outside solutions or heldout data. When the phase ends, summarize all attempts, quality and speed tradeoffs, and limitations. Do not invent results. A blocked attempt is not a measurement. Historical timings are context; use the newly measured reference for the phase comparison.'''
 (p/'TASK.txt').write_text(task);(auto/'prompt.md').write_text(task);(auto/'config.json').write_text(json.dumps({'maxIterations':4}))
 (auto/'checks.sh').write_text('#!/bin/bash\nset -euo pipefail\ncd "$(dirname "$0")/.."\n'+shlex.quote(sys.executable)+' '+shlex.quote(str(HERE/'phase_checks.py'))+'\n')
 manifest=auto/'fixed-files.json';files=json.loads(manifest.read_text());files['.auto/phase.json']=''
 manifest.write_text(json.dumps({name:hashlib.sha256((p/name).read_bytes()).hexdigest() for name in files},indent=2))
 (auto/'completion.json').unlink(missing_ok=True)
 subprocess.run(['git','add','candidate.json','TASK.txt','.auto'],cwd=p,check=True,capture_output=True)
 subprocess.run(['git','commit','-qm','Start bounded speed research phase; preserve retained reference'],cwd=p,check=True,capture_output=True)
 (auto/'completion.json').unlink(missing_ok=True)
 return phase
if __name__=='__main__':
 try: print(json.dumps(create(sys.argv[1])))
 except Exception as e:raise SystemExit(str(e))
