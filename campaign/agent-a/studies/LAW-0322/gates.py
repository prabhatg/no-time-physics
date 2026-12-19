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
from itertools import combinations
def graph(n,prefix):
    e={(i,j):Bool(f'{prefix}{i}{j}') for i,j in combinations(range(n),2)}
    def count(cond):return Sum([If(b,1,0) for b in cond])
    trans=[Implies(And(e[i,j],e[j,k]),e[i,k]) for i,j,k in combinations(range(n),3)]
    depth={(i,j):count(And(e[i,k],e[k,j]) for k in range(i+1,j)) for i,j in e}
    hist=[count(And(e[k],depth[k]==r) for k in e) for r in range(n-1)]
    chains=[count(And([e[t[i],t[i+1]] for i in range(r-1)]) for t in combinations(range(n),r)) for r in range(4,n+1)]
    return e,trans,hist,chains
for n in range(4,7):
    a,u,h,c=graph(n,'a');b,v,k,d=graph(n,'b')
    frozen=[]
    if n==6:
        for E,p in [(a,(1,3,5,0,2,4)),(b,(1,3,4,0,5,2))]:
            frozen += [E[i,j]==(p[i]<p[j]) for i,j in E]
    check('orders'+str(n),sat if n==6 else unsat,*u,*v,*[x==y for x,y in zip(h,k)],Or([x!=y for x,y in zip(c,d)]),*frozen,logic='QF_LIA')
x,y,z,p,q,r,s,k,b,c,d,a,f,t,h=Reals('x y z p q r s k b c d a f t h')
L=1+a+(1+a)*b+(1+a+(1+a)*b)*c+d+(1+a+d)*p+(1+a+(1+a)*b+d+(1+a+d)*p)*f
R=1+a+(1+a)*b+(1+a+d)*c+d+(1+a+(1+a)*b)*p+(1+a+(1+a)*b+d+(1+a+(1+a)*b)*p)*f
check('factor',unsat,R-L!=((1+a)*b-d)*((1+f)*p-c))
check('same',unsat,a==b,b==c,c==d,d==p,p==f,a!=0,R<=L)
check('mismatch',sat,a==Q(-1,10),b==a,c==a,p==a,f==a,d==Q(-1,20),R<L)
check('equilibrium',unsat,x>0,y>0,k>0,x*k*y!=y*k*x)
check('meanWork',sat,p==Q(1,2),x==1,y==4,(x+y)**2>4*x*y)
check('bias',unsat,b>=0,k>=0,k<=1,Or(b*k<0,b*k>b))
check('mixed',unsat,b==0,b*k!=0)
check('invert',sat,k==Q(1,4),b==-1,(1-b*k)/2<(1-b)/2)
check('sum',unsat,(x*x-y*y)**2+(2*x*y)**2!=(x*x+y*y)**2)
check('paired',sat,x==Q(1,2),y==Q(-1,2),(x+y)**2==0,x-y==1)
check('offset',unsat,(x+s)-(y+s)!=x-y)
check('passive',unsat,x<=1,y<=1,x+y-x*y>1)
check('memory',sat,x==Q(3,4),y==2*x*x-1,2*x-y>1)
check('dyadic',unsat,s>=x*x,k>=2*s-1,k<2*x*x-1)
check('intermediate',unsat,k==2*x*x-1,x*x!=(1+k)/2)
check('halfstep',sat,x==Q(2,3),y==-x,2*x*x-1==2*y*y-1,x!=y)
check('exposure',unsat,x>0,y>0,x*y==1,x==2,y!=Q(1,2))
check('ruler',sat,x==2,y==1,p==1,q==2,x*y==p*q,y!=q)
check('mass',unsat,t!=0,(4*t)**4!=256*t**4)
check('color',unsat,k>=0,k<=1,s>=0,s<=1,k*s>k)
check('entropy',unsat,x>=0,y>=0,k>=0,k<=1,x+y==1,(k*x+(1-k)*y)**2+(k*y+(1-k)*x)**2>x*x+y*y)
check('loss',sat,p==Q(1,2),k==Q(1,2),p*p+2*(1-p)*k>p*p)
check('dark',unsat,x>0,y==x,y>5*x)
