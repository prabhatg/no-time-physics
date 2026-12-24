"""First moment from the derivative of the soft mixed-component vertex."""
from vertex import *
def calc(v,step):
    p=wave(v)
    n=P(p)[1:];n/=np.linalg.norm(n)
    A=tt(p);B=tt(p,pi/2)
    # Keep the orthogonal TT leg parallel at first order. The change of
    # projector is normal to the TT space and cannot add a basis phase.
    def probe(x):
        q=-wave(v-x)
        u=P(q)[1:];u/=np.linalg.norm(u)
        R=np.eye(3)-np.outer(u,u)
        D=R@B[1:,1:]@R
        D-=R*np.trace(D)/2
        H=np.pad(D,((1,0),(1,0)))
        return current(p,q,A,H)[0,1:]
    J=np.array([(probe(step*d)-probe(-step*d))/(2*step) for d in np.eye(3)])
    cross=np.array([J[1,2]-J[2,1],J[2,0]-J[0,2],J[0,1]-J[1,0]])
    spin=cross/(-2*s(p)[0])
    target=n*np.roll(C(p)[1:],1)*np.roll(C(p)[1:],2)
    small(spin-target,3e-7)
    return spin,s(p)[1:]/(-s(p)[0])
def angle(w):return np.degrees(np.arctan2(w[1],w[0]))
rng=np.random.default_rng(464)
for v in rng.uniform(-2.6,2.6,(60,3)):calc(v,1e-5)
out('60 spinning packets matched the predicted component factors within 3e-7')
for z in [1.,.5,.25,.125]:
    v=z*np.array([pi/2,pi/3,0.])
    h,b=calc(v,1e-5)
    a1,b1=calc(v,5e-6)
    small(h-a1,2e-8)
    out('scale, spin angle, walk angle, difference, norm',z,angle(h),angle(b),angle(b)-angle(h),np.linalg.norm(h))
for beta in [.2,.6,.8]:
    gam=1/np.sqrt(1-beta**2)
    E=1.;S=2.
    y=beta*S/E
    small(S/gam+y*gam*beta*E-gam*S)
    small(-beta*S+y*E)
    out('continuum beta shift Jz',beta,y,gam*S)
for x in [pi/2,pi/4,.01]:
    v=np.array([0.,0.,x])
    p=wave(v)
    # Lorentz boost on the incidence null covector. Compare the transport charge.
    beta=.6
    gam=1.25
    y=g@P(p)
    Z=np.array([[gam,-beta*gam,0,0],[-beta*gam,gam,0,0],[0,0,1,0],[0,0,0,1.]])
    q=2*np.arcsin((g@Z@y)*a/2)/a
    small(m2(P(q)))
    mis=np.linalg.norm(g@s(q)-Z@g@s(p))/abs(s(p)[0])
    out('pitch k, charge boost fractional norm residual',x,mis)
