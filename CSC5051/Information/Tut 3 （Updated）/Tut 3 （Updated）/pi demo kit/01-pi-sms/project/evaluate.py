"""Fixed training/evaluation engine. Only candidate.json is experiment-editable."""
from pathlib import Path
import json,time,statistics,hashlib
import numpy as np
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import f1_score,confusion_matrix
from threadpoolctl import threadpool_limits
ROOT=Path(__file__).resolve().parent

def read(name):return [json.loads(s) for s in (ROOT/'data'/f'{name}.jsonl').read_text().splitlines()]
def main():
 c=json.loads((ROOT/'candidate.json').read_text())
 assert set(c)=={'analyzer','ngram_max','C','class_weight','max_features'}
 assert c['analyzer'] in ['word','char_wb'] and type(c['ngram_max']) is int
 assert 1<=c['ngram_max']<=5 and c['C'] in [.1,.5,1,2,5,10]
 assert c['class_weight'] in [None,'balanced'] and c['max_features'] in [5000,10000,20000]
 tr,dv=read('train'),read('dev');assert not {x['id'] for x in tr}&{x['id'] for x in dv}
 X=[r['text'] for r in tr];y=[r['label'] for r in tr];D=[r['text'] for r in dv];gold=[r['label'] for r in dv]
 times=[]
 with threadpool_limits(limits=1):
  for _ in range(3):
   model=Pipeline([('features',TfidfVectorizer(analyzer=c['analyzer'],ngram_range=(1,c['ngram_max']),max_features=c['max_features'])),('classifier',LogisticRegression(C=c['C'],class_weight=c['class_weight'],solver='liblinear',max_iter=500,random_state=42))])
   start=time.perf_counter();model.fit(X,y);times.append(time.perf_counter()-start)
  model.predict(D)
  pt=[]
  for _ in range(5):
   start=time.perf_counter();pred=model.predict(D);pt.append((time.perf_counter()-start)*1000)
 tn,fp,fn,tp=confusion_matrix(gold,pred,labels=['ham','spam']).ravel()
 result={'false_positives':int(fp),'false_negatives':int(fn),'total_errors':int(fp+fn),'macro_f1':f1_score(gold,pred,average='macro'),'ham_fpr':float(fp/(tn+fp)),'train_seconds':statistics.median(times),'predict_ms':statistics.median(pt),'dev_examples':len(dv),'confusion':{'tn':int(tn),'fp':int(fp),'fn':int(fn),'tp':int(tp)},'candidate':c,'candidate_sha256':hashlib.sha256((ROOT/'candidate.json').read_bytes()).hexdigest()}
 (ROOT/'feedback').mkdir(exist_ok=True)
 (ROOT/'feedback/latest.json').write_text(json.dumps(result,indent=2))
 mistakes=[{'text':r['text'],'gold':r['label'],'predicted':str(p)} for r,p in zip(dv,pred) if r['label']!=p]
 (ROOT/'feedback/errors.json').write_text(json.dumps(mistakes,ensure_ascii=False,indent=2))
 for k in ['total_errors','false_positives','false_negatives','macro_f1','ham_fpr','train_seconds','predict_ms']:print(f'METRIC {k}={result[k]:.6f}')
 print('Confusion:',result['confusion'])
if __name__=='__main__':main()
