"""Exact rival and algebra checks. Use rational constants in SMT-LIB."""
from pathlib import Path
import z3 as z
Q=z.Q
queries=[];outcomes=[]
def test(label,*terms,witness=False,domain='QF_NRA'):
    s=z.SolverFor(domain)
    s.set(timeout=10000)
    s.add(*terms)
    queries.append('; '+label+'\n(reset)\n(set-logic '+domain+')\n'+s.sexpr()+'\n(check-sat)\n')
    r=s.check()
    outcomes.append(str(r));print(label,r,flush=True)
    if r==z.sat:
        m=s.model()
        print('witness',sorted((str(v),str(m[v])) for v in m))
        assert all(z.is_true(m.eval(t,model_completion=True)) for t in terms)
    assert str(r)==('sat' if witness else 'unsat')
    if witness:return m
def linear(label,*terms,witness=False):return test(label,*terms,witness=witness,domain='QF_LIA')
def run():
    d,n,m,l,r,i,j,u,v,x,y=z.Ints('d n m l r i j u v x y')
    linear('survival_after_fill',d>=0,n>=0,l>=0,r>=0,l+r>=d,n+1+l<=d,d-n+r<=d)
    linear('same_overflow_different_final',d>=1,m>=d,u>=0,v>=0,i>=0,j>=0,x>=0,y>=0,
        i<=d,j<=d,x<=d,y<=d,i+j+u+v==d+m,x+y+u+v==d+m,
        z.Implies(u>0,z.And(i==d,x==d)),z.Implies(v>0,z.And(j==d,y==d)),z.Or(i!=x,j!=y))
    linear('before_fill_distinct',d==3,m==2,i==2,j==3,x==3,y==2,i+j==d+m,x+y==d+m,i!=x,witness=True)
    linear('spill_exceeds_input',d>=0,n>=0,n<=d,l>=0,l<=1,n+l-z.If(n+l<=d,n+l,d)>l)
    linear('matched_paths',n>=0,d>n,n+1<=d,z.Or(d-(n+1)+1!=d-n,n+1!=(n+1)+0))
    linear('capacity_budget',d>=0,m>=0,n>=0,n<=2*d,n==d+m-u-v,u>=0,v>=0,m-u-v>d)
    linear('actuation_before_readiness',i>=0,i<=1,j==0,x==z.If(j==0,0,i),x==1)
    linear('order_without_guard',i==1,j==1,x==i,y==j,i+j==x+y,witness=True)
    # Local deterministic CHSH, with separation of inputs.
    a,b,c,e,f,g,h,k,s,t,p,q,X,Y=z.Reals('a b c e f g h k s t p q X Y')
    test('classical_CHSH',a*a==1,b*b==1,c*c==1,e*e==1,a*c+a*e+b*c-b*e>2)
    test('D4_ideal_gt2',a>0,4*a*a-2*a-1==0,8*a*a<=4)
    test('D4_loss_below2',a>0,4*a*a-2*a-1==0,s>0,s*s==8*a*a,684*s+138>=2000)
    test('loss_ledger',a>=-1,a<=1,684*(1+a)/2+684*(1-a)/2+50+95+171!=1000)
    # Equal fair marginals and equal energy do not fix phase or predictive performance.
    test('flat_D4_baseline_or_marker',a==Q(3,4),b==0,g==Q(3,4),p==(1+a)/2,q==(1+b)/2,
        p>q,g>=a,g>=b,witness=True)
    test('phase_kick_same_energy',a==Q(3,4),b==-a,g==Q(3,4),p==(1+a)/2,q==(1+b)/2,
        p+q==1,p!=q,witness=True)
    test('discharge_rival',a==Q(3,4),g==a,h==-a,g-h>1,h+1+g==1,witness=True)
    test('history_improves',a>0,8*a*a==1,a>=Q(3,8))
    test('one_arm_detuning',a>0,b>0,a!=b,(t+1)*a==t*a+b)
    test('energy_bound',p>=0,q>=0,X*X+Y*Y<=p*q,2*X>p+q)
    test('visibility_is_not_energy',p==1,q==1,X==0,Y==0,X*X+Y*Y<=p*q,2*X<p+q,witness=True)
    test('residual_capacity',p>=0,q>=0,X*X<=p*q,g==(p+q)/2,z.Or(X>g,-X>g))
    test('polarization',s==(a+b)*(a+b),t==(a-b)*(a-b),s-t!=4*a*b)
    test('deficit_sandwich',t>=0,t<=1,t*t+s*s==1,z.Or(2*(1-t)<s*s,1-t>s*s))
    test('even_odd_cell',p>=0,q>=0,g>=0,g*g==4*p*q,g>p+q)
    test('parity_cap',p>=0,q>=0,p+q==1,g>=0,g*g==4*p*q,g>1)
    # Local Cauchy determinant. Summing over all pairs yields the moment inequality.
    test('minor',a*a*c*c+b*b*e*e<2*a*b*c*e)
    test('finite_binomial_bound',a>=0,b>=0,b>0,a*b>=1,c>=b,c*a<1)
    test('photon_energy',a>0,b>0,c>0,a==b+c,b*b-c*c==e*e,2*a*c!=a*a-e*e)
    test('receiver_mass',p>0,q>0,(p+q)*(p+q)-q*q!=p*p+2*p*q)
    test('retarded_order',p>0,q>p,g>q,t>0,t<1,z.Or(q*q-t*t*p*p<=0,
        p*p-t*t*p*p>=q*q-t*t*p*p,q*q-t*t*p*p>=g*g-t*t*p*p))
    test('actuator_swap',p==Q(5,3),a==Q(3,4),X==a*p,Y==-a*p,X*X==Y*Y,X!=Y,witness=True)
    test('tidal_divergence',z.Or(t*k*k*a-k*k*t*a!=0,-t*k*t*a+k*t*t*a!=0))
    test('tidal_freedom',k==0,t==1,a==1,k*k*a==0,k*t*a==0,t*t*a!=0,witness=True)
    Path('queries.smt2').write_text(''.join(queries))
    Path('expected.log').write_text(''.join(s+'\n' for s in outcomes))
if __name__=='__main__':run()
