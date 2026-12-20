"""Electric angular audit and unobserved recoil disk, in LAW-0359 units."""
import numpy as np
from math import sqrt,pi,cos,sin
def show(label,*vals):
    print(label,*('%.9f'%x for x in vals))
L=0.0656413936337
B=1.25114250128
d=(B-L)/2
k=sqrt(d*d-L*L)
def pair(E):
    x=(E*E+L*L-B*B)/(2*E)
    p=np.sqrt(x*x-L*L)
    return p,x,E-x
# Independent hard-ray sum, Cartesian arrays broadcast over E and phi.
def view(E,phi,N):
    p,x,y=pair(E)
    c,s=np.cos(phi),np.sin(phi)
    stable=[(x,p,0,0,1),(y,-p,0,0,-1)]
    new=stable[:1]+[(y*d/B,-p*d/B,r*k*c,r*k*s,-1) for r in (-1,1)]
    new.append((y*L/B,-p*L/B,0,0,1))
    assert sum(v[-1] for v in stable)==sum(v[-1] for v in new)==0
    for j in range(4):
        assert np.max(abs(sum(v[j] for v in stable)-sum(v[j] for v in new)))<1.e-10
    for e0,a0,b0,c0,_ in new:
        assert np.max(abs(e0**2-a0**2-b0**2-c0**2-L**2))<1.e-10
    def read(lines):
        A=H=0
        for e,a,b,f,q in lines:
            P,D=(a+1j*b,e-f) if N=='z' else (a-1j*f,e-b)
            A=A+q*P/D
            H=H+P**2/D
        return A,H
    return read(stable),read(new)
E=np.linspace(1.98,2.02,201)[:,None]
phi=np.linspace(0,2*pi,361)[None,:]
dA=[]
for N in 'zy':
    (a,h),(a1,h1)=view(E,phi,N)
    dA.append(np.abs((a1-a).real))
    show(N+' E2 phi0 oldAx newAx newA2 oldH newH',a[100,0].real,a1[100,0].real,a1[100,0].imag,h[100,0].real,h1[100,0].real)
    p,x,y=pair(E)
    b=k*B/(y*d)
    mu=np.sin(phi) if N=='z' else np.cos(phi)
    assert np.max(abs(a1.real-a.real-2*(p/y)*(b*mu)**2/(1-(b*mu)**2)))<1e-10
    if N=='z':
        assert max(abs((a1-a)[:,0]))<1e-10
        for extra in (0,.2):
            show('visible+unknown E2 lower upper',extra,h[100,0].real-extra,h[100,0].real+extra,h1[100,0].real-extra,h1[100,0].real+extra)
p0,x0,y0=pair(1.98);_,_,y1=pair(2.02)
f=(k*B/(y1*d))**2/2
lb=2*(p0/y0)*f/(1-f)
gap=np.min(np.maximum(*dA))
show('two-view analytical sampled robust analytic',lb,gap,lb-.04)
assert gap>=lb-1e-10 and lb-.04>.1
def sq(q):return q[0]**2-q[1:]@q[1:]
def grav(q):return (q[1]+1j*q[2])**2/(q[0]-q[3])
def disk(Q,m):
    return grav(Q),(sq(Q)-sum(m)**2)/(Q[0]-Q[3])
def split(Q,m,theta,u):
    W=Q[0]-Q[3]; C=(Q[1]+1j*Q[2])/W
    center,R=disk(Q,m)
    w=W*np.array([u,1-u])
    r=sq(Q)/W-sum(m*m/w)
    assert r>=-1e-12
    a=sqrt(max(0,r)*w[0]*w[1]/W)*complex(cos(theta),sin(theta))
    perp=w*C+np.array([a,-a])
    lead=(m*m+abs(perp)**2)/w
    T=np.column_stack(((lead+w)/2,perp.real,perp.imag,(lead-w)/2))
    assert min(T[:,0])>0 and max(abs(sum(T)-Q))<1e-10
    assert max(abs(np.array([sq(q) for q in T])-m*m))<1e-10
    value=sum(grav(q) for q in T)
    assert abs(value-center-r*np.exp(2j*theta))<1e-10
    assert abs(value-center)<=R+1e-10
    return value,T
Q=np.array([1.,.3,.4,.2])
for mass in ([0.,0.],[.1,.2]):
    m=np.array(mass)
    center,R=disk(Q,m)
    u=m[0]/sum(m) if sum(m)>0 else .5
    show('Q masses center radius interval',*m,center.real,center.imag,R,center.real-R,center.real+R)
    for theta in np.linspace(0,pi,181):
        value,T=split(Q,m,theta,u)
        assert abs(abs(value-center)-R)<1.e-10
    for theta in [0.,pi/4,pi/2]:
        value,T=split(Q,m,theta,u)
        show('axis Hplus Hcross ray1 ray2',theta,value.real,value.imag,*T.flat)
    if sum(m)>0:
        # Equal positive root on low-u side for half radius by bisection.
        l,h=0.,u
        for _ in range(60):
            t=(l+h)/2
            if sq(Q)-(m[0]**2/t+m[1]**2/(1-t))<R*(Q[0]-Q[3])/2:l=t
            else:h=t
        value,T=split(Q,m,.5,l if l else h)
        show('half-radius positive masses',abs(value-center),l)
        assert abs(abs(value-center)-R/2)<1e-10
    else:
        V,T=split(Q*.75,m,.5,u)
        U,H=split(Q*.25,m,.5+pi/2,u)
        assert abs(abs(V+U-center)-R/2)<1e-10
        show('half-radius massless four rays',abs(V+U-center))
        for deg in [0,10,20,45]:
            value,T=split(Q,m,deg*pi/180,u)
            assert abs(value.real-(center.real+R*cos(2*deg*pi/180)))<1e-10
            show('sector degrees lower upper plus',deg,value.real,center.real+R)
# A measured spin-two displacement gives a rest mass ceiling independent of direction.
for value in (0.,.4,.8,.8875):
    cap=sqrt(max(0,sq(Q)-(Q[0]-Q[3])*value))
    show('displacement rest-mass ceiling',value,cap)
assert abs(disk(Q,[sqrt(sq(Q))])[1])<1e-10
assert sum(grav(q) for q in [])==0
rng=np.random.default_rng(36024)
for _ in range(1000):
    p=rng.normal(size=(7,3))
    m=rng.uniform(.001,1,7)
    t=np.column_stack((np.sqrt(m*m+np.sum(p*p,axis=1)),p))
    C,R=disk(sum(t),m)
    assert abs(sum(grav(q) for q in t)-C)<=R+1e-10
print('mass shell / charge-neutral boundary / one-line / empty / 1000 ensembles passed')
