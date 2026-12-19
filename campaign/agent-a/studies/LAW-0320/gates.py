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
check('kinetic',unsat,2*x*y-x*x-y*y!=-(x-y)**2)
check('work',unsat,a*((x+q)**2-x*x)!=2*a*x*q+a*q*q)
check('curvature',unsat,a*((x+1)**2+(x-1)**2-2*x*x)!=2*a)
check('zero_gain',sat,x==1,y==2,a==1,b==Q(1,2),a*x==b*y)
check('variance',unsat,x==y+z,q*q*x-q*q*y!=q*q*z)
check('source_work',sat,q==Q(13,100),a==1,b==2,x==q*q,a+x!=a,b+x-a-x==b-a)
check('tangent',unsat,z>0,z*z*y*y-2*w*y*z+w*w!=(z*y-w)**2)
check('eliminate',unsat,d*x==c,y==a-b*x,d*y!=a*d-b*c)
check('pole',sat,d==1,e==2,w==1,d*w!=e*w)
check('trial',unsat,z>0,w>0,(2*r-r*r*z)*z*w>w)
check('heat2',unsat,a>0,b>0,w>0,v>0,(w+v)**2*a*b>(w*a+v*b)*(w*b+v*a))
check('heat_strict',sat,a==1,b==2,w==1,v==1,(w+v)**2*a*b<(w*a+v*b)*(w*b+v*a))
check('gauss_hop',unsat,((x-a)-x)**2!=a*a)
check('shared_kick',unsat,a>0,b>0,Or((a-b)**2>=a*a+b*b,(a+b)**2<=a*a+b*b))
check('opposite',sat,a==1,b==1,(a-b)**2==0,a*a+b*b>0)
check('miscalibration',sat,a==1,b==Q(11,10),Q(121,100)*a*a==b*b)
check('closure',unsat,x!=y,q!=0,a==b,a+q*x*p==b+q*p*y,p!=0)
check('degenerate',sat,x==y,x==1,p==Q(1,2),p*p+p*p==p,x*p==p*y)
check('dilation',unsat,x**2+y**2==x,x==1,y!=0)
check('commute',unsat,a+c==b+d,a-b!=d-c)
check('compression',sat,a==Q(1,2),b==Q(1,3),c==Q(1,4),d==Q(5,12),a+c==b+d,a!=b)
check('echo',unsat,x*x+y*y==1,(1-(1-p)*x)**2+((1-p)*y)**2!=p*p+2*(1-p)*(1-x))
check('metricloss',unsat,x>0,p>0,p*p>=p*p+x*x)
check('locked',sat,x==1,y==1,t==3,(x-y)*t==0)
# Spectral rival including the two inverse moments.
U=Reals('u1 u2 u3 u4 u5');V=Reals('v1 v2 v3 v4 v5')
criteria=[Sum([t*Q(o**max(0,k),o**max(0,-k)) for o,t in enumerate(U,1)])==Sum([t*Q(o**max(0,k),o**max(0,-k)) for o,t in enumerate(V,1)]) for k in [-2,-1,0,1]]
check('moments',sat,*criteria,*[u*80==r for u,r in zip(U,[1,0,54,0,25])],*[v*80==r for v,r in zip(V,[0,16,0,64,0])],Sum([U[o-1]*Q(4,o*o) for o in (1,3,5)])==Q(2,5))
for N in (4,6,8,10,12):
    occ=[Int('x%d'%i) for i in range(N)];alt=[Int('y%d'%i) for i in range(N)]
    half=[And(v>=0,v<=1) for v in occ+alt]+[Sum(occ)==N//2,Sum(alt)==N//2]
    diff=[Sum(occ[:i])-Sum(alt[:i]) for i in range(1,N)]
    separate=Or(*[x!=y for x,y in zip(occ,alt)])
    check('separate%d'%N,unsat,*half,separate,*[d==0 for d in diff],logic='QF_LIA')
    check('uniform%d'%N,sat,*half,separate,Sum(diff)==0,logic='QF_LIA')
    check('binary%d'%N,unsat,*half,separate,Sum([2**j*v for j,v in enumerate(diff)])==0,logic='QF_LIA')
    X=[Real('s%d'%j) for j in range(N)]
    check('exit%d'%N,unsat,*[t>=0 for t in X],Sum(X)==0,Or(*[t>0 for t in X]),logic='QF_LRA')
check('volume_bond',unsat,a>0,b>0,a*b*(x*y)!=a*x*(b*y))
check('uniform_shift',unsat,s*s==1,16*((x+q-s/4)**2-(x+q)**2)!=1-8*s*(x+q))
check('visible',unsat,d!=0,e!=0,e*e*(a+d)==e*e*a)
check('stagger_control',sat,a==1,b==1,d==Q(1,4),a+d+b-d==a+b,a+d!=a)
check('crossing',unsat,j>0,m>0,j*(j+1)*r==4*m,j*(j+1)*r/2!=2*m)
check('lapse',sat,v==1,w==2,v<w,1/v>1/w)
def fuse(x,y,t):
    return And(x>=0,y>=0,t>=0,x+y>=t,x+t>=y,y+t>=x,(x+y+t)%2==0)
J,I,T=Ints('spin source line')
for level in (1,2):
    check('string%d'%level,sat,J==level,I==J,T==0,fuse(I,J,T),fuse(J,0,J),logic='QF_LIA')
    check('broken%d'%level,sat,J==level,I==J,T==0,fuse(I,J,0),fuse(T,0,T),logic='QF_LIA')
    check('bad%d'%level,unsat,J==level,I!=J,fuse(I,J,0),logic='QF_LIA')
check('tilt',unsat,k>0,v*z>u*u,-k*v*z+u*k*u>=0)
check('redistribute',unsat,x<0,x+2*y==0,y<=0)
check('contact',sat,v==1,w==2,c==-1,q==1,v<w,(Q(1,2)+c)*q*q*v>(Q(1,2)+c)*q*q*w)
check('factorization',sat,a==1,n==4,b==2,m==2,a*n==b*m,n!=m)
check('copy',unsat,v>0,w==v,5*w==27*v)
check('relic_rival',sat,v==5,w==27,5*w==27*v)
