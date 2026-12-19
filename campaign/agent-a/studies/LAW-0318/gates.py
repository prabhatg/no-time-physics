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
def lin(n,out,*a):check(n,out,*a,logic='QF_LIA')
for N in (2,3,4,5,6):
    e=list(combinations(range(N),2));x=[Int('p%d'%i) for i in range(len(e))]
    div=[Sum([k*(int(s==i)-int(t==i)) for k,(s,t) in zip(x,e)]) for i in range(N)]
    inside=[Bool('set%d'%i) for i in range(N)]
    gauss=[d==int(i==0)-int(i==N-1) for i,d in enumerate(div)]
    # No directed path iff there is a separating cut with no outgoing changed flux.
    blocked=[If(And(inside[i],Not(inside[j])),k<=0,If(And(inside[j],Not(inside[i])),k>=0,True)) for k,(i,j) in zip(x,e)]
    lin('path%d'%N,unsat,*gauss,inside[0],Not(inside[-1]),*blocked)
    lin('flow%d'%N,sat,*gauss)
    lin('same_env%d'%N,unsat,*gauss,*[d==0 for d in div])
    b=[Bool('w%d'%i) for i in range(N)]
    shadow=lambda i,j:And(b[i],b[j],*[Not(b[k]) for k in range(N) if k not in (i,j)])
    lin('witness%d'%N,unsat,shadow(0,1)!=shadow(1,0))
a,b,c,d,e,f,g,h,k,l,m,p,q,r,s,t,u,v,w,x,y,z=Reals('a b c d e f g h k l m p q r s t u v w x y z')
check('matrix',unsat,x*x-(x-q)**2+(p+q-x)**2-(p-x)**2!=2*p*q)
check('uneven',sat,x==0,p==1,q==1,x*x-(x-q)**2!=p*q)
check('gauge',unsat,a-b+b-c!=a-d+d-c)
check('wilson',sat,a+b-c-d==1,c==0,d==0)
check('shift',unsat,x!=y,x*k==k*y,k!=0)
check('common_K',unsat,a<=c,b<=d,a==d+e-f,c==b+e-f,a!=c)
check('offset_rival',sat,a==c,b==d+1,b!=d)
check('work',unsat,(x+p)**2-(x+q)**2==(x+2*p-q)**2-(x+p)**2,p!=q)
check('hessian',unsat,k>0,b>0,a*b>=k*k,a-2*k*t+b*t*t<0)
check('contrast',unsat,l>0,k>=0,v>=0,v<=1,v*v<=4*a*(1-v*v),a*l<=2*k,v*v*(l+8*k)>8*k)
check('no_free_return',unsat,v==1,v*v<=4*a*(1-v*v))
check('center',unsat,r-l==x-(1-s)/2,r-s/4-(l+s/4)!=x-Q(1,2))
check('reflect',unsat,(-l+(s-1)/2-s/4+Q(1,2)-q)**2!=(l-s/4+q)**2)
check('raw_rival',sat,l==0,s==1,q==0,(-l+(s-1)/2+Q(1,2)-q)**2!=(l+q)**2)
check('period',unsat,(l-1+q+1)**2!=(l+q)**2)
check('echo',unsat,a*((x+f)**2+(x-f)**2-2*x*x)!=2*a*f*f)
check('nonquadratic',sat,a==1,x==1,f==1,a*((x+f)**4+(x-f)**4-2*x**4)!=2*a*f*f)
check('time',unsat,u*v==1,u*x*v*y!=x*y)
check('scale',sat,u==2,u*v==1,x==3,y==4,u*x*v*y==x*y,v*y!=y)
check('ratio',unsat,x*q==r*a,y*q==r*b,x*b!=y*a,q>0)
check('unequal_delay',sat,x==2*a,y==b,a==1,b==1,x*b!=y*a)
check('all_hidden',unsat,a*a+b*b==1,b!=0,a*a==1)
