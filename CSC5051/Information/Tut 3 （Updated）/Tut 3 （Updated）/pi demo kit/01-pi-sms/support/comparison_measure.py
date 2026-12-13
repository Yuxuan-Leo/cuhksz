from pathlib import Path
import subprocess,json,sys,time,fcntl
R=Path(__file__).resolve().parents[2];p=Path.cwd();e=p.parent/'evidence'/p.name;e.mkdir(parents=True,exist_ok=True)
with (e/'measure.lock').open('w') as lock:
 fcntl.flock(lock,fcntl.LOCK_EX)
 log=e/'measurements.jsonl';rows=[json.loads(x) for x in log.read_text().splitlines()] if log.exists() else []
 phase=json.loads((p/'.auto/phase.json').read_text()) if (p/'.auto/phase.json').exists() else None
 offset=phase['offset'] if phase else 0;limit=phase['max_evaluations'] if phase else 7
 if len(rows)-offset>=limit:raise SystemExit('EXPERIMENT BUDGET EXHAUSTED for this phase.')
 before=json.loads((p/'candidate.json').read_text());q=subprocess.run([sys.executable,'evaluate.py'],text=True,capture_output=True,cwd=p)
 row={'evaluation':len(rows)+1,'config':before,'exit_code':q.returncode,'timestamp':time.time()}
 if phase:row.update(phase=phase['id'],phase_evaluation=len(rows)-offset+1)
 if q.returncode==0:row['result']=json.loads((p/'feedback/latest.json').read_text())
 else:row['error']=q.stderr
 with log.open('a') as f:f.write(json.dumps(row,ensure_ascii=False)+'\n')
 print(q.stdout,end='');print(q.stderr,end='',file=sys.stderr);raise SystemExit(q.returncode)
