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
x,y,a,b,p,q,r,s,t,u,v,w,h,k,l,d,z=Reals('x y a b p q r s t u v w h k l d z')
check('cross',unsat,x<=a,y<=a,a>=0,b>=0,x*y<=a*b,x+y>a+b)
check('normalization',unsat,a>=0,b>=0,p>=a,q>=b,p*q<a*b)
check('power',unsat,u>=0,u<=1,u*u>1)
check('badstep',sat,u==2,u*u>1)
check('contact',unsat,(x+p+q+r)+(y+r)-(a+p+r)-(b+q+r)!=x+y-a-b)
check('jointcontact',sat,r==1,p==1,q==2,x==1,x+p+q+r!=x+p+q)
check('hidden',sat,a==Q(3,5),x==1+a/4,y==1-a/4,x>1,y<1)
check('coarse',sat,x==1,y==Q(1,3),2*(x*x+y*y)>(x+y)**2,4*x*y<(x+y)**2)
check('balance',unsat,p>0,q>0,p*q!=q*p)
check('stationary',unsat,p*a==q*b,p-p*a+q*b!=p)
check('freeze',sat,p==Q(1,3),q==Q(2,3),a==0,b==0,p*a==q*b)
check('expwork',unsat,t>=0,t<=1,a*t+b*(1-t)+a*(1-t)+b*t!=a+b)
check('work',unsat,y+(b+x-y)!=x+b)
check('cost',sat,x==1,b==8,y==4,y+(b+x-y)==x+b,a==6,a+(b+x-a)==x+b,a!=y)
check('ruler',unsat,a*((x+q)**2+(x-q)**2-2*x*x)!=2*a*q*q)
check('factor',sat,a==2,b==1,x==1,y==2,a*b==x*y,a!=x)
check('clock',unsat,x>0,p>0,p*p>=p*p+x*x)
check('loss',sat,p==Q(1,2),x==1,p*p+2*(1-p)*x>p*p)
check('dark',unsat,x==y,y>0,5*x>=27*y)
check('tilt',unsat,v*z>u*u,k>0,-k*v*z+k*u*u>=0)
check('color',unsat,a>0,b>0,t>0,(a+t-b)-(a-b)!=t)
i,j,k,l,n,m,z,o=Ints('i j k l n m z o')
check('gauss',unsat,i-j==n-m,Or(i+z-j!=n-m+z,i-j-z!=n-m-z),logic='QF_LIA')
check('crossed',unsat,i<j,k<l,Abs(i-l)<=1,Abs(j-k)<=1,Or(i!=k,j!=l,j!=i+1),logic='QF_LIA')
for lo in (-1,0):
    U=lambda x,y:And(x-y>=lo,x-y<=lo+1)
    check('height'+str(-lo),unsat,U(i,j),U(k,l),Or(Not(U(If(i<k,i,k),If(j<l,j,l))),Not(U(If(i>k,i,k),If(j>l,j,l)))),logic='QF_LIA')
    check('hop'+str(-lo),sat,U(i,j),U(i+1,j),j==0,logic='QF_LIA')
for size in (4,6,8,10):
    L=[Int('z%d'%j) for j in range(size-1)]
    inc=[L[0]]+[b-a for a,b in zip(L,L[1:])]+[-L[-1]]
    ok=[Or(t==-(j%2),t==1-(j%2)) for j,t in enumerate(inc)]
    check('charge%d'%size,unsat,*ok,Sum(inc)!=0,logic='QF_LIA')
    check('ambiguous%d'%size,sat,*ok,L[0]==1,L[-1]==1,logic='QF_LIA')
check('tilt2',unsat,p>=0,q>=0,a>=b,x<=y,(p*a*x+q*b*y)*(p+q)>(p*x+q*y)*(p*a+q*b))
check('positive_reversal',sat,x==1,y==2,a==Q(1,4),b==Q(1,2),a<1,b<1,(x*a+y*b)*2>(x+y)*(a+b))
check('product',unsat,p>=0,q>=0,a>=b,x>=y,p*a+q*x<p*b+q*y)
check('covariance',unsat,d+x*(-b*y)==-b*z,d!=-b*(z-x*y))
check('moment',unsat,a>0,b>0,p>0,q>0,(p+q)**2*a*b>(p*a+q*b)*(p*b+q*a))
check('reservoir',unsat,a+b==x+y,a!=x,y==b)
check('coupled',sat,a==1,b==Q(9,10),x==Q(1,5),y==Q(1,10),a>b,x>y,(a+9*x)<(9*b+y))
