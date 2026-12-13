"""Hybrid mechanical, packet and line dynamics. All observer decisions are in readers.py."""
import numpy as np
from scipy.linalg import expm
from scipy.optimize import brentq
from functools import lru_cache

G=1.e-6
EP=1.e-8
T=48
sides=(1,-1)

def device(load,targets,poles,active,gauge):
    # Each row supplies the change of *outward* length. The final row is a proof mass.
    M=np.array([2.,1.,1+load,1.,1-load,1.,1.,1.,1.,.02])
    X=np.array([0,.5,1,-.5,-1,.25,.75,-.25,-.75,0])
    i=np.array([0,1,0,3,0,0,0,0,0])
    j=np.arange(1,10)
    D=np.eye(10)[j]-np.eye(10)[i]
    center=(np.eye(10)[j]+np.eye(10)[i])/2
    D*=np.array([1,1,-1,-1,1,1,-1,-1,1])[:,None]
    k=np.r_[[.5]*4,np.repeat(np.square(poles),2),M[-1]*gauge**2]
    r=np.r_[.002*targets[0],0,.002*targets[1],0,np.tile([.01,-.01],2)*active,0.]
    return M,X,D,k,r,center

class Lines:
    def __init__(self,n,N,steps,D,k,X,C,reverse):
        # Each directed line has exactly eight ordered, distinct stress ports.
        mu=(np.arange(n)+.5)/n
        u=np.r_[mu,-mu]
        if reverse:u=u[::-1]
        self.u=u
        self.dt=1/N
        self.C=C[:8]
        pos=self.C@X
        self.B=-np.sqrt(G/(2*n))*(1-u*u)
        self.L=-(k*(D@X))[:8,None]*D[:8]
        # absorb overall line sign in B (flux and response invariant)
        self.B=-self.B
        ports=np.argsort(u[:,None]*pos,axis=1)
        self.seq=ports
        x=np.rint(N*u[:,None]*pos).astype(int)
        assert np.max(abs(N*u[:,None]*pos-x))<1e-10
        d=np.diff(np.take_along_axis(x,ports,1),axis=1)
        self.lane=np.broadcast_to(np.arange(2*n)[:,None],ports[:,1:].shape)
        self.d=d
        self.cut=N-x
        self.ring=np.zeros((2*N+1,2*n,8))
        self.source=np.empty((steps,2*n,8))
        self.work=0.
        self.impulse=0.
        self.inside=0.
        self.inmom=0.
        self.err=0.
        self.last=N-x[np.arange(2*n),ports[:,-1]]
        self.lag=np.column_stack([d,self.last])
    def kick(self,t,v,M,feedback):
        idx=t%len(self.ring)
        incoming=self.ring[idx]
        b=self.B[:,None]
        u=self.u[:,None]
        mid=v
        for it in range(4):
            amp=b*(self.L@mid)/(1-u*(self.C@mid))
            avg=2*incoming+amp
            dp=-self.dt*((self.B@avg)@self.L+(self.u@(avg*amp))@self.C)
            if not feedback:break
            prev=mid
            mid=v+.5*dp/M
            if it>=1 and np.max(abs(mid-prev))<3e-17:break
        out=incoming+amp
        self.source[t]=amp
        de=self.dt*(amp*avg).sum(axis=1)
        self.work+=de.sum()
        self.impulse+=self.u@de
        if feedback:self.err=max(self.err,abs(mid@dp+de.sum()),abs(dp.sum()+self.u@de))
        incoming.fill(0)
        self.ring[(t+self.d)%len(self.ring),self.lane,self.seq[:,1:]]=out[self.lane,self.seq[:,:-1]]
        # At final time count amplitudes remaining on each link, including the last to the cut.
        if len(self.source)-t<=len(self.ring):
            live=(self.lag>=len(self.source)-t)
            stored=self.dt*(out[np.arange(len(self.u))[:,None],self.seq]**2*live).sum(axis=1)
            self.inside+=stored.sum()
            self.inmom+=self.u@stored
        return v+dp/M if feedback else v
    def boundary(self):
        # Independent far-field sum of individual emissions, with no incoming history lookup.
        sky=[]
        for j,mu in enumerate(self.u):
            out=np.zeros(len(self.source))
            for h,lag in enumerate(self.cut[j]):
                out[lag:]+=self.source[:-lag,j,h]
            sky.append([mu,self.dt*(out@out)])
        sky=np.array(sorted(sky))
        escaped=sky[:,1].sum()
        P=sky[:,0]@sky[:,1]
        return sky,dict(escaped=escaped,px=P,stored=self.inside,storedP=self.inmom,
            fieldE=self.work,fieldP=self.impulse,portResidual=self.err,
            waveError=max(abs(self.work-escaped-self.inside),abs(self.impulse-P-self.inmom)))

