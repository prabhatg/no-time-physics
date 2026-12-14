"""Post-score audit. Full occupied-rail coupling blocks and Fourier-tail check."""
from timed import solve, transit
from score import V
from scipy.linalg import expm
import numpy as np
from scipy.integrate import quad
from scipy.special import dawsn, roots_legendre

# 5 channel x 4 rails x 2 tag. Check gauge, reversal and occupied-sector sign.
def internal(sign,eta,undo):
    S=np.zeros((40,40))
    R=np.zeros_like(S)
    a,b=np.arctan(3.),np.arctan(2.)
    eye=np.eye(8)
    def write(g,i,j,Q):
        g[8*i:8*i+8,8*j:8*j+8]=Q
        g[8*j:8*j+8,8*i:8*i+8]=-Q.T
    for first,second,bit,index,o in [(S,R,2,1,1),(R,S,1,2,sign)]:
        tag=eye.copy()
        for i in range(4):
            if i&bit:
                y=np.sqrt(1-eta**2)
                tag[2*i:2*i+2,2*i:2*i+2]=[[eta,-y],[y,eta]]
        angle=o*np.pi/6
        U=np.eye(4)
        U[1:3,1:3]=[[np.cos(angle),np.sin(angle)],[-np.sin(angle),np.cos(angle)]]
        write(first,index,0,a*tag)
        write(second,2+index,index,b*np.kron(U,np.eye(2))@(tag.T if undo else eye))
    return S,R
def final(A,B,t):
    if abs(t)>=1: return (expm(B)@expm(A) if t>0 else expm(A)@expm(B))
    if t<0: A,B=B,A
    return expm(B*abs(t))@expm((A+B)*(1-abs(t)))@expm(A*abs(t))
errs=[]
for sign in [1,-1]:
    for eta in [0,.6,1]:
        for undo in [False,True]:
            A,B=internal(sign,eta,undo)
            v=np.zeros(40)
            v[:8:2]=.5
            phases=np.diag(np.exp(1j*np.arange(40)*1.2345))
            for t in [-2,-.75,-.25,0,.25,.75,2]:
                W=final(A,B,t)
                w=(W@v).reshape(5,4,2)
                p=(abs(w)**2).sum(axis=(1,2))
                direct=transit(10,.25,1.,0)[:,9+int(4*t)]
                assert min(w[3:,0,0])>=-1e-12
                C=(abs(w[3:,1])**2-abs(w[3:,2])**2).sum()
                E=(1 if undo else eta)*np.sqrt(3)/4*(p[3]+sign*p[4])
                Q=final(phases@A@phases.conj().T,phases@B@phases.conj().T,t)
                errs.append([np.max(abs(p-direct)),abs(C-E),np.max(abs(Q@phases@v-phases@W@v)),np.max(abs(W.T@W-np.eye(40)))])
            if sign==-1: print('tag, undo, S-first separated C',eta,undo,C)
print('max channel, rail, gauge and reversal errors',np.max(errs,axis=0))
assert np.max(errs)<1e-10
# Independent tag-only interference calibration
for eta in [0,.6,1]:
    t=np.array([[eta,-np.sqrt(1-eta**2)],[np.sqrt(1-eta**2),eta]])
    a=np.array([1.,0])
    print('eta, positive port, undone',eta,np.linalg.norm(a+t@a)**2/4,np.linalg.norm(a+t.T@t@a)**2/4)
for label in ['bare','A','B']:
    case=(label,8,.35,1,-1,0,1)
    a=solve(case,2**18,1/64,.03125,27.)
    print('common shift',label,max(abs(a-V[case])))
    assert max(abs(a-V[case]))<1e-7
# Independent continuum integral at coincident centers for point and slab.
# A smoothed step differs from a sharp step only over [-L,L].
# Compare the probability INSIDE the allowed K interval, subtract from norm.
s,r=.18,.24
sig=np.hypot(s,r)
beta=r*r/sig**2
g=s*r/sig
norm=(2*g*g/np.pi)**.25
u,wt=np.polynomial.legendre.leggauss(80)
K,WK=roots_legendre(512)
Z,WZ=np.polynomial.hermite.hermgauss(32)
a,b=np.arctan(3),np.arctan(2)
A=np.zeros((5,5))
B=A.copy()
A[1,0]=B[2,0]=a
B[3,1]=A[4,2]=b
A=A-A.T
B=B-B.T
step=np.sqrt(.72)
def check(L,beta):
    grid=np.r_[(u-1)/2,(u+1)/2]
    nodes=L*grid
    weight=L*np.r_[wt,wt]/2
    amplitude=np.array([final(A,B,t)[3,0] for t in grid])
    assert min(amplitude)>-1e-12
    base=np.where(grid>0,step,0.)
    corr=weight*norm*np.exp(-(g*nodes)**2)*(amplitude-base)
    total=.36+sum(weight*norm**2*np.exp(-2*(g*nodes)**2)*(amplitude**2-base**2))
    allowed=0
    for z,w in zip(Z,WZ):
        W=z*sig*np.sqrt(2)
        lo,hi=-13-beta*W,3+(1-beta)*W
        k=(lo+hi)/2+(hi-lo)/2*K
        t=k/(2*g)
        half=norm*step/g*(np.sqrt(np.pi)/2*np.exp(-t*t)+1j*dawsn(t))
        FT=half+np.exp(1j*np.outer(k,nodes))@corr
        allowed+=w/np.sqrt(np.pi)*(hi-lo)/2*(WK@abs(FT)**2)/(2*np.pi)
    return total-allowed
for n in [512,1024,1536]:
  K,WK=roots_legendre(n)
  print("nodes",n)
  for L in [0,.03125,.125,.5]:
    print('continuum L, negative mass',L,check(L,beta)+check(L,1-beta))
