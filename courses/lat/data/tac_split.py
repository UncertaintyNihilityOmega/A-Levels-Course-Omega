import sys; sys.path.insert(0,'data')
from latlib import *
T=text('annals')
def sents(k):
    import re
    s=T[k]
    return s
# split points: (chapter, list of start phrases for passages after the first)
splits={'14.29':['sed tum Paulinus'],
'14.30':['dein cohortationibus'],
'14.31':['qua contumelia','ad hoc templum'],
'14.32':['sed quia procul','et cetera quidem'],
'14.33':['eadem clades'],
'14.34':[],
'14.35':['adesse tamen deos'],
'14.36':['etiam in multis'],
'14.37':['clara et antiquis']}
out=[]
for k,ph in splits.items():
    s=T[k]; pos=[0]+[s.index(p) for p in ph]+[len(s)]
    for a,b in zip(pos,pos[1:]):
        out.append((k,s[a:b].strip()))
for i,(k,s) in enumerate(out,1): print(i,k,wordcount(s)); 
print(sum(wordcount(s) for k,s in out))
import json; json.dump(out,open('scratch/tac1.json','w'),ensure_ascii=False)
