"""Prepare a fresh SMS task and launch the student's own Pi checkout."""
from pathlib import Path
import argparse,datetime,hashlib,json,os,shutil,subprocess,sys,queue,threading
ROOT=Path(__file__).resolve().parent

def write(p,x):p.write_text(json.dumps(x,indent=2))
def prepare():
 run=ROOT/'runs'/datetime.datetime.now().strftime('%Y%m%d-%H%M%S-%f');p=run/'project'
 shutil.copytree(ROOT/'project',p);auto=p/'.auto';auto.mkdir()
 (auto/'prompt.md').write_text((p/'TASK.txt').read_text());write(auto/'config.json',{'maxIterations':7})
 for name,command in [('measure','python3 ../../../support/comparison_measure.py'),('checks','python3 verify.py')]:
  (auto/(name+'.sh')).write_text('#!/usr/bin/env bash\nset -euo pipefail\ncd "$(dirname "$0")/.."\n'+command+'\n')
 (p/'.gitignore').write_text('__pycache__/\nfeedback/\n.auto/log.jsonl\n.auto/sessions/\n')
 fixed=[str(f.relative_to(p)) for f in p.rglob('*') if f.is_file() and f.name not in ['candidate.json','.gitignore']]
 write(auto/'fixed-files.json',{n:hashlib.sha256((p/n).read_bytes()).hexdigest() for n in fixed})
 for args in [['init','-q'],['config','user.name','SMS Student'],['config','user.email','student@example.invalid'],['add','.'],['commit','-qm','Fresh SMS baseline']]:
  subprocess.run(['git',*args],cwd=p,check=True,capture_output=True)
 write(ROOT/'.current.json',{'project':str(p.relative_to(ROOT))})
 return p

def runtime(pi):
 script=pi/'packages/coding-agent/src/cli.ts';resolver=pi/'packages/coding-agent/src/experimental/source-resolver.ts'
 if not script.exists() or not resolver.exists():raise SystemExit('Pi source checkout not found. Supply --pi ../pi (Pi commit 7dc38ff0e).')
 if not (pi/'node_modules').exists():raise SystemExit('Install Pi dependencies first: cd ../pi && npm install --ignore-scripts && npm run build')
 env=os.environ.copy();env['PATH']=str(Path(sys.executable).parent)+os.pathsep+env.get('PATH','')
 # Inherited by the bounded analyst's child Pi process as well.
 env['NODE_OPTIONS']=(env.get('NODE_OPTIONS','')+' --import='+json.dumps(resolver.as_uri())).strip()
 env['PI_TELEMETRY']='0'
 return ['node',str(script)],env

def check(cmd,env,p):
 proc=subprocess.Popen(cmd+['--mode','rpc'],cwd=p,env=env,text=True,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
 q=queue.Queue();errors=[]
 def read():
  for line in proc.stdout:q.put(line)
 def err():
  for line in proc.stderr:errors.append(line)
 threading.Thread(target=read,daemon=True).start();threading.Thread(target=err,daemon=True).start()
 try:
  proc.stdin.write(json.dumps({'id':'verify-extensions','type':'get_commands'})+'\n');proc.stdin.flush()
  deadline=__import__('time').monotonic()+45
  while __import__('time').monotonic()<deadline:
   try:line=q.get(timeout=1)
   except queue.Empty:
    if proc.poll() is not None:break
    continue
   try:r=json.loads(line)
   except ValueError:continue
   if r.get('id')=='verify-extensions':
    commands=r.get('data',{}).get('commands',[]);names={c['name'] for c in commands}
    if not {'autoresearch','research-phase'}<=names:raise RuntimeError('Expected research extensions did not load. '+''.join(errors))
    if any('failed to load' in e.lower() or 'error loading' in e.lower() for e in errors):raise RuntimeError(''.join(errors))
    print('Pi and research commands loaded successfully. No model request was made.');return
  raise RuntimeError('Pi check timed out or exited. '+''.join(errors))
 finally:
  proc.terminate()
  try:proc.wait(timeout=5)
  except subprocess.TimeoutExpired:proc.kill();proc.wait()

def main():
 a=argparse.ArgumentParser(description=__doc__);a.add_argument('--pi',type=Path);a.add_argument('--new',action='store_true');a.add_argument('--prepare-only',action='store_true');a.add_argument('--check',action='store_true');a.add_argument('--login',action='store_true');a.add_argument('--model',help='Optional provider/model ID');args=a.parse_args()
 for name in ['numpy','sklearn','threadpoolctl']:
  try:__import__(name)
  except ImportError:raise SystemExit('Install the course dependencies: python -m pip install -r requirements.txt')
 if not shutil.which('git') or not shutil.which('node'):raise SystemExit('Install Git and Node.js >=22.19 first.')
 config=ROOT/'.setup.json';saved=json.loads(config.read_text()) if config.exists() else {}
 pi=(args.pi or Path(saved.get('pi',ROOT.parent/'pi'))).expanduser().resolve();base,env=runtime(pi)
 write(config,{'pi':str(pi)})
 if args.login:
  print('In Pi: configure your provider with /login and select a model with /model. Exit when ready.')
  return subprocess.run(base,cwd=ROOT,env=env).returncode
 pointer=ROOT/'.current.json'
 if args.new or not pointer.exists():p=prepare()
 else:p=ROOT/json.loads(pointer.read_text())['project']
 print('Current experiment:',p.relative_to(ROOT))
 if args.prepare_only:print('Prepared only; no model request.');return
 cmd=base+['--offline','--no-extensions','--no-skills','--no-mcp','--no-context-files','--no-prompt-templates','--no-themes','--system-prompt','You are an empirical SMS classifier researcher. Follow TASK.txt. Use measured feedback. Only candidate.json is editable. Explain hypotheses and observed decisions concisely in English.','--tools','read,write,edit,bash,subagent,init_experiment,run_experiment,log_experiment','--session-dir',str(p.parent/'pi-sessions')]
 for path in ['comparison_guard.ts','compact-subagent/index.ts','classroom-autoresearch/extensions/pi-autoresearch/index.ts']:cmd+=['-e',str(ROOT/'support'/path)]
 if args.model:cmd+=['--model',args.model]
 if args.check:return check(cmd,env,p)
 print('In Pi, enter: /autoresearch Read TASK.txt and carry out the quality experiment.')
 print('No task is submitted automatically. Exit Pi with Ctrl+C twice.')
 return subprocess.run(cmd,cwd=p,env=env).returncode
if __name__=='__main__':sys.exit(main() or 0)
