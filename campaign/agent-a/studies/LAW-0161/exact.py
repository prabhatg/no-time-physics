"""Characteristic-zero audit via packing in Z/(B^2+B+1). B represents omega."""
import transfer as C
import itertools as it
from bench import shape,orbit,sym
from geometry import w
import csv
from pathlib import Path
radix=1<<64
B=radix**13
q=B*B+B+1
triples=list(it.combinations(range(4),3))
pairs=list(it.combinations(range(3),2))
def dual(tri):
 k=triples.index(tri)
 weights=[[1,B,1,B**2],[1,B**2,1,B],[1,1,1,1],[1,0,0,0]][k]
 for i in tri:assert sum(a*b for a,b in zip(weights,C.pairing(i)))%q==0
 return {C.exp(t):u%q for m,u in zip(C.reps,weights) for t in orbit(m)}
def decode(x):
 # first coefficient signed modulo B. Negative second contributes an extra 1.
 if x>q//2:x-=q
 b=(x+B//2)//B;a=x-b*B
 def unpack(k):
  r=[]
  for _ in range(12):
   t=(k+radix//2)//radix
   r.append(k-radix*t);k=t
  assert k==0
  return r
 return list(zip(unpack(a),unpack(b)))
def get_data():
 C.p=q;C.z=B;C.dual=dual
 org=C.seq
 def directions(tri,t):
  a=org(tri,t)
  # Replace third direction by (1,1) and remove the pair not selected.
  for i,row in enumerate(a):
   a[i]=[(j,c,f) for j,c,f in row if i not in cut and j not in cut]
  return a
 C.seq=directions
 packed=shape([radix**i for i in range(12)])
 with open('jump.csv','w',newline='') as fp:
  wr=csv.writer(fp,lineterminator='\n')
  wr.writerow(['triple','pair','coordinate','real','omega'])
  for tri in triples:
   A=[]
   name=''.join(map(str,tri))
   for pair in pairs:
    skip=next(k for k in range(3) if k not in pair)
    cut=[2+2*skip,3+2*skip]
    v,_=C.run(tri,1,0,packed,False)
    pol=decode(v)
    tag=''.join(str(tri[k]) for k in pair)
    for j,(r,s) in enumerate(pol):wr.writerow([name,tag,j,r,s])
    coeff=tuple(sum(x*y for x,y in zip(w,column)) for column in zip(*pol))
    A.append(coeff)
    print(name,tag,coeff,'nonzero shape coefficients',sum(g!=(0,0) for g in pol),flush=True)
   cut=[]
   y,_=C.run(tri,1,1,shape(w),True)
   assert (sum(a+B*b for a,b in A)-y)%q==0
   print('sum',tuple(map(sum,zip(*A))),flush=True)
if __name__=='__main__':get_data()
