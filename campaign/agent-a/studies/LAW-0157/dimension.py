import quartic as m
from bench import *
def last():
 for j in (0,3):
  for i in range(4):
   for n in M(3+i+(j<3),3+i+(j>=3)):
    if deg(n)[1]:continue
    row={}
    for k,poly in enumerate(m.f[j]):
     for b,t in poly.items():m.add1(row,(i+k,orbit(mul(n,b))[0]),t)
    yield row
def check(q):
 m.q=q
 z=list(m.target())
 A=frame(m.syz(False),q)
 d=frame(last(),q)
 print(q,'ambient det complex ranks',len(A),len(z),len(d),'H3 upper bound',len(z)-len(A)-len(d),flush=True)
 assert len(z)-len(A)-len(d)==1
if __name__=='__main__':
 for q in [10009,10039]:check(q)
