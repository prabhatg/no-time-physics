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
a,b,c,d,e,f,g,h,i,j,k,l,m,n,p,q,r,s,t,u,v,w,x,y,z=Reals('a b c d e f g h i j k l m n p q r s t u v w x y z')
for N in range(2,9):
    L=Ints(' '.join('L%d'%d for d in range(N)))
    J=Ints(' '.join('J%d'%d for d in range(N)))
    charge=[L[d]-L[d-1] for d in range(N)]
    out=[charge[d]+J[d-1]-J[d] for d in range(N)]
    check('gauss%d'%N,unsat,Or(*[out[d]!=(L[d]-J[d])-(L[d-1]-J[d-1]) for d in range(N)]),logic='QF_LIA')
    check('total%d'%N,unsat,Sum(out)!=Sum(charge),logic='QF_LIA')
    check('current%d'%N,sat,*[Q>=0 for Q in J],J[0]==1,J[1]==0,*[v==0 for v in L],out[1]==1,logic='QF_LIA')
check('record',unsat,a*a+b*b==1,(a*x)*(a*y)+(b*x)*(b*y)!=x*y)
check('discard',sat,a==0,b==1,x==1,a*a*x*x!=x*x)
check('work',unsat,b>0,x==0,b*(x+s/2)**2==b*x**2,s**2==1)
check('balance',unsat,b*((x+Q(1,2))**2+(x-Q(1,2))**2-2*x*x)!=b/2)
check('shell',sat,x==Q(1,4),(x-Q(1,2))**2==x*x)
check('hop',unsat,Or(a==c,b==d),a==1,b==0,c==0,d==1)
check('escape',sat,a==1,b==0,c==0,d==1,a+b==c+d)
check('reflection',unsat,(-l+(s-1)/2-s/4+Q(1,2)-q)**2!=(l-s/4+q)**2)
check('residual',unsat,s*s==1,a/2*(l+q-s/4)**2-(a/2*(l+q)**2-(a+b)*s*l/8)!=(b-a)*s*l/8-a*s*q/4+a/32)
# L=1 sea complements to (-1,-2,-1,-2) and all sites swap occupations.
check("site_rival",sat,a==1,b==2,c==1,d==2,(a+c)/8+9*(b+d)/8-(a+b+c+d)/8!=(a+b+c+d)/2)
check('control',unsat,a==b,b==c,c==d,a-b+c-d!=0)
check('peak',unsat,p>1,p*q>1,p*r>1,p*p*q*r==1)
check('strict',unsat,a>0,b>0,c>a,d>=b,(a+b)**2*a*b>=(c+d)**2*c*d)
check('stagger',sat,a==1,b==1,c==Q(1,4),a+c+b-c==a+b,a+c!=a)
check('adjacent',unsat,x+y==0,y+z==0,x!=z)
check('parity',unsat,a==b,c==d,a<c,d<b)
check('gain',unsat,a>0,b>0,c>0,d>0,(a*b)*(c*d)!=(a*d)*(b*c))
check('alias',sat,a==1,b==2,c==Q(1,2),a*c!=a,a*c*b==a)
check('clock',unsat,t>0,a*t==p,b*t==q,a*q!=b*p)
check('exposure',sat,t==1,a==1,b==1,p==a*t,q==b*t*2,a*q!=b*p)
check('unknown_g',sat,a==1,n==1,g==1,r==2,n*r*(g/r)**2*(a*r)==n*g*g*a,n*r/(a*r)==n/a,a*r!=a)
check('volume',unsat,(d+a)/2+(b+c)/2!=(d+a+b+c)/2)
check('schur',unsat,l>0,r>0,a>0,b>0,k>0,(k/(l*a))*(k/(b*r))*(l+b)*(r+a)!=(k/(a*b))*(1+b/l)*(1+a/r)*k)
check('wind',unsat,a/2*((-1+s/2)**2-1)+c-(a/2*(s/2)**2+c)!=-a*s/2)
check('width',unsat,m>0,r>0,a>0,b>a,m/(r*b)>=m/(r*a))
check('equal_count',sat,r==48,a==8,b==12,t==Q(3,2),u==1,r*a*t==r*b*u,t!=u)
