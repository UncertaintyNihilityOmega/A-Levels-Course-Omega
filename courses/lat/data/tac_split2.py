import sys; sys.path.insert(0,'data')
from latlib import *
import json
T=text('annals')
s59=T['14.59']; T['14.59']=s59[s59.index('et posito metu'):]
splits={'14.59':[],'14.60':['actae ob id'],'14.61':['quae semper odio','arma illa'],'14.62':['igitur accitum'],'14.63':['huic primum'],'14.64':['additurque'],'14.65':[]}
out=[]
for k,ph in splits.items():
    s=T[k]; pos=[0]+[s.index(p) for p in ph]+[len(s)]
    for a,b in zip(pos,pos[1:]): out.append((k,s[a:b].strip()))
print([wordcount(s) for k,s in out], sum(wordcount(s) for k,s in out))
json.dump(out,open('scratch/tac2.json','w'),ensure_ascii=False)
for i,(k,s) in enumerate(out,1): print(i,k,wordcount(s),s,'\n')
