from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from rows import rows,B,P
from flint import arb as A, ctx, arb_poly as Poly, arb_series as Series
from math import factorial as fac
import z3 as z
ctx.prec=480
def show(name,*v):
    print(name,*[e.str(14) if isinstance(e,A) else e for e in v])

def moments(n):
    M=[P/(k+1) for k in range(n+1)]
    for a,U,y,H,j,h in rows:
        C=2*H
        D=2*(H-y)
        assert h==0 and 0<a<U<1
        for k in range(n+1):
            M[k]+=j*(U**(k+1)*y**3-3*a*D/2)/(k+1)
            D=(U**(k+1)*y-a*C/2)/(k+1)
            C=D+a*C
    return [w/B for w in M]
N=256
K=36

ctx.prec=640
M=moments(K+4)
show('moments',M[2],M[3],M[4])
lo,hi=A('.9801'),A('1.0201')
eps=hi/10000
ctx.cap=N+5
inv=1/(2-A(1).sinh())
der=(A(1).cosh()-A(1).sinh())*inv
def base(s):
    return sum((-s/4)**i*M[i+3]/(fac(i)*fac(i+1)) for i in range(K))+A(0,'1e-60')
def target(b,e):
    B=A(b)
    N,K,R={1:(48,24,10),40:(108,18,21),240:(256,20,52 if e==-1 else 18)}[b]
    h=e
    S=Series([A(h**(i//2))/fac(i+1) if i%2==0 else 0 for i in range(N+5)])
    C=Series([A(h**(i//2))/fac(i) if i%2==0 else 0 for i in range(N+5)])
    g=Series([(S[i+1]-C[i+1])*h for i in range(N+4)])/S
    assert g[1].overlaps(-A(1)/3)
    z0=A(0 if h==1 else 1)
    H=(g*(B*z0/4)).exp()/S
    m=1/B
    delta=eps if h==1 else A('.021')
    w=delta*B*der/4
    Y=B*hi/4
    amp=M[2]*B*inv*(m+w+z0*B*der/4).exp()
    tail=amp*Y**N/fac(N)/(1-Y/(N+1))
    terms=amp*Y.exp()*(m**K/fac(K)+w**R/fac(R))
    show('b, sign, tail, finite powers',b,e,tail,terms)
    assert tail+terms<A('1e-13')

    for mass in [0,1]:
        gen=H*Series([A(0),-A(mass)/B]).exp()
        a=B**2/12
        v=[A(mass),a]
        total=A(0)
        for i in range(N):
            # Evaluate the polynomial coefficient of sigma^i at Z=z0.
            value=v[0] if h==1 else sum(v)
            direct=-B*(B/4)**i*gen[i+1]/fac(i)
            assert value.overlaps(direct)
            total+=value
            last=[A(0)]+v+[A(0),A(0)]
            v=[(4*h*(j+1)**2*last[j+2]-mass*last[j+1]-3*a*last[j])/
                (4*(i+1)*(i+2+2*j)) for j in range(len(v)+1)]
        true=total+A(0,(tail/M[2]).upper())
        show("wave coefficients matched, mass, count, center value with tail",mass,N,true)
        assert true.rad()<A('1e-12')
    a=[-B*(B/4)**i/fac(i) for i in range(N)]
    power=[M[k+2]*(-1/B)**k/fac(k) for k in range(K)]
    pol=[]
    for j in range(R):
        val=Poly([])
        for k in range(K):
            # Keep each spectral moment outside all cancellations at sigma=1.
            q=Poly([a[i]*H[i+1-k] if i+1>=k else 0 for i in range(N)])
            val+=q(Poly([1,1]))*power[k]
        pol.append(val*((B/4)**j/fac(j)))
        H=H*g
    def evaluate(s,y):
        d=s-1
        dz=y if e==1 else y+d
        r=A(0)
        for c in reversed(pol):
            r=r*dz+c(d)
        return r+A(0,(tail+terms).upper())
    return evaluate
def budget(b):
    l=A('1.02')
    a=A(b)**2/12
    p=1+a*l**2
    e=4*a*(1+a*l**4/4)
    r=hi/4
    j=1
    while True:
        f=e**j*(r**(2*j-1)/(fac(2*j-1)*fac(2*j))+p*r**(2*j)/(fac(2*j)*fac(2*j+1)))
        q=e*r*r/((2*j)*(2*j+1)**2*(2*j+2))
        if q<1 and f*M[2]/(1-q)<A('.00001'): break
        j+=1
        assert j<500
    show('b, depth kept, tail',b,j-1,f*M[2]/(1-q))
    return f*M[2]/(1-q)
for b in (1,40,240):
    err=budget(b)
    for e in (-1,1):
        f=target(b,e)
        v=f(A(1),A(0))
        show('b,sign,center F and D',b,e,v,v/base(A(1))-1)
        box=None
        bins=512
        for i in range(bins):
            s=(lo+(hi-lo)*i/bins).union(lo+(hi-lo)*(i+1)/bins)
            d=f(s,A(0).union(eps))/base(s)-1
            box=d if box is None else d.union(box)
        show('aperture D bounds',box.lower(),box.upper())
        for s in [lo,hi]:
            show("endpoint D at rest",s,f(s,A(0))/base(s)-1)
        if b==1: assert box>0
        if b==40: assert (box<-14 if e==1 else box>-1)
        show('iteration absolute D error cap',err/(M[3]-M[4]*hi/8))
for Q in (24,32):
    q=A(Q)
    b=240
    ideal=A(1)/(Q+3*b+1)
    err=A.pi()**2/(100**2*(q-1)**2)+4*(26*(-A(25)).exp()).sqrt()/(q-1)
    k=q.sqrt()-1
    err+=(-5*k).exp()/(2*k)+A('.002')/(q-1)+A('.00001')
    show("Q, heat-projected floor, finite detector floor",Q,ideal,ideal-err)
    assert ideal-err>A('.0012')
u,v,t=z.Reals('u v t')
sol=z.Solver()
sol.add(u>v,v>0,(u+v)*(u-v)==1,(u-v)/(u+v)**2!=(u-v)**3)
assert sol.check()==z.unsat
print('matched heat Gaussian factor unsat')
sol=z.Solver()
sol.add(t>=0,t<=1,u>=24,u<=32,v*(u+t+720)==1,v<z.Q(1,753))
assert sol.check()==z.unsat
print('mode floor unsat')
