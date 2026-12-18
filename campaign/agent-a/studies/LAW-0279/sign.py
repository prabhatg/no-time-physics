from flint import arb as R,ctx
ctx.prec=144
def show(*x):print(*(e.str(9) if isinstance(e,R) else str(e) for e in x))
def A(t):
    lo=R(0)
    s=1
    agg=R(0)
    def prim(x):
        return (-(t-x).cosh()*x.cos()+(t-x).sinh()*x.sin())/2
    while lo<t:
        stop=(R.pi()/2 if lo==0 else lo+R.pi())
        hi=stop if stop<t else t
        agg+=s*(prim(hi)-prim(lo))
        lo=hi
        s=-s
    return agg
for n in [1,3,6,10]:
    t=R(n)
    a=A(t);mu=1-t.cos()
    show('T mean minimum absolute0.1 relative0.1',n,mu,100*a*a,100*(a/mu)**2)
import z3 as z
p,Q,V,D,J,F,U,W,S,C,H,N,B,E=z.Reals("p Q V D J F U W S C H N B E")
def check(label,*conditions,want=z.unsat):
    s=z.SolverFor("QF_NRA")
    s.add(*conditions)
    status=s.check()
    print(label,status)
    assert status==want
check('paired-trace',p+Q==0,p==Q,p!=0)
check('many-species',N>0,J==0,N*J>0)
check('variance-control',p+Q==0,p==Q,V>0,want=z.sat)
check('counterterm-control',J==0,B>0,B+J>0,want=z.sat)
check('two-characteristics',B>0,E>0,C>0,H>0,
      1000*B<79,1000*E>113,1000*C<22,1000*H>51,1000*B>78,1000*E<114,B*H==C*E)
check('nominal-common-speed',B>0,E>0,1000*B<79,1000*E>113,B*10>=9*E)
check('rest-gap',F>=z.Q(3,5),S<=z.Q(1,25),F-12*S<=0)
check('positive-band',N>0,B>0,E>0,C>0,H>0,J*N*B==1,V*N*C==1,V*J<0)
