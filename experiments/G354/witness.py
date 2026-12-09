"""Sixteen finite preparations. All outputs are dimensionless model readings."""
import math
from functools import lru_cache
import numpy as np
from scipy.linalg import expm
from scipy.integrate import quad
from numpy.polynomial.legendre import leggauss

X=np.array([[0,1],[1,0]],complex);Z=np.diag([1.,-1.]);Y=np.array([[0,-1j],[1j,0]])
I=np.eye(2);ket=np.array([1.,0.],complex)
nodes,weights=leggauss(12)
@lru_cache(None)
def unit(x,z,mode):
    h=x*X+z*Z;a=math.hypot(x,z)
    if mode:return expm(-.5j*h)
    return math.cos(a/2)*I-1j*(math.sin(a/2)/a if a else .5)*h
def run_spin(hist,tilt,gain,mode):
    psi=ket.copy();phase=0.
    for x,y,c,n,k,s,_,_ in hist:
        angle=.31+.26*s;phase+=angle
        a=angle*(1+gain*n);e=tilt*n
        psi=unit(a*math.cos(e),a*math.sin(e),mode)@psi
    sy=np.vdot(psi,Y@psi).real;sz=abs(psi[0])**2-abs(psi[1])**2
    error=max(abs(sy+math.sin(phase)),abs(sz-math.cos(phase)))
    return phase,sy,sz,error

def clocks(h,w,mode):
    p,y,z,e=run_spin(h,.45,0.,mode)
    return math.cos(p),y,.5+.44*y,run_spin(h,0.,0.,mode)[3],max(max(v[:2]) for v in h)

def standards(h,w,mode):
    p,y,z,e=run_spin(h,.03,0.,mode)
    _,_,_,e2=run_spin(h,.30,0.,mode)
    _,_,_,e3=run_spin(h,0.,.18,mode)
    return e,e2,e3,float(e2<=.01),sum(.31+.26*v[5] for v in h)/(2*math.pi)

def relativity(h,w,mode):
    tau=lab=kick=echo=0.;old=0.
    for x,y,c,n,k,s,_,_ in h:
        # Same momentum magnitude for the two post-contact rest masses.
        mass=1+.45*k;momentum=(y-x)*.8;energy=math.hypot(mass,momentum)
        v=momentum/energy;dt=abs(1/v);lab+=dt
        tau+=math.sqrt(dt*dt-1) if mode else mass/abs(momentum)
        kick+=abs(momentum-old);old=momentum
        echo+=math.exp(math.atanh(v)) if mode else (energy+momentum)/mass
    return tau,lab-tau,math.cos(.29*tau),kick,echo/len(h)

def field(h,w,mode):
    fields=np.zeros(w);work=0.;flux=0.;initial=h[0][6]
    for x,y,c,n,k,s,mask,mat in h:
        old=fields.copy();fields[min(x,y)]-=k*(y-x)
        if mode:
            delta=np.array([((mat>>j)&1)-((initial>>j)&1)+int(j==y)*k-int(j==1) for j in range(w+1)])
            independent=np.cumsum(delta)[:-1]
            # Renewing the medium exchanges charge with an external local reservoir.
            assert mat.bit_count()+k==initial.bit_count()+1 and np.max(abs(fields-independent))<1e-9
            fields=independent
        work+=np.dot(old,fields-old)+.5*np.dot(fields-old,fields-old)
        flux+=fields[min(x,y)]
    potential=-sum(fields)
    return fields[0],.5*np.dot(fields,fields),potential,flux,work

def color(h,w,mode):
    u=I.astype(complex);refinit=h[0][6]
    def edge(edge,mask):
        n=(mask>>(edge+1))&1
        return unit(.65*(1-n),1.3*n,mode)
    # Reference edge 0->1 closes the route at home.
    u=edge(0,refinit)@u
    for x,y,c,n,k,s,mask,mat in h:
        m=edge(min(x,y),mat);u=(m if y>x else m.conj().T)@u
    q=unit(.9,0.,mode)
    return np.trace(u).real/2,(abs(np.trace(u))**2-1)/3,np.trace(q@u@q.conj().T@u.conj().T).real/2,abs(u[1,0])**2,np.trace(q.conj().T@u).real/2

