"""Exact algebra over the reals, plus finite coloring and overlap tests."""
from z3 import *
counts={'sat':0,'unsat':0}
def check(label,want,*f):
    s=Solver();s.set(timeout=20000);s.add(*f)
    got=s.check()
    print(label,str(got).upper())
    assert got==want
    counts[str(got)]+=1
    if got==sat:
        m=s.model()
        for p in f:assert is_true(m.eval(p,model_completion=True))
X,Y,Z=[[Real(a+str(i)) for i in range(4)] for a in 'XYZ']
P=[[2,1,1,0],[2,0,1,1],[2,1,0,1]]
near=[Abs(v-a)<=Q(1,100) for row,target in zip([X,Y,Z],P) for v,a in zip(row,target)]
def null(u):return And(u[0]>0,u[0]**2==sum(v*v for v in u[1:]))
def leg(a,b,c,t):return [u+v-w-(t if j==0 else 0) for j,(u,v,w) in enumerate(zip(a,b,c))]
center=[v==a for row,target in zip([X,Y,Z],P) for v,a in zip(row,target)]
check('triangle-original',sat,*center,*[null(leg(a,b,c,0)) for a,b,c in [(X,Y,Z),(Z,X,Y),(Y,Z,X)]])
check('triangle-shifted-open-box',unsat,*near,null(leg(X,Z,Y,-1)))
a,b,c=Bools('redA redB redC')
check('bipartite-triangle',unsat,a!=b,b!=c,c!=a)
d=Bool('redD')
check('alternating-path',sat,a!=b,b!=c,c!=d)
# Invertible common 2x2 real chart. Difference of two rows times same frame.
p,q,r,s,u,v=Reals('p q r s u v')
check('invertible-disagreement',unsat,p*s-q*r!=0,p*u+r*v==0,q*u+s*v==0,Or(u!=0,v!=0))
check('singular-padding',sat,p==1,q==2,r==1,s==2,p*u+r*v==0,q*u+s*v==0,u!=0)
check('same-line-different-scale',sat,p==1,q==2,p!=q,p*q>0)
check('causal-clock-dilation',sat,p==1,q==2,r==16,s==1,p**4*r==q**4*s,p!=q)
check('equal-density-clock',unsat,p>0,q>0,p**4==q**4,p!=q)
x,y,l,t=Reals('x y l t')
check('ruler-zero',unsat,x>l,y>l,l>0,(x-l)*(y-l)<=0)
check('chord-principal-limit',sat,x==2,y==2,l==1,t==Q(1,3),t*(x-l)*(y-l)>l*(1-t*x)*(1-t*y))
check('two-ages-one-excess',unsat,p>0,q>0,r>0,p*r==(p+q)*r)
check('gram-analytic-negative',sat,p==-1,q==Q(1,2),p*p-q*q>0,p<0)
check('SJ-agreement',unsat,p==1,q==Q(1,2),p*p-q*q==0)
check('mass-twin',sat,p==1,q==3,r==1,s==1,p*r!=q*s)
check('timelike-transverse',unsat,x>0,y!=0,x*y==0)
check('improvement-reversal',sat,p==-1,q==Q(1,3),(1+3*p)**2==(1+3*q)**2,1+3*p!=1+3*q)
check('tensor-trace',unsat,x>0,3*x*x-(3*x)**2/3<0)
check('species',sat,*[w==z for w,z in zip([p,q,r,s],[2,2,7,7])],
      *[sum(w**i for w in [p,q,r,s])==sum(w**i for w in [1,4,5,8]) for i in range(1,4)],
      sum(w**4 for w in [p,q,r,s])!=4978)
check('charge-reversal',sat,x==1,y==-1,x*x==y*y,x!=y)
check('closed-transport',unsat,(p+x-y)+(q+y-l)+(r+l-x)!=p+q+r)
k=Int('center')
check('baryon-center',unsat,k>=0,k<3,(3*k)%3!=0)
check('center-loop-vs-pair',sat,p==1,q==-1,p*p==q*q,p*p*p!=q*q*q)
check('nonconstant-vacuum-alone',unsat,p!=q,p-q==0)
check('vacuum-with-transfer',sat,p==1,q==2,p-q+r==0)
print('totals',counts['unsat'],'UNSAT',counts['sat'],'SAT')
