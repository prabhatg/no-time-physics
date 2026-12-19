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
n,g,h,k=Reals('n g h k')
psd=[a>=0,c>=0,a*c>=b*b]
check('full',unsat,*psd,a==1,b==1,c==0)
check('dust',unsat,*psd,a==1,b==1,c<1)
check('minimax',unsat,*psd,a<=1+e,b>=1-e,c<=e,3*e<1)
check('attain',sat,*psd,3*a==4,3*b==2,3*c==1)
check('fixed',unsat,*psd,a==1,b>=1-e,c<=e,e<=1,(1-e)**2>e)
check('infrared',unsat,*psd,a<=1+q*k,b>=1-q*k,c<=q*k,3*q*k<1)
check('oriented',sat,*psd,a==1,b==1,c==1)
check('selfContact',sat,*psd,a==1,b==1,c==k,k==1)
check('cross',unsat,((r+s+u)**2+(t+s)**2-r*r-t*t-(s+u)**2-s*s)!=2*(r*s+r*u+t*s))
check('saddle',unsat,q>0,q*y==r,q*x+q*y==-t,Or(q*x!=-(r+t),q*y!=r))
check('twoReadings',unsat,g>0,g*(r+t)==g*(s+u),g*r==g*s,Or(r!=s,t!=u))
check('clockAlone',sat,g==1,r==1,t==0,s+u==1,s>0,u>0,r!=s)
check('rulerAlone',sat,g==1,r==s,r==1,u==-1,t==0,t!=u)
check('scale',sat,g==1,k==2,r==1,t==1,g*r==k*s,g*t==k*u,r!=s)
check('detune',sat,t==0,u==-1,(1+2*t)**2==(1+2*u)**2,1+t!=1+u)
check('massOnly',sat,r==0,t==1,y==r,x==-r-t,x!=0)
check('ledger',unsat,g>0,r==0,t==0,x==-g*(r+t),y==g*r,Or(x!=0,y!=0))
check('gauge',unsat,b-a==n,b+(p-n)-a!=p)
check('annihilate',unsat,r==1,t==Q(-1,2),r*r+2*r*t!=0)
check('pole',unsat,x>=0,y*(1+3*x)==x,y>=Q(1,3))
check('tower',unsat,r>0,g*r>=4,2*r-g*r*r> -2*r)
check('slope',unsat,x>=0,(1+3*x)**2-x*(1+3*x)-x<=0)
check('vacuumMix',unsat,a==0,a*c>=b*b,b!=0)
check('orientation',sat,r==1,t==1,u==-1,t+u==0,(t-u)**2>0)
check('history',sat,a==1,b==2,c==3,d==4,a+d==b+c,a!=b)
check('focus',unsat,r>0,a>0,e>=0,r*(c-b)==-a*e,c>b)
check('negative',sat,r==6,a==1,10*e==-1,r*(c-b)==-a*e,c>b,b==Q(1,3))
check('area',sat,5*x==2,100*e==1,2*x*x-2*e>0)
check('birkhoff',unsat,d-c==b-a+p-q-k*(b**3-a**3)/3,b-d+p-k*b**3/3!=a-c+q-k*a**3/3)
check('shell',unsat,d-c==-2*e+p-q,(a-d+p)-(a-c+q)!=2*e)
check('emCost',sat,r==6,p*r==Q(4,25),10*e==1,c==4,d-c==-2*e+p,(c-d)<2*e)
check('bind',unsat,r*(a-b)==s,r*r*(a*a-b*b)!=2*s*r*a-s*s)
check('redshift',unsat,r<s,e>0,(r-2*(a+e))*(s-2*a)>=(r-2*a)*(s-2*(a+e)))
check('stiff',unsat,z>=0,y*(1+3*z)==z,x==-y+z/(1+3*z)**2,x!=-3*y*y)
