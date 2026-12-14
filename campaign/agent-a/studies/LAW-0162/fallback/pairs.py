from itertools import product,combinations
from functools import lru_cache
from ast import literal_eval
import sympy as s,csv
from collections import Counter
P=s.Matrix([literal_eval(r) for r in open('deck-input.log').readlines()[1:10]])
L=(-1,-1,1,1)
def add(a,b,k=1):return tuple(u+k*v for u,v in zip(a,b))
def basis(a,d):
 if a.count(-1) or sum(x<0 for x in a)!=d:return []
 return list(product(*(range(x+1) if x>=0 else range(x+1,0) for x in a)))
@lru_cache(None)
def kerco(a,d):
 src=basis(add(a,(2,)*4,-1),d);dst=basis(a,d)
 def coeff(x,y):
  i,j,k,l=add(x,y,-1)
  return P[3*k+l,3*i+j] if all(0<=u<=2 for u in [i,j,k,l]) else 0
 M=s.Matrix(len(dst),len(src),lambda i,j:coeff(dst[i],src[j]))
 r=M.to_DM().rank()
 return len(src)-r,len(dst)-r
def h(a,d):return kerco(a,d)[1]+kerco(a,d+1)[0]
def block(a,E=False):
 if not E:return [h(a,2)]*2
 x,y=add(a,L),add(a,L,-1)
 return [max(0,h(x,2)-h(y,1))+max(0,h(y,2)-h(x,3)),h(x,2)+h(y,2)]
counts=Counter()
for row in csv.reader(open('survivors.csv')):
 m,n,r,e,*a=map(int,row)
 if r!=5:continue
 lines=[tuple(a[i:i+4]) for i in range(0,len(a),4)]
 b10=[block(t,e and i==0) for i,t in enumerate(lines)]
 b5=[block(add(u,v),e and i==0) for i,u in enumerate(lines) for v in lines[i+1:]]
 if e:b5.append(block(add(lines[0],lines[0])))
 lo,hi=map(sum,zip(*b10));a,b=map(sum,zip(*b5))
 counts[(m,e,lo,hi,a,b)]+=1
 print(m,e,lines,'H2 V',lo,hi,'H2 wedge',a,b)
print('counts',sorted(counts.items()))
