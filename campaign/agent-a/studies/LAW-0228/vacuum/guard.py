"""Conservative distinguishability for two dust-vacuum regulators."""
from flint import arb as A,ctx
import z3 as z
ctx.prec=192
def show(*xs):print(*(x.str(11) if isinstance(x,A) else x for x in xs))
def Phi(t):return (-t/A(2).sqrt()).erfc()/2
y=A('.7210138631'); C=y/A('.685')
V=A('.1230803430709','4e-14')
N=V/A('1.1776e-61')**4
eps=1/N.sqrt()
u=A('.716')
v=4*A.pi()/3*(u-3*(1-(-u).exp())+A('1.5')*(1-(-2*u).exp())-(1-(-3*u).exp())/3)
assert v>V
T=C/(1+A('1.5')*u)**2
show('future volume floor at .716, total density floor',v,T)
def prove(label,*cond):
    solver=z.SolverFor('QF_NRA')
    solver.add(*cond)
    assert solver.check()==z.unsat
    print(label,'unsat')
r,p,l,k,h,a,m,w,x=z.Reals('r p l k h a m w x')
def clip(r,k):return z.If(r<0,0,z.If(r>k,k,r))
prove('jump viability',k>=0,z.Or(clip(r,k)<0,clip(r,k)>k))
prove('without upper contact',p>=0,r>a,l>=0,w==p+r+l,w<=a)
prove('after upper contact',p>=k,r>a-k,l>=0,w==p+r+l,w<=a)
prove('debt projection',r<0,k>=0,clip(r,k)!=0)
prove('expansion control',x>=0,m>=0,k>0,k*h*h==m+x,2*k*r==-3*m,2*r< -3*h*h)
prove('distinguishing record',a>0,k>a,p<0,w>a,
      z.Or(clip(p,k)>a/2,w<=a/2))
J=A(10)**20
eta=A('1e-8')
def event(S,threshold,n=2048):
    s=S*A('.9')
    delta=S/10
    k=(1+s)*T
    b=k-threshold
    assert b>eta
    dt=delta/J
    # Error for an interval in a centered, scaled Poisson increment.
    e=(4*10**6+100)/(N*dt).sqrt()+20*(-A(49)**2/3).exp()
    mesh=(J+1)*e+2*J*(-eta**2/(2*dt)).exp()
    assert mesh<A('1e-80')
    # A lower bound uses only grid crossing by the reversed Brownian
    # increments. Account for possible negative excursions of the Poisson driver.
    poisson=J*(-eta**2/(2*(dt+eps*eta))).exp()
    assert poisson<A('1e-80')
    def mass_fn(c,x):
        return Phi(x/delta.sqrt())-Phi((x+2*c)/delta.sqrt())
    L=b-eta
    start=threshold
    end=A(2)
    width=(end-start)/n
    low=up=A(0)
    old=mass_fn(L,start)
    prev=Phi(-(y+start)/s.sqrt())
    for i in range(1,n+1):
        q=start+width*i
        cur=mass_fn(L,q)
        weight=Phi(-(y+q)/s.sqrt())
        low+=(cur-old)*weight
        up+=(cur-old)*prev
        old,prev=cur,weight
    assert low>0 and up-low<A('.001')
    return low-mesh-poisson,k
for S in map(A,['.1','.5','1']):
    for a in map(A,['.05','.10','.20']):
        low,k=event(S,a)
        show('S, threshold, moving wall floor, lower chance',S,a,k,low)
        if S==1 and a>A('.09') and a<A('.11'):
            assert low>A('.05')
            show('primary BF on alarm, lower',1+98*low)
delta=A('.025')
dt=delta/J
e=(4*10**6+100)/(N*dt).sqrt()+20*(-A(49)**2/3).exp()
cost=(J+1)*e+4*J*(-eta**2/(2*(dt+eps*eta))).exp()
assert cost<A('1e-80')
k=(2-delta)*T
for threshold in ['.1','.05','.02','.01','.001']:
    q=A(threshold)
    down=2*Phi((q+eta)/delta.sqrt())-1
    up=2*Phi((q-k+eta)/delta.sqrt())
    cap=down+up+cost
    p=Phi(q-y)
    assert p>e and q<k and q<2*y
    bf=(1+98*(p-e))/(1+98*cap)
    show('a, discard upper, retained normal comparator, BF lower',q,cap,p,bf)
    assert (bf>10)==(threshold=='.001')