def simulate(load=0.,targets=(1,0),poles=(.75,.75),active=False,first=1,gauge=.45,
             n=4,N=64,reverse=False,feedback=True,light=True,extra=False):
    M,X,D,k,r,C=device(load,targets,poles,active,gauge)
    H=D.T@(k[:,None]*D)
    # Exact affine drift between packet events and radiation kicks.
    F=np.zeros((21,21))
    F[:10,10:20]=np.eye(10)
    F[10:20,:10]=-H/M[:,None]
    F[10:20,20]=(D.T@(k*r))/M
    @lru_cache(None)
    def drift(h):
        return expm(h*F)-np.eye(21)
    z=np.r_[np.zeros(20),1.]
    def energy():
        return .5*(M@z[10:20]**2+k@(D@z[:10]-r)**2)
    start=energy()
    budget=.001
    stock=budget-start
    low=stock
    clocks=np.zeros(2)
    def rates(y):
        proper=np.sqrt(1-y[10]**2)
        return np.array([proper,proper*(1+.04*(y[1]-y[3]))])
    def advance(h):
        half=z+drift(h/2)@z
        end=z+drift(h)@z
        clocks[:]+=h/6*(rates(z)+4*rates(half)+rates(end))
        z[:]=end
    def advance_trial(h):
        return expm(h*F)@z
    packets={}
    launches={1:0,-1:0}
    records=[]
    def launch(code,t):
        side=1 if code>0 else -1
        nonlocal stock,low
        before=z[10]
        z[10]-=side*EP/M[0]
        stock-=EP-side*EP*before+EP**2/(2*M[0])
        low=min(low,stock)
        if abs(code)==1:launches[side]+=1
        packets[code]=(side,EP,z[0]-side*t,clocks.copy())
    def contact(code,t):
        side=1 if code>0 else -1
        inner=abs(code)>1
        nonlocal stock
        u,E,offset,entry=packets.pop(code)
        if u==side:
            j=(5 if side==1 else 7) if inner else (2 if side==1 else 4)
            a=1+u*z[10+j]
            q=4*E/(a+np.sqrt(a*a+4*E/M[j]))
            assert q>E
            z[10+j]+=u*q/M[j]
            packets[code]=(-u,q-E,X[j]+z[j]+u*t,entry)
        else:
            before=z[10]
            stock+=E-u*E*before-E**2/(2*M[0])
            z[10]+=u*E/M[0]
            records.append([code,1 if inner else launches[side],*entry,*clocks,E,z[5]-z[0],t])
            if not inner:
                if extra and launches[side]==1:launch(2*side,t)
                if launches[side]<22:launch(side,t)
    if light:launch(first,0.)
    second=light
    trigger=(12000-.25)/40000
    def flight(t,end):
        nonlocal second
        while t<end:
            h=end-t
            trial=z+drift(h)@z
            hits=[]
            if second and clocks[0]+h>=trigger:
                def gap(a):
                    return clocks[0]+a/6*(rates(z)+4*rates(advance_trial(a/2))+rates(advance_trial(a)))[0]-trigger
                if gap(h)>=0:hits.append((brentq(gap,0,h,xtol=1e-15),0))
            for code,(u,E,offset,entry) in packets.items():
                side=1 if code>0 else -1
                j=((5 if side==1 else 7) if abs(code)>1 else (2 if side==1 else 4)) if u==side else 0
                if u*(X[j]+trial[j]-offset)-end<=0:
                    def residual(a):
                        return u*(X[j]+advance_trial(a)[j]-offset)-(t+a)
                    hits.append((brentq(residual,0,h,xtol=1e-15),code))
            if not hits:
                advance(h)
                break
            dt,side=min(hits)
            advance(dt)
            t+=dt
            if not side:
                second=False
                launch(-first,t)
            else:contact(side,t)
    lines=Lines(n,N,T*N,D,k,X,C,reverse)
    speed=peak=errE=errP=0.
    monitor=[]
    for step in range(T*N):
        a=step/N
        b=(step+.5)/N
        flight(a,b)
        z[10:20]=lines.kick(step,z[10:20],M,feedback)
        flight(b,(step+1)/N)
        peak=max(peak,abs(z[9]-z[0]))
        speed=max(speed,max(abs(z[10:20])))
        beam=sum(p[1] for p in packets.values())
        momentum=sum(p[0]*p[1] for p in packets.values())
        errE=max(errE,abs(stock-budget+beam+energy()+lines.work))
        errP=max(errP,abs(M@z[10:20]+momentum+lines.impulse))
        if (step+1)%(N//2)==0:
            monitor.append([(step+1)/N,z[0],z[2],z[4],z[5]-z[0],z[9]-z[0],energy(),stock,lines.work,lines.impulse,M@z[10:20]])
    assert not packets and low>=0 and speed<.1
    sky,ans=lines.boundary()
    ans.update(start=start,end=energy(),initialStock=budget,stock=stock,lowest=low,
        bodyP=M@z[10:20],peakV=speed,gaugePeak=peak,errorE=errE,errorP=errP,
        finalE=stock-budget+energy()+ans['escaped']+ans['stored'],
        finalP=M@z[10:20]+ans['px']+ans['storedP'])
    return ans,np.array(records).reshape(-1,9),sky,np.array(monitor)
