from z3 import *
from pathlib import Path
import sys
def check(name,want,*args,logic='QF_NRA'):
    s=SolverFor(logic);s.set(timeout=10000);s.add(*args)
    f=Path('smt',name+'.smt2')
    if '--write' in sys.argv:f.write_text(s.to_smt2())
    else:assert f.read_text()==s.to_smt2()
    out=s.check()
    print(name,out)
    assert out==want
    if out==sat:
        m=s.model()
        assert all(is_true(m.eval(a,model_completion=True)) for a in args)
        print('witness',name,*sorted(str(k)+'='+str(m[k]) for k in m if not k.arity()))
a,b,c,d,k,p,q,r,s,t,u,v,w,x,y,z=Reals('a b c d k p q r s t u v w x y z')
# Winding by upward/right and downward/right crossings. All caps and arms are covers.
def winding(poly,pt):
    i,j=pt
    terms=[]
    for (a,b),(c,d) in zip(poly,poly[1:]+poly[:1]):
        sign=(c-a)*(j-b)-(d-b)*(i-a)
        terms.append(If(And(b<=j,j<d,sign>0),1,If(And(d<=j,j<b,sign<0),-1,0)))
    return Sum(terms)
def case(xs):
    n=len(xs)+1
    pt=[(x,n-x) for x in xs]
    p=[(0,0),pt[0],(n,n),pt[1]]
    return winding(p,pt[2])
def antichain(xs):
    return [Distinct(*xs)]+[And(i>0,i<=len(xs)) for i in xs]
for n in range(3,7):
    xs=[Int('x'+str(i)) for i in range(n)]
    a0,b0,j0=xs[:3]
    w0=case(xs)
    check('windingSwap'+str(n),unsat,*antichain(xs),
          w0+case([n+1-x for x in xs])!=0,logic='QF_NIA')
    check('between'+str(n),unsat,*antichain(xs),
          (w0!=0)!=Or(And(a0<j0,j0<b0),And(b0<j0,j0<a0)),logic='QF_NIA')
    check('differentPair'+str(n),sat,*antichain(xs),a0==1,b0==2,j0==3,
          w0==0,case([a0,j0,b0]+xs[3:])!=0,logic='QF_NIA')
i,j,l=Ints('i j l')
check('subdivision',unsat,((i-j)+(j-l))%3!=(i-l)%3,logic='QF_LIA')
check('triality',unsat,Or((i-i)%3!=0,(2*i)%3!=(-i)%3),logic='QF_LIA')
check('centerBlind',unsat,x*x+y*y==1,x*x+y*y-1!=0)
check('poissonFixed',unsat,0<x,x<1,(1-x/2)**2<=1-x)
check('mixedNull',sat,x==0,(1-x/2)**2==1-x)
check('positiveMarks',unsat,a>=-1,a<=1,b==Q(1,10),1-b+b*a<Q(4,5))
check('octet',unsat,x>=0,y>=0,Or(1+3*x<1,(z+y)/2<z/2))
check('minimum',unsat,x>=0,y>=0,w>=x,If(y<x,y,x)>If(y<w,y,w))
check('excess',unsat,p>0,q>0,p!=q,(p+q)**2<=4*p*q)
check('durationSame',sat,p==1,q==4,r==2,s==2,p*q==r*s,p+q!=r+s)
check('spatialSame',sat,p==4,q==1,r==8,s*2==1,p*q==r*s,p!=r)
check('metricTwin',sat,p==1,q==1,t==2,t>0,(p*t)*(q/t)==1)
check('boostGap',unsat,x<=Q(12001,1000),y>=Q(1396,100),x==y)
check('compositeRival',sat,a==3,b==a,x==2*a,y==2*a+1,x!=y)
check('armRatio',unsat,x>=0,y>x,(y+8)*(x+2)**2>=(x+8)*(y+2)**2)
check('twoCosts',unsat,a>0,b>0,c>0,d>0,c>=1,d>=2*b,c+d<2*b+1)
check('phaseBound',unsat,a>0,b>0,x>0,x<=1,y>0,y<=1,1-x*y>(1-x)+(1-y))
check('chainMean',unsat,a>=0,b>=0,x>=a,y>=b,x*y<a*b)
check('refine',unsat,a>0,a<1,b>=0,b<=a*a,c>=0,c<=a,c*(b+3*c)>4*a*a)
# Find a cheaper state on every width through 12 for the center-group static problem.
for n in range(1,13):
    f=[Int('s'+str(j)) for j in range(n)]
    path=[1]+f+[1]
    energy=Sum([If(j==0,0,1) for j in f]+[If(i==j,0,3) for i,j in zip(path,path[1:])])
    check('cheaper'+str(n),unsat,*[And(i>=0,i<3) for i in f],energy<min(6,n),logic='QF_LIA')
    if n==6:check('degenerate',sat,energy==6,*[x==0 for x in f],logic='QF_LIA')
