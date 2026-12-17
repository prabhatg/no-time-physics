from itertools import product,combinations_with_replacement as multisets
from collections import Counter

def pair(x,y):return (y*(2*x+y),x*(2*y+x))
def ind(x,y):return x*y*(x+y)
def scan(d,e):
 counts=Counter()
 for a,b in product(range(-d,1),range(-e,1)):
  A=(a,b); C=(a+d,b+e)
  if (a-b)%3 or (C[0]-C[1])%3:continue
  box=list(product(range(a,a+d+1),range(b,b+e+1)))
  lines=[l for l in box if (l[0]-l[1])%3==0]
  triples=[l for l in box if l not in lines]
  for t in range(3):
   for U in multisets(triples,t):
    for R in multisets(lines,6-3*t):
     B=tuple(sorted(U*3+R))
     if any(sum(v[i] for v in B)!=A[i]+C[i] for i in range(2)):continue
     counts['SU']+=1
     idx=sum(ind(*v) for v in B)-ind(*A)-ind(*C)
     counts['chi'+str(3*idx//2)]+=1
     if idx!=-18:continue
     c=tuple(3*(pair(*A)[i]+pair(*C)[i]-sum(pair(*v)[i] for v in B))//2 for i in range(2))
     if max(c)>36:continue
     counts['budget']+=1
     print('candidate',A,C,B,c)
 print(d,e,sorted(counts.items()))
if __name__=='__main__':scan(3,3)
