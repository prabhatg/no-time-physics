"""Independent Kirchhoff current-balance solve, normalized voltage units.
Each measurement block is converted into a shunt between physical nodes."""
import numpy as np
from circuit import line,F,N,norm,fmt,transfer,projection,templates,rms
from scipy.stats import norm as gaussian
def solve(l,b,invert=False,C=.3,access=5,G=.01,dt=0,delta=None):
    raw=np.loadtxt(f'line{l}.dat')
    L=np.empty((N,2,2),complex)
    for k,(i,j) in enumerate([(0,0),(1,0),(0,1),(1,1)]):
        L[:,i,j]=.9*(raw[:,2*k+1]+1j*raw[:,2*k+2])
    omega=2j*np.pi*raw[:,0]
    ports=np.eye(10)[:,:2]
    # A,B,0+,1+,2+,3+,0-,1-,2-,3-
    H=(G+.05*C*omega)[:,None,None]*np.eye(10)+ports@ports.T
    for v in [2,6]:
        dest=8-v if b else v
        for k,(x,y) in enumerate([(0,v),(1,v+1),(v,v+1),(v+1,v+2),(v+1,v+3),(v+3,v),(v+2,dest)]):
            delay=(dt if v==2 and k==0 else 0) if delta is None else delta[k+7*(v==6)]
            S=L*np.exp(-omega*(2*access+delay)/1000)[:,None,None]
            if invert and x==3 and y==4:
                S[:,0,1]*=-1
                S[:,1,0]*=-1
            I=np.eye(2)
            Y=(I-S)@np.linalg.inv(I+S)
            for i,a in enumerate([x,y]):
                for j,c in enumerate([x,y]):H[:,a,c]+=Y[:,i,j]
    V=np.linalg.solve(H,np.broadcast_to(2*ports,(N,10,2)))
    return (V[:,:2,:]-np.eye(2))*np.exp(-omega*2*access/1000)[:,None,None]
def test(l):
    p=line(l)
    for tee in [0,1]:
        worst=0
        for b in [0,1]:
            for flag in [False,True]:
                for dt in [0,2]:
                    y=solve(l,b,flag,.3*tee,5*tee,.01*tee,dt=dt)
                    z=transfer(p,b,tee,sign=(-1)**flag,delay=np.eye(14)[0]*dt)
                    worst=max(worst,np.max(abs(y-z)))
        print('nodal_agreement_below_2e-13',l,tee,worst<2e-13)
        assert worst<2e-13
    t=templates(p,True)
    for c,a in [(.2,5),(.25,5),(.35,5),(.4,5),(.3,3),(.3,7),(.3,10),(.3,15)]:
        u,v=[projection((solve(l,b,True,c,a)-solve(l,b,False,c,a))[:,1,0],t) for b in [0,1]]
        print('C_ps proj size power',l,fmt(c,a,u,v,gaussian.cdf(u/.01),gaussian.cdf(v/.01)))
    # Fixed pseudo-random manufacturing perturbations in ps, common to the two cases.
    d=np.random.default_rng(4240).uniform(-2,2,14)
    for scale in [.5,1,2,5,10]:
        h=solve(l,1,delta=scale*d)-solve(l,0,delta=scale*d)
        print('unpaired scale norm_all rms21 optimal_error_if_known',l,fmt(scale,norm(h),rms(h[:,1,0]),gaussian.sf(norm(h)/.02)))
    # ideal white noise is not assumed for the next bound.
    u=(t[1]-t[0])/norm(t[1]-t[0])
    sd=.01*sum(abs(u))
    z=(norm(t[1]-t[0])/2-.005*N**.5)/sd
    print('phase_aligned_circular_sd worst_mid_error',l,fmt(sd,gaussian.sf(z)))
    # One fixed unit-magnitude complex pattern times one *real* normal variate
    # rotated to have bounded per-I,Q standard deviations (not circular).
    sd=.01*sum(abs(u.real)+abs(u.imag))
    z=(norm(t[1]-t[0])/2-.005*N**.5)/sd
    print('box_correlated_sd worst_mid_error sweeps',l,fmt(sd,gaussian.sf(z),np.ceil((gaussian.ppf(.95)/z)**2)))
if __name__=='__main__':
    for l in [100,200]:test(l)
