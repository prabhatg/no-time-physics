from solve import *
from collections import Counter
def patterns():
 # Each shape ordered along the unique short arc of six candidate sites.
 for count in range(6):
  for t in combinations(range(1,6),count):yield (0,)+t
def sub(s):
 for x in s[1:]:yield tuple(i for i in s if i!=x)
def counts(n,S):
 return Counter({t:sum(all((i+x)%n in S for x in t) for i in S) for t in patterns()})
def excess(j):
 L,S=j
 a,_=calc(12,S,L,.4,40,1)
 # Multiply box mean excesses by site count. Includes scalaron velocity.
 return (a[:,[0,1,4,10]]-[4,0,1,0])*12
def build(L,pool):
 db={}
 for s,val in zip(patterns(),pool.map(excess,[(L,s) for s in patterns()])):
  term=val.copy()
  for k in range(1,len(s)):
   for t in combinations(s,k):term-=db[tuple(v-t[0] for v in t)]
  db[s]=term
 return db
def main():
 with ThreadPoolExecutor(3) as pool,open('held.log','w') as out,open('terms.log','w') as coeff,open('future.log','w') as future:
  print('L id size m errorT48 errorN48 errorV48 minEnergy maxDeltaW48 errorT80 errorN80 errorV80 w80pred w80true',file=out)
  print('L shape theta48 N48 V48 theta8 N8 V8',file=coeff)
  print('id t w w2 w3 w6 N N3 V V3',file=future)
  for L in (20,40,80):
   db=build(L,pool)
   for s,a in db.items():print(L,''.join(map(str,s)),*['%.11g'%x for x in a[[24,40]][:,[0,1,3]].ravel()],file=coeff)
   for i,(n,S) in enumerate(cases):
    C=counts(n,S)
    maps={}
    # Complete predictors before evolving the target.
    prev=np.tile(np.array([4.,0.,1.,0.]),(41,1))
    for m in range(1,7):
     for shape,num in C.items():
      if len(shape)==m:prev+=num/n*db[shape]
     maps[m]=prev.copy()
    pred=lambda m:(1-maps[m][:,0]/maps[m][:,2])/3
    a,_=calc(n,S,L,.4,40,1)
    for m in range(1,7):
     diff=np.abs(maps[m]-a[:,[0,1,4,10]])
     emit(out,L,i,n,m,*diff[:25].max(0)[[0,1,3]],min(maps[m][:,2]),max(abs(pred(m)[:25]-a[:25,5])),*diff.max(0)[[0,1,3]],pred(m)[-1],a[-1,5])
    if L==80:
     for j in range(41):
      emit(future,i,j/5,a[j,5],pred(2)[j],pred(3)[j],pred(6)[j],a[j,1],maps[3][j,1],a[j,10],maps[3][j,3])
if __name__=='__main__':main()
