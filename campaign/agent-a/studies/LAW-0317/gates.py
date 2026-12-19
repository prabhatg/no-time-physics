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
a,b,c,d,e,f,g,h,k,m,p,q,r,s,t,u,v,w,x,y,z=Reals('a b c d e f g h k m p q r s t u v w x y z')
def linear(name,out,*args):check(name,out,*args,logic='QF_LIA')
i,j,l,n,o,ph,ch,dq,flux,ii,jj=Ints('i j l n o ph ch dq flux ii jj')
linear('hub3',sat,i>=1,j>=1,l>=1,n>=1,o>=1,i+j==l+n+o,i+j==3)
for R in range(1,7):
    linear('sym'+str(R),sat if R==6 else unsat,i>=1,l>=1,2*i==R,3*l==R)
for N in [2,3,4,6,8]:
    linear('online'+str(N),unsat,i<=N,j>=N+1,i==j)
linear('gauss',unsat,flux-dq==i,l-flux==j,i+j!=l-dq)
linear('fork',unsat,i!=j,ii==i,jj==j,ii==jj)
linear('new_label',sat,i!=j,ii==i,jj==j)
linear('shared_energy_bad',unsat,i+j==4,i+j+1==4)
linear('same_mean',sat,i>=0,j>=0,i+j==4,i!=2,j!=2)
check('thresh',unsat,a*b>=0,a*b*x*(1-x)==m*m,a*b<4*m*m)
check('boost',unsat,k*t==1,(k*a-k*f)*(t*b-t*g)!=(a-f)*(b-g))
check('fixed_frame',sat,k==5,t==Q(1,5),a==5,b==5,f==1,(k*a-f)*(t*b-f)<16)
check('label',unsat,x*x-u*x+v==0,x*x-w*x+z==0,(u-w)*x!=v-z)
check('factor',unsat,z*z==s*(s-4*k),(s-2*k-z)*(s-2*k+z)!=4*k*k)
check('unit',unsat,(a-d)**2+(b+c)**2+(c-b)**2+(d+a)**2!=2*(a*a+b*b+c*c+d*d))
check('visibility',unsat,r*r+t*t==1,(1+r)**2+t*t!=2*(1+r))
check('coherent_rival',sat,r==1,t==0,u==-1,v==0,(1+r)/2!=(1+u)/2)
check('marker',unsat,r>=-1,r<=1,t>=0,t<=1,Or(1+r*t<0,1+r*t>2))
for A,B in [(3,3),(4,4),(5,5),(25,1),(6,6),(10,10)]:
    possible=any(d*y==4 and (A-d)*(B-y)==4 for d in range(1,A) for y in range(1,B))
    check('mass%d_%d'%(A,B),sat if possible else unsat,i>0,j>0,i<A,j<B,i*j==4,(A-i)*(B-j)==4,logic='QF_NIA')
for A,B in [(5,5),(25,1),(6,6),(3,3)]:
    check('real%d_%d'%(A,B),sat if A*B>=16 else unsat,x>0,x<1,A*B*x*(1-x)==4)
for N in [3,4,5,6,7,8]:
    # Search a rational discriminant anywhere in the box (bounded equivalent square).
    from math import isqrt
    vals=sorted({d*y for d in range(2*N+1,4*N) for y in range(2*N+1,4*N)})
    D=[a*(a-4*N*N) for a in vals]
    check('rational'+str(N),sat if any(isqrt(d)**2==d for d in D) else unsat,Or(*[i*i==d for d in D]),i>0,i<16*N*N,logic='QF_NIA')
# Distinct unit-shell images, with the injection directed from large to small.
for A,B in [(1,1),(1,2),(2,3),(3,5)]:
    vs=Ints(' '.join('t%d'%z for z in range(2*B)))
    linear('inject%d%d'%(A,B),sat if A==B else unsat,Distinct(*vs),*[And(z>=0,z<2*A) for z in vs])
for K in range(1,6):
    xs=Ints(' '.join('z%d'%z for z in range(K)))
    check('shell%d'%K,unsat,Sum([z*z for z in xs])==1,
        Not(And(Sum([If(z!=0,1,0) for z in xs])==1, *[Abs(z)<=1 for z in xs])),logic='QF_NIA')
for K in [1,2,3]:
    check('dim%d'%K,unsat,i>=2,i**K==i**(K+1),logic='QF_NIA')
check('tensor',unsat,a*(c*x+d*y)+b*(c*z+d*w)!=c*(a*x+b*z)+d*(a*y+b*w))
check('shared',sat,a==1,b==0,c==0,d==-1,x==0,y==1,z==1,w==0,a*y+b*w!=x*b+y*d)
check('phase_loss',unsat,r*r+t*t==1,(1+r)**2+t*t+(1-r)**2+t*t!=4)
check('repair',unsat,r<1,r>=-1,a*a==1,a*a*(1+r)==2)
check('code',sat,r==1,t==0,a==1,a*a*(1+r)==2)
check('null',sat,r==-1,t==0,(1+r)**2+t*t==0)
