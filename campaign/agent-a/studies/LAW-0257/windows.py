from library import *
import random
from pathlib import Path
trains=[(12,X),(12,Y)]+[(24,sorted(random.Random(k).sample(range(24),8))) for k in range(2570,2576)]
def test(n,S,L):
 a,_=calc(3*n,[3*i for i in S],L,.22,125,1)
 return a
def cluster(job):
 s,L=job
 a=test(12,s,L)
 return 12*(a[:,[0,4,9,10]]-[4,1,0,0])
def run():
 with ThreadPoolExecutor(4) as pool,open('windows.log','w') as f1,open('evidence.log','w') as f2,open('forecast.log','w') as f3:
  print('L i start mask maxDrift w w1 w2 w3 w4 w5 w6 W6 V6 V modeFractionRelativeToZero',file=f1)
  print('L start min mean max sd halfXYgap sigma logB1 logB2 logB3 logB4 logB5 logB6',file=f2)
  print('i t theta6 energy6 W6 V6',file=f3)
  for L in (10,20,40):
   db={}; rows={k:[] for k in (0,5,15)}
   for s,a in zip(patterns(),pool.map(cluster,[(s,L) for s in patterns()])):
    for k in range(1,len(s)):
     for t in combinations(s,k):a-=db[tuple(v-t[0] for v in t)]
    db[s]=a
   for i,(n,S) in enumerate(trains):
    C=counts(n,S);pred=np.tile([4.,1.,0.,0.],(126,1)); series=[]
    for m in range(1,7):
     for t,h in C.items():
      if len(t)==m:pred+=h/n*db[t]
     series.append((1-pred[:,0]/pred[:,1])/3)
    if L==40:
     for j,row in enumerate(pred):emit(f3,i,j/5,*row)
    a=test(n,S,L)
    for start in rows:
     v=np.trapezoid(np.array([a[:,5]]+series)[:,5*start:],axis=1)/(125-5*start)
     rows[start].append(v)
     emit(f1,L,i,start,sum(1<<x for x in S),max(abs(a[:,4]-a[0,4])),*v,*pred[-1,2:],a[-1,10],a[-1,11]/a[-1,10]**2-1)
   for start,r in rows.items():
    a=np.array(r);w=a[:,0];sse=((a[:,1:]-w[:,None])**2).sum(axis=0)
    for sigma in (.01,.05):
     emit(f2,L,start,min(w),w.mean(),max(w),w.std(ddof=1),abs(w[0]-w[1])/2,sigma,*((sse[0]-sse)/(2*sigma*sigma)))
if __name__=='__main__':run()
