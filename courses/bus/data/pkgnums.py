"""Numbers of the main businesses in packages/*.md, computed once here. py data/pkgnums.py prints them."""
r=round
print('== cashflow: Pedal & Post, Bogota')
op=4000
for m,inn,out in [('Jan',[9000,0],[6200,1500,2400]),('Feb',[7500,0],[5800,1500,2400]),('Mar',[8000,0],[6000,1500,5400]),('Apr',[14000,0],[8800,1500,2400])]:
    i,o=sum(inn),sum(out); n=i-o; print(m,'in',i,'out',o,'net',n,'open',op,'close',op+n); op+=n
print('== costs: Casa Tejas roof tiles, Oaxaca'); # two products
print('budgets: Lakeview Hostel, Entebbe')
b=dict(rev=48000,food=9600,wages=16000,energy=5400,marketing=2500); a=dict(rev=45600,food=9120,wages=17200,energy=5900,marketing=1800)
pb=b['rev']-sum(v for k,v in b.items() if k!='rev'); pa=a['rev']-sum(v for k,v in a.items() if k!='rev'); print({k:a[k]-b[k] for k in b},'profit',pb,pa,pa-pb)
print('== decision tree: Kibo Trail Shoes'); 
ev1=.6*900+.4*200; ev2=.7*500+.3*260; print('new factory',ev1,'net',ev1-400,'outsource',ev2,'net',ev2-150)
print('== forecasting: Aurora ice cream, quarterly $000')
s=[42,68,96,50,46,74,104,56,52,82,114,62]
t=[(sum(s[i:i+4])+sum(s[i+1:i+5]))/8 for i in range(len(s)-4)]
print([('Y%dQ%d'%((i+2)//4+1,(i+2)%4+1),x,s[i+2]-x) for i,x in enumerate(t)])
import statistics
sv={};[sv.setdefault((i+2)%4+1,[]).append(s[i+2]-x) for i,x in enumerate(t)]; print({k:sum(v)/len(v) for k,v in sv.items()}); print('trend step',(t[-1]-t[0])/(len(t)-1))
print('== CPA: Harbour Books refit')
A={'A':(3,[]),'B':(5,['A']),'C':(4,['A']),'D':(6,['B']),'E':(3,['C']),'F':(2,['D','E']),'G':(4,['C']),'H':(3,['F','G'])}
est={}
for k,(d,p) in A.items(): est[k]=max([est[q]+A[q][0] for q in p] or [0])
T=max(est[k]+A[k][0] for k in A); lft={}
for k in reversed(A):
    su=[q for q in A if k in A[q][1]]; lft[k]=min([lft[q]-A[q][0] for q in su] or [T])
for k in A:
    su=[q for q in A if k in A[q][1]]; ff=min([est[q] for q in su] or [T])-est[k]-A[k][0]
    print(k,A[k][0],A[k][1],'EST',est[k],'LFT',lft[k],'TF',lft[k]-A[k][0]-est[k],'FF',ff)
print('dur',T)
print('== accounts+ratios: Solano Ceramics (SC) $000')
for y,d in {2026:dict(rev=4800,cos=2880,exp=1296,int_=84,tax=135,div=162,nca=2903,inv=480,rec=400,cash=80,pay=360,od=240,ncl=1200,sh=1000,opinv=420,purch=2940),2025:dict(rev=4200,cos=2436,exp=1176,int_=60,tax=132,div=132,nca=2300,inv=420,rec=322,cash=98,pay=320,od=100,ncl=900,sh=1000,opinv=380,purch=2476)}.items():
    g=d['rev']-d['cos'];o=g-d['exp'];pbt=o-d['int_'];p=pbt-d['tax'];ca=d['inv']+d['rec']+d['cash'];cl=d['pay']+d['od'];na=d['nca']+ca-cl-d['ncl'];res=na-d['sh'];ce=d['sh']+res+d['ncl']
    print(y,'GP',g,'OP',o,'PBT',pbt,'PFY',p,'RE',p-d['div'],'CA',ca,'CL',cl,'net assets',na,'reserves',res,'CE',ce)
    print('  CR %.2f AT %.2f GPM %.1f OPM %.1f ROCE %.1f rec %.1f pay %.1f inv %.2f gear %.1f cover %.2f'%(ca/cl,(ca-d['inv'])/cl,g/d['rev']*100,o/d['rev']*100,o/ce*100,d['rec']/d['rev']*365,d['pay']/d['purch']*365,d['cos']/((d['inv']+d['opinv'])/2),d['ncl']/ce*100,p/d['div']))
    n=500; print('  shares 500k eps',p/n,'dps',d['div']/n)
print('== investment: Verde Laundry, Lisbon $000')
def inv(cost,cf,rate,res=0):
    c=-cost;pb=None
    for i,x in enumerate(cf):
        if pb is None and c+x>=0: pb=i+(-c)/x
        c+=x
    prof=sum(cf)+res-cost; dfs=[r(1/(1+rate)**(i+1),2) for i in range(len(cf))]
    npv=sum(x*f for x,f in zip(cf,dfs))+res*dfs[-1]-cost
    print('payback',pb,'months',(pb%1)*12 if pb else None,'profit',prof,'ARR %.2f'%(prof/len(cf)/((cost+res)/2)*100),'df',dfs,'NPV %.2f'%npv)
print('A');inv(240,[50,70,90,90,60],.08); print('B');inv(240,[110,90,60,40,40],.08); print('exam X');inv(500,[120,160,200,180],.10,60)
print('== growth/market'); print(2.4/16*100,18/16-1,2.52/18*100)
