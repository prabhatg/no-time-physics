from z3 import *
from collections import Counter
counts=Counter()
def check(name,r,*args):
 s=Solver()
 s.set(timeout=12000,random_seed=8)
 s.add(*args)
 v=s.check()
 assert r==v,(name,r,v)
 print(name,v,end=': ')
 counts[str(v)]+=1
 if v==sat:
  m=s.model()
  assert all(is_true(m.eval(a,model_completion=True)) for a in args)
  print(*[str(x)+'='+str(m[x]) for x in sorted(m.decls(),key=str)])
 else: print('excluded')
a,b,c,d,e,k,r,x,y,z,h,t,s=Reals("a b c d e k r x y z h t s")
for j in range(1,3):
 box=[Abs(h-125.13)<=.11*j,Abs(t-172.1)<=.6*j,Abs(s-.1180)<=.0009*j]
 L=-.0143-.0066*(t-173.34)+.0018*(s-.1184)/.0007+.0029*(h-125.15)
 check('free-'+str(j),sat,*box)
 check('quartic-'+str(j),unsat if j==1 else sat,*box,L==0)
 # certified necessary condition yt>.382 for beta=0 on lambda-zero slice from envelope.py
 check('both-'+str(j),unsat,*box,L==0,.3825+.0051*(t-173.34)-.0021*(s-.1184)/.0007>.382)
check('scheme-scale-offset',sat,*box,L+d==0,d!=0)
check('independent-kinetic',sat,r>0,x>0,x!=r,r==1,x==2)
check('quartic-at-zero-field',sat,x!=y,x>=0,y>=0,x*0==y*0)
check('vacuum-free',sat,a==b,c!=d)
check('one-probe',unsat,x!=y,x+a==y+a)
q,u,D,l,E,H=Reals("q u D l E H")
an=[2*q-u-D==0,q-2*u+D==0,q-l==0,q-2*u+D-l+E==0]
tr=[10*a==q+8*u+2*D+3*l+6*E+3*H,2*b==3*q+l+H,2*c==2*q+u+D]
positive=[q>=0,u>=0,D>=0,l>=0,E>=0,H>=0]
gauge=[a>=2.60,a<=2.68,b>=3.87,b<=3.96,c>=4.14,c<=4.27]
check('weighted-equality',unsat,*an,Or(q!=u,q!=D,q!=l,q!=E))
check('gauge-index',unsat,*an,*tr,*positive,c>a)
check('common-kinetic-at-cutoff',unsat,*an,*tr,*positive,*gauge)
check('separate-kinetic-weights',sat,*positive,*tr,*gauge)
check('color-correction',unsat,*an,*tr,*positive,a<=2.68,c+d>=4.14,d<1.46)
check('color-only-repair',sat,*an,*tr,*positive,a==2.64,b==3.91,c+d==4.21,d>0)
check('test-unique',unsat,a+b+c==0,a+8*b+64*c==0,c==1,Or(a!=8,b!= -9))
check('tide',unsat,x==a+b,y==a+8*b,z==a+64*b,8*x-9*y+z!=0)
check('curvature',sat,x==a+b+d,y==a+8*b+16*d,z==a+64*b+256*d,x==1,y==1,z>1.007)
check('positive-range',unsat,x>y,y-z<=4*(x-y),8*x-9*y+z<=0)
check('free-phase',sat,x!=y,x+a==y+b,x==1,y==1.001)
check('matched-pilot',unsat,x+a==y+b,z+a==z+b,x!=y)
check('fixed-missing',sat,x==.49,y==.51,x+y==1,x!=y)
check('common-order',unsat,x>=0,y>=0,x*x==y*y,x!=y)
check('spatial-only',sat,x==1,y==2,x*r==1,y*s==1)
check('no-return-calibration',sat,x>=0,y>=0,x!=y,2*x+a==2*y+b,a>=0,b>=0)
check('scaled-path',unsat,r>=0,x<=2*r,y<=2*r,(2*r-x)**2==(2*r-y)**2,x!=y)
check('unseen-store',sat,x+y==1,x!=1,y>0,x>0)
print(dict(counts))