def flavors(h,w,mode):
    def appearance(sign,energy,post=False):
        psi=ket.copy()
        for x,y,c,n,k,s,mask,mat in h:
            occ=(mat>>x)&1 if post else n
            u=unit(.65/energy,-.71/energy+sign*(.16+1.4*occ),mode)
            psi=u@psi
        return abs(psi[1])**2
    p=appearance(1,1.);a=appearance(-1,1.)
    return p,a,p-a,appearance(1,1.65),appearance(1,1.,True)-p

def therm(h,w,mode):
    initial=h[0][6];end=h[-1][7]
    occ=lambda m,i:(m>>i)&1
    gain=sum(occ(end,i)-occ(initial,i) for i in range(1,w+1))
    dipole=sum(i*(occ(end,i)-occ(initial,i)) for i in range(1,w+1))
    changes=(end^initial).bit_count()
    contacts=sum(v[5] for v in h)
    # A thermal reset protocol: fixed gap 1 and inverse temperature 1.3.
    # Site flip likelihood NLL under the i.i.d. Gibbs reference (changes only).
    pe=1/(1+math.exp(1.3))
    surprisal=sum(-math.log(pe if occ(end,i) else 1-pe)+math.log(pe if occ(initial,i) else 1-pe) for i in range(1,w+1))
    return gain,dipole,changes,contacts,surprisal

def interference(h,w,mode):
    # The two paths of an independent phase probe rotate each material tag by
    # different angles. A revisit addresses the original tag coherently.
    angles=[0.]*(w+1);visfresh=1.;phase=0.
    for x,y,c,n,k,s,_,__ in h:
        a=(1 if y>x else -1)*(.42+.69*s);angles[x]+=a
        visfresh*=math.cos(a/2);phase+=.17*(k-n)
    coherence=1.+0j
    for a in angles:
        coherence*=np.vdot(ket,unit(a,0.,True)@ket) if mode else math.cos(a/2)
    vis=coherence.real
    return vis,vis-visfresh,.5+.5*vis*math.cos(phase),.5+.5*vis*math.sin(phase),(1+abs(coherence)**2)/2

def gravity(h,w,mode):
    R=lambda j:6.+j
    def pot(r,mask,c,pos):
        return -.055*(sum(((mask>>j)&1)/max(r,R(j)) for j in range(1,w+1))+c/max(r,R(pos)))
    init=h[0][6];t0=dtid=delay=rod=impulse=0.
    for x,y,c,n,k,s,mask,mat in h:
        # Quasi-static snapshots after contact, prior to propagation.
        f=lambda r:pot(r,mat,k,x)-pot(r,init,1,1)
        lo,hi=sorted([R(x),R(y)])
        # Exact integral of shell potential on one bond, no interior shell.
        mid=(lo+hi)/2
        if mode:integral=quad(f,lo,hi)[0]
        else:
            enclosed=sum(((mat>>j)&1)-((init>>j)&1) for j in range(w+1) if R(j)<mid)+k*(R(x)<mid)-(R(1)<mid)
            coeff=-.055*enclosed;const=f(mid)-coeff/mid
            integral=coeff*math.log(hi/lo)+const*(hi-lo)
        t0+=f(R(0));dtid+=f(R(x))-f(R(0));delay-=2*integral;rod-=integral;impulse+=f(lo)-f(hi)
    return t0,dtid,delay,rod,impulse

def cosmology(h,w,mode):
    # Dust and radiation energies in a unit comoving volume at a_emit=1.
    a=1.;dust=1.6;rad=.65;age=distance=work=0.
    for x,y,c,n,k,s,_,__ in h:
        move=.12*(c-k);dust-=move;rad+=move
        an=a*math.exp(.065+.025*n);const=rad*a
        def H(t):return math.sqrt(dust/t**3+const/t**4)
        def integ(power):
            f=lambda z:1/(z**power*H(z))
            if mode:return quad(f,a,an)[0]
            return (an-a)/2*sum(wt*f((an+a)/2+(an-a)*u/2) for u,wt in zip(nodes,weights))
        age+=integ(1);distance+=integ(2)
        rnew=rad*a/an;work+=rad-rnew;rad=rnew;a=an
        assert min(dust,rad)>0 and abs(dust+rad+work-2.25)<1e-10
    return age,a-1,distance,a*a*distance,work

FNS=[clocks,standards,relativity,field,color,flavors,therm,interference,gravity,cosmology]
