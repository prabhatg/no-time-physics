from z3 import *
from pathlib import Path
import sys
def check(name,want,*args,logic='QF_NRA'):
    s=SolverFor(logic);s.set(timeout=20000);s.add(*args)
    f=Path('smt',name+'.smt2')
    if '--write' in sys.argv:f.write_text(s.to_smt2())
    # SMT parser expands let binders. Names of printer-generated temporaries are immaterial.
    old=parse_smt2_string(f.read_text())
    new=parse_smt2_string(s.to_smt2())
    assert len(old)==len(new) and all(eq(x,y) for x,y in zip(old,new)),name
    out=s.check()
    print(name,out)
    assert out==want
    if out==sat:
        m=s.model()
        assert all(is_true(m.eval(a,model_completion=True)) for a in [*args,*old])
        witness=f.with_suffix('.model')
        if '--write' in sys.argv:
            vs=sorted(z3util.get_vars(And(*args)),key=str)
            witness.write_text(''.join(f'(define-fun {z} () {z.sort()} {m.eval(z).sexpr()})\n' for z in vs))
        # Replace declarations by archived ground definitions, including algebraic roots.
        ground=witness.read_text()+'\n'.join(z for z in f.read_text().splitlines() if not z.startswith('(declare-fun'))
        terms=parse_smt2_string(ground)
        assert len(terms)==len(old) and all(is_true(simplify(t)) for t in terms),name
a,b,c,d,e,f,x,y,z,r,s,t,u,v,p,q=Reals('a b c d e f x y z r s t u v p q')
h,k,m,g,w,L=Reals('h k m g w L')
def D(t,x,a,b,c):return t*c-2*x*b-2*(t*t-x*x)*a
def fourth(t,x,a,b):return 3*(t*t-x*x)*a+6*x*b
check('productRule',unsat,b==a*x+t*h,c==2*t*a+2*x*h,D(t,x,a,b,c)!=0)
check('cubicRule',unsat,b==a*x+t*h,d==3*(t*t+x*x)*a+6*t*x*h,d!=fourth(t,x,a,b))
check('fourthIndependent',sat,t==1,x==0,a==1,b==0,c==2,D(t,x,a,b,c)==0,d==0,d!=fourth(t,x,a,b))
check('twoUnresolved',sat,D(1,0,h,k,r)==0,D(-1,0,h,k,r)==0,k!=0)
check('threeUnique',unsat,D(1,0,h,k,r)==0,D(-1,0,h,k,r)==0,D(0,1,h,k,r)==0,Or(h!=0,k!=0,r!=0))
check('singularVertex',sat,t==0,x==0,D(t,x,a,b,c)==0,c!=0)
check('singularTime',unsat,t==0,x!=0,D(t,x,a,b,c)==0,b!=x*a)
check('blindShift',sat,a!=b,a-b==x-y,x!=a)
check('clockRank',unsat,(1+t+x)*(1+t-x)-(1-t-x)*(1-t+x)!=4*t)
check('reflection',sat,x==-y,x!=y,x*x==y*y)
check('mirrorOdd',unsat,fourth(t,x,a,b)!=fourth(t,-x,a,-b))
check('blindTime',sat,a==2,b==2,c==a,d==Q(6,5)*b,c==a,d!=b)
check('blindLength',sat,a==2,b==2,c==Q(6,5)*a,d==b,c!=a)
check('weylCount',unsat,k>0,a>0,b*k*k==a,b*k*k*x!=a*x)
check('freeDensity',sat,k==2,b*k*k==a,a==1,b!=a)
check('massAnchor',unsat,k>0,a>0,a*k*k==a,k!=1)
check('spurion',sat,k==2,a==1,b==3,c==k*k*a,d==k*k*b,c!=a,c*b!=0,c*b==a*d)
check('rectangle',unsat,k>0,k<1,x<=2,2-k*x<=0)
check('minor',unsat,a>b,b>0,a*a<=b*b)
check('sameHeat',sat,a>0,b>0,c>0,d>0,a+b==c+d,a*b!=c*d)
check('flatPair',unsat,a+b==Q(1,2),a>b,a<=Q(1,4))
check('tail',unsat,a>=0,b>=0,2*b<=a,m<=2,m>0,m*b>a)
g2=Q(116801,1966356);g3=Q(86037099923,2409226563744)-Q(4187165845,200768880312)
g4=Q(8449345593795985,7720202696111313408)
check('window',unsat,m>0,m<=2,g2-m*g3-m*m*g4<=Q(1,40))
check('arbitraryShape',sat,a==1,b==3,c==3,d==1,a+b==c+d,a*c==b*d,a!=c)
check('hiddenTriplet',sat,a==1,b==8,h==Q(1,64),a*b>0,(a+h)*b!=a*(b+h))
check('pairReduction',unsat,a+b==0,c*a+d*b!=0,c==d)
check('biasSign',unsat,h>0,b>a,a>0,(a+h)*b<=a*(b+h))
check('singlet',unsat,k>0,a==k*Q(1,3)**3,a*27!=k)
check('quarticHidden',sat,a==1,b==-2,c==1,a+b+c==0,b+2*c==0,b+4*c!=0)
check('finitePulse',unsat,a+b+c==0,b+2*c==0,b+4*c==0,Or(a!=0,b!=0,c!=0))
check('detectorEnergy',unsat,x>0,y>0,z>0,a==x+y+z,a<=x+y)
check('chargeTransfer',sat,x==1,y==-1,x+y==0,x!=0)
