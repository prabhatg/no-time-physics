"""Fixed-strain local spectroscopy versus the free oscillator network."""
import numpy as np
from math import sqrt,pi
def channels():
    e=np.sqrt([2.,5.,10.])
    gap=e[1:]-e[0]
    m=np.array([(1-1/sqrt(10))/25,3*(1+4/sqrt(20))/50])
    strength=m*((e[0]+e[1:])/2)**2
    return gap,m,strength
def calc(ward):
    gap,m,weights=channels()
    d=gap**2
    u=2*weights/gap**3
    if ward:u*=gap**4/24
    c=np.sqrt(u)
    C=sum(u)
    A=d@u
    mu2=np.prod(d)*C/A
    beta=np.prod(u)*np.diff(d)[0]**2/A**2
    return d,c,C,A,mu2,beta
if __name__=='__main__':
    gap,m,S=channels()
    print("gaps, raw, energy-weighted, ratios",*gap,*m,*S,m[0]/m[1],S[0]/S[1],gap[0]/gap[1])
    for ward in (False,True):
        d,c,C,A,D,beta=calc(ward)
        b=d*c
        print('Ward',ward,'u v C A',*c**2,C,A)
        print('pole range beta alpha',sqrt(D),1/sqrt(D),beta,4*beta/3)
        print('packing_Rmax_planck HR H_over_gap1 Gm_Rmin',sqrt(24*C),
              sqrt((5/sqrt(8))/(12*C)),sqrt((5/sqrt(8))/(12*C))/gap[0],(5/sqrt(8))/(24*C))
        L=np.diag(d)-np.outer(b,b)/A
        e,U=np.linalg.eigh(L)
        r=(b@U/A)**2
        assert np.allclose(e,[0,D],atol=1e-11) and np.allclose(C*r,[1,beta],atol=1e-11)
        for z in np.logspace(-4,3,80):
            F=np.linalg.inv(np.block([[np.diag(d+z),-b[:,None]],[-b[None,:],np.array([[A]])]]))[-1,-1]
            assert abs(F/(1/A+1/(C*z)+beta/C/(z+D))-1)<1e-10
        for detune in (-.01,.01):
            e=np.linalg.eigvalsh(np.diag(d)-np.outer(b,b)/(A*(1+detune)))
            print("detune, two masses squared",detune,*e)
            assert e[0]*detune>0
        # Equal wave speed, cylinder of coupled cells, compare all lattice modes.
        for N in (8,32,128):
            K=np.eye(N)-np.roll(np.eye(N),1,axis=0)
            ev=np.linalg.eigvalsh(np.kron(K.T@K,np.eye(2))+np.kron(np.eye(N),L))
            k2=4*np.sin(np.arange(N)*pi/N)**2
            assert np.max(abs(ev-np.sort(np.r_[k2,k2+D])))<1e-10
        print("80 static points and 8,32,128 periodic cells matched")
        # Rival differing only in gradient stiffness projected to the relative mode.
        for factor in (1.,.5):
            rel=np.array([-c[1],c[0]])/sqrt(C)
            K=np.eye(2)+(factor-1)*np.outer(rel,rel)
            assert np.linalg.norm(K@c-c)<1e-10
            print('gradient transfer v2 massive_range alpha',factor,sqrt(factor/D),4*beta/(3*factor))
        # Add inertia to h, retaining the third normal mode.
        for eta in (.01,.001):
            a=np.r_[1.,1.,1/sqrt(eta*C)]
            K=np.block([[np.diag(d),-b[:,None]],[-b[None,:],np.array([[A]])]])
            w=np.linalg.eigvalsh(a[:,None]*K*a[None,:])
            assert abs(w[0])<1e-9
            print('eta, finite and heavy frequencies',eta,*np.sqrt(w[1:]))
        print('IR coupling after doubling density at fixed R',.5)
