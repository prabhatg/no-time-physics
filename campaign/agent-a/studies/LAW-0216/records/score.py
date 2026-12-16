from csv import DictReader
from math import sqrt,pi

from z3 import Solver,Reals,Or,sat,unsat
import numpy as np
with open('panel.csv') as f:panel=list(DictReader(f))
def infer(N):
    C,A,B,U,V=[x**.25 for x in N]
    k=(A+B)/2
    off=(U**2-V**2)/(4*k)
    d2=k*k+off*off-(U**2+V**2)/2
    return C/A,sqrt(d2)/k if d2>=0 else float('nan')
def reading(name,counts):
    c,d=infer(counts)
    err=max(abs(c*sqrt(2)-1),abs(d*11/7-1))
    print(name,'%.8f %.8f max.rel. %.8f'%(c,d,err))
    return err
for boost in (0,1):
 for T in (4,8,16,32):
  def rows(tag):
    data=[r for r in panel if int(r['boost'])==boost and int(r['T'])==T and r['tag']==tag]
    assert len(data)==257 and int(data[0]['rep'])==-1
    return data
  data=[rows(tag) for tag in ('C','A','B','AB','BA')]
  print('boost,T',boost,T)
  n=np.array([[int(r['retained']) for r in a[1:]] for a in data])
  print('zero counts, means',np.sum(n==0),*('%.5f'%x for x in n.mean(axis=1)))
  reading('random',n.mean(axis=1))
  reading('aligned',[int(a[0]['sites'])/2 for a in data])
  v=np.array([infer(b.mean(axis=1)) for b in np.split(n,16,axis=1)])
  print('block SE','%.8f %.8f'%tuple(v.std(axis=0,ddof=1)/4))
  print('phase mean z',' '.join('%.3f'%((sample.mean()-pi*T**4*k/48)*16/sample.std(ddof=1)) for sample,k in zip(n,[.25,1,1.2**4,.95**2,.51**2])))
def check(label,expect,*conditions):
    s=Solver();s.add(*conditions)
    print(label,s.check());assert s.check()==expect
k,l,m,d,e,u,v=Reals('k l m d e u v')
check("static-geometry ambiguity",unsat,k>0,l>=0,m>=0,
      u==(k+d)**2-l**2,v==(k-d)**2-l**2,
      u==(k+e)**2-m**2,v==(k-e)**2-m**2,Or(d!=e,l!=m))
check("only AB ambiguity",sat,k==11,d==1,l==7,e==2,m>0,
      u==(k+d)**2-l**2,u==(k+e)**2-m**2,l!=m)
r,h,t,g,f=Reals('r h t g f')
rates=[r>0,t>0,h*(1+r*r)==r*r,g*(1+t*t)==t*t,r!=t]
check("known retention scale ambiguity",unsat,*rates,h==g)
check("incomplete visibility scale ambiguity",sat,*rates,r==1,t==2,8*f==5,g*f==h)
