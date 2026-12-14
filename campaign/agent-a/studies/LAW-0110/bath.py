"""Thermal characteristic functions including free rotations and timing labels."""
import field
from field import *
from mobile import modes
from follow import coupling
from scipy.linalg import expm
def trace(am,bm,phase,r):
    z=r*np.exp(-1j*phase)
    q=np.sum(np.log1p(-r)-np.log(1-z)-.5*abs(am-bm)**2*(1+z)/(1-z))
    return np.exp(q+1j*np.vdot(bm,am).imag)
def test_oscillator():
    f,w=table('oscillator','cut ratio a b real imag error')
    for size in [32,64,112]:
        n=np.arange(size)
        a=np.diag(np.sqrt(n[1:]),1)
        for r in [0.,.35,.7]:
            p=r**n;p/=sum(p)
            for g1,g2,t1,t2 in [(.42,-.23,1.15,2.47),(.5,0.,5.1,5.4),(-.3,.4,1.4,1.4)]:
                def mat(g,t):return expm(-1j*t*(np.diag(n)-g*(a+a.T)))
                def state(g,t):return g*(1-np.exp(-1j*t)),g*g*(t-np.sin(t))
                u,m=state(g1,t1);v,l=state(g2,t2)
                res=trace(np.array([u]),np.array([v]),np.array([t1-t2]),np.array([r]))*np.exp(1j*(m-l))
                raw=(mat(g1,t1)*mat(g2,t2).conj()).sum(axis=0)@p
                w([size,r,g1,g2,res.real,res.imag,abs(raw-res)])
                if size==112:assert abs(raw-res)<1e-11
    f.close()
def packet(env,rule,L):
    omega=field.line(L)[0]
    cache=[]
    for k in range(-16,18):
        ge=[geo(*env,k,i) for i in bits]
        C,z,st=map(np.array,zip(*(branch(L,r,i,T,rule,None) for i,r in enumerate(ge))))
        tau=np.array([2/r[1] for r in ge]);D=np.array([r[1] for r in ge])
        cache.append((C,z,st,tau,D,ge[0][0]))
    return cache
def score(theta,cache,L):
    W=weights(1)
    omega=field.line(L)[0]
    r=np.exp(-omega/theta) if theta else np.zeros_like(omega)
    thermal_energy=h*(omega@(r/(1-r)))
    stamps=[];proj=[];R=[]
    energy=0
    for n,(C,z,s,tau,D,M0) in enumerate(cache):
        amp=z*W[n]/2
        stamps.append(tau)
        energy+=thermal_energy*(D@(W[n]**2/4))
        gram=np.empty((4,4),complex)
        gains=[]
        for i in bits:
            for j in bits:
                gram[i,j]=trace(C[i],C[j],(D[i]-D[j])*T*omega,r)
            gains.append(trace(C[i],np.zeros_like(C[i]),(D[i]-D[0])*T*omega,r))
        proj.append(amp*W[n,2]*np.exp(1j*M0*T/h)*gains)
        R.append(amp[:,None]*amp.conj()[None,:]*gram)
    stamps=np.array(stamps);proj=np.array(proj)
    out=[]
    for width in [np.inf,.1,.01,.001,.0001]:
        def tag(s):return np.exp(-((s[:,None]-s[None,:])/width)**2/8)
        rho=sum(tag(x)*y for x,y in zip(stamps,R))
        joint=sum(a.conj()@tag(x)@a for a,x in zip(proj.T,stamps.T))
        assert abs(np.trace(rho)-1)<1e-8 and min(np.linalg.eigvalsh(rho))>-1e-8
        assert abs(joint.imag)<1e-9 and 0<=joint.real<=1+1e-9
        out.append((rho,joint.real,energy))
    return out
def run():
    test_oscillator()
    L=1024
    env=(.02/128,10,.75,1.)
    data,_=modes(L,(.05,.05),(1000,1000));field.line=lambda n:data
    f,w=table('bath','coupling theta width rule neg common thermal_added purity improvement')
    p=(1+control(env,1))/2
    for law in ('fixed','gap'):
        with coupling(env,law):
            prep={rule:packet(env,rule,L) for rule in ('active','plus','minus')}
            for theta in [0,1,5,20,80]:
                res={rule:score(theta,v,L) for rule,v in prep.items()}
                for j,width in enumerate([np.inf,.1,.01,.001,.0001]):
                    blind=tuple(p*x+(1-p)*y for x,y in zip(res['plus'][j],res['minus'][j]))
                    for name,(rho,c,en) in [('active',res['active'][j]),('blind',blind)]:
                        w([law,theta,width,name,neg(rho),c,en,np.trace(rho@rho).real,neg(rho)-neg(blind[0])])
    f.close()
if __name__=='__main__':run()
