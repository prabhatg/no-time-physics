"""Fresh obstruction beyond the requested pair. Distinct from TFF."""
from audit import *
import z3
# All ten singlet types of 5452.2.11.5.
edges='13 15 25 31 34 35 41 42 52 54'.split()
M.update(S41=[4,-1], S43=[4,-3])
def add(u,v):return tuple(a+b for a,b in zip(u,v))
def main():
 for name in ['S13','S41','S43']:
  print(name,list(page(M[name])))
 (J,d,n,m),=page(M['S43'])
 assert J==(0,1,2,3) and n==2 and m==16
 p=[a[1] for a in reps('S41')]
 q=[a[1] for a in reps('S13')]
 P=[a[1] for a in reps('S41') if a[3]==0]
 Q0=[a[1] for a in reps('S13') if a[3]==0]
 B=[sum(x,()) for x in product(*(mono(k,a) for k,a in zip(d,D)))]
 assert len(B)==len(p)*len(q)==16
 assert {add(a,b) for a,b in product(p,q)}==set(B)
 I={u for u in B if (sum(u[i] for i in neg)+len(ek))%2==0}
 R={add(a,b) for a,b in product(P,Q0)}
 assert R<=I and len(R)==len(P)*len(Q0)==4 and len(I)==8
 print('upstairs tensor rank 16, invariant restriction 4 into 8')
 print('S41',P,'S13',Q0)
 xs={t:z3.Int('x'+t) for t in edges}
 def test(target,presence):
  s=z3.Solver();s.add(*(u>=0 for u in xs.values()))
  for k,y in zip('12345',target):
   s.add(sum(((1 if a==k else 0)-(1 if b==k else 0))*x for (a,b),x in xs.items())==y)
  s.add(z3.Or(*(xs[t]==0 for t in presence)))
  return str(s.check())
 for label,y in [('43',[0,0,-1,1,0]),('up33',[0,1,-2,0,1]),('up23',[0,0,-1,0,1])]:
  answer=test(y,['13','41'])
  assert answer=='unsat'
  print(label,'missing S13 or S41',answer)
 edges.append('43');xs['43']=z3.Int('x43')
 assert test([0,0,-1,1,0],['13','41'])=='sat'
 print('added S43 control sat')
if __name__=='__main__':main()
