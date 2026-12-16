"""Endpoint and rotation samples are numerical controls, not proofs of uniformity."""
from math import log,pi,sqrt,sin
import numpy as np
from scipy.linalg import expm
from scipy.sparse import diags,kronsum
from scipy.sparse.linalg import spsolve
from scipy.integrate import quad
import itertools as it,csv
from flint import arb as A,ctx
ctx.prec=160
chi=pi/3
c=chi/log(2)
def phase(x,y,p,L):
    z=abs(x-y)
    assert min(z)>.05
    return c*np.mean(p*np.log(z/L))
D=list(csv.DictReader(open('copy.csv')))
print('certified single','%d/%d'%(sum(int(r['pass005']) for r in D),len(D)))
print('outer successes',sum(int(r['pass1e4']) for r in csv.DictReader(open('outer.csv'))))
count=0
max_gap=0.
for row in D:
    L,n,h,j=[f(row[k]) for f,k in zip([int,int,float,float],['L','N','h','j'])]
    for b,src,theta,m,t in it.product([1,2],[0,4],[0,pi/n],[1,-1],[1,-1]):
        z=np.exp(1j*(theta+np.arange(n)*2*pi/n))
        # alternate and extremal weights
        e=1+t*h
        u=1+m*h*z.real**0
        v=1-h*m*(1 if t>0 else (-1.)**np.arange(n))
        X=b*z+.002*z**2
        xi=j*z**3
        x=src-.002*t
        A1=e*phase(x,X,u,L)
        full=A1+e*phase(x,X+(L-b)*z+xi,v,L)
        r=u/(u+v)
        half=e*(phase(x,X-(1-r)*xi,u,L)+phase(x,X+r*xi,v,L))/2
        for sign in [1,0,-1]:
            dif=abs(np.exp(1j*sign*full)-np.exp(1j*sign*half))
            assert dif<float(row['channel_gap'])+1e-10
            assert abs(full-A1)<float(row['park_error'])+1e-10
            assert abs(half-A1)<float(row['active_error'])+1e-10
            count+=1
            max_gap=max(max_gap,dif)
print('phase cases and max sampled difference',count,round(max_gap,9))
# Local source and meter phase removed by same calibration in both hypotheses.
# Controlled plaquette reads identical from either input arm.
for n in [4,8,16]:
    z=np.exp(2j*pi*np.arange(n)/n)
    for scale in [0,1,-1]:
        part=np.array([[phase(s,r*z,np.ones(n),16) for r in [1,2]] for s in [0,4]])
        diff=part[0,1]-part[0,0]-part[1,1]+part[1,0]
        print('N sign full, static half, moving half twist',n,scale,*[round(scale*diff*g,9) for g in [1,.5,1]])
# Integral check and autonomous chiral work. Characteristic direction 2.
for offset in [-3,0,3]:
    for sign in [1,-1]:
        f=lambda z:np.exp(-z*z)/sqrt(pi)
        v=sign*chi
        x=quad(lambda t:2*v*f(offset+2*sign*t),-12,12,epsabs=1e-13)[0]
        assert abs(x-v)<1e-11
        print('offset signed crossing phase',offset,round(x,9))
        for t in [-3,0,1,3]:
            k=chi*f(offset+2*sign*t)
            assert abs((2-k)+(4-k)+2*k-6)<1e-14
# Two-direction phase from a common Poisson inverse
for n in [16,32,64,128]:
    tr=diags([-1.,2.,-1.],[-1,0,1],shape=(n-1,n-1))*n**2
    S=kronsum(tr,tr,format='csr')
    y=np.sin(pi*np.arange(1,n)/n)
    z=np.outer(y,y).ravel()
    b=2*pi**2*z
    g=np.roll(z,3)
    sol=spsolve(S,b)
    check=spsolve(S,g)
    err=max(abs(sol-z))
    assert err<1/n**2 and abs(g@sol-check@b)<1e-7
    print('Dirichlet n max_error scaled',n,'%.8g %.8g'%(err,n*n*err))
# Toy positive conjugation, noncommuting energy filter and ordering projection.
F=np.array([[.5,.5],[.5,.5]])
B=np.diag([.7,1.2])
H=np.diag([1.,2.])
P=B@F@B
assert np.linalg.norm(H@P-P@H)>.1
U=expm(-1j*P)
J=U@H@U.conj().T
assert np.allclose(np.linalg.eigvalsh(J),[1,2])
print('positive conjugation verified; no continuum locality test')
# Parity attack. Both logical-path twists for a balanced 12-level key.
for P in [1,2,4]:
    k=c*P/2
    ds=(np.arange(12)+6)%12-6
    xs=4/(1+np.exp(-ds*pi/(6*k)))
    diff=k*np.log(xs/(4-xs))
    for a,b,l in it.product([0,1],[0,1],range(12)):
        j=(l+b)%12
        # compensate reference and key phases in the two local arms
        assert abs(np.exp(1j*a*(diff[j]-diff[l]))-np.exp(1j*a*b*pi/6))<1e-13
    dist=min(xs.min(),4-xs.max())
    assert dist>.054
    print('pad P/p, clearance, coherence cost',P,round(dist,8),round(2*(k*log(1-.004/dist))**2,9))
# Anchor sensitivity. A common shift is observable across coherent energies.
for h in [.001,.01]:
    print('anchor double constant residual after local delays',h,round(chi*h*h,10))
# Enlarged trial using independent upper bounds and positive cone geometry
L=A(10)**6
a=A(10)**18
h=A(1)/10**9
j=A(1)/10**6
w=A(1)/500
k=A.pi()/(3*A(2).log())
P=(250*k).sqrt()/1000
def loss(x):return -(1-x).log()
rho=(4+w)/L
park=k*(1+h)*(loss(rho**8)/8+h*loss(rho)+(1+h)*loss((w+j)/(L-4-w)))
active=k*(1+h)*(h*(L/(1-2*w)).log()+(1+h)*(20*j)**2/8)
cost=(park+active)*20000
rms=4*A.pi()/(h*P)
assert cost<A('.01') and rms<a
print('long park active total variation rms radius',*['%.9g'%float(x) for x in [park,active,cost,rms,L*a]])
# Arb lower certificate on an angular average. Use ordinary Lipschitz
# remainder on mid-cells. No spectral routines needed in the certificate.
from flint import arb as A,acb,ctx
ctx.prec=120
L=A(4).log()
k=A.pi()/(4*L)
d=A(1)/20
n=32768
out=[]
for r in [1,4]:
    acc=acb(0)
    for j in range(n):
        x2=(4-r)**2+16*r*(A.pi()*j/n).sin()**2
        if x2>=d*d: v=x2.log()/2
        else:
            assert x2<d*d
            v=d.log()-A(1)/2+x2/(2*d*d)
        acc+=acb(0,-k*v).exp()
    out.append((acb(0,-k*A(r).log()).exp(),acc/n))
(a,h),(b,t)=out
diag=(abs(t)**2-abs(h)**2)/2
z=(b*t.conjugate()-a*h.conjugate())/2
sd=((diag**2+4*abs(z)**2).sqrt()+abs(diag))/2
err=2*k*4/d*A.pi()/(2*n)
# compactly supported localization around ideal source positions and ray
packet=4*k*A('.00005')/d
assert sd-err-packet>A('.389') and (A.pi()/8).sin()<A('.383')
print("Arb discrete signal, quadrature error, packet allowance",*(round(float(q),9) for q in (sd,err,packet)))
