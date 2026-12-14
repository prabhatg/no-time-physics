"""Fixed-number transport, conditional loading and asynchronous elastic propagation."""
import envelope as pulses
from model import *
from math import comb
from dataclasses import dataclass,replace
basegap=gap.copy()
lapse=np.array([NA,NB])
L0=T/4
@dataclass(frozen=True)
class Setup:
    name:str='base'
    sender:int=0
    length:float=1.
    extra:float=0.
    temperature:float=0.
    ratio:float=1.
    m:int=4
    mesh:int=512
    steps:int=128
    simultaneous:bool=False
    split:bool=False
    @property
    def dest(self):return 1-self.sender
    @property
    def R(self):return basegap*np.array([1.,self.ratio])
    @property
    def energy(self):return self.R[self.dest]*lapse[self.dest]
    @property
    def delay(self):return self.length*L0
    @property
    def ret(self):return self.delay+self.extra
    @property
    def probabilities(self):
        return .96**self.length,.99**((self.delay+self.ret)/L0),.99**(self.ret/L0)
def cases():
    return [Setup(),Setup('reverse',sender=1),Setup('gapB',ratio=1.25),
        Setup('hot',temperature=80),Setup('long',length=1.35),Setup('detour',extra=.8),
        Setup('synchronous',simultaneous=True),Setup('independent',split=True),
        Setup('coarse',mesh=256,steps=64),Setup('fine',mesh=1024,steps=256)]
def prob(m,n,p):return comb(m,n)*p**n*(1-p)**(m-n)
def records(c):
    tr,radar,ack=c.probabilities
    for n in range(c.m+1):
        birth=prob(c.m,n,tr)
        for armed,p in [(True,radar),(False,1-radar)]:
            if n and armed:
                for got,q in [(True,ack),(False,1-ack)]:
                    yield n,armed,got,birth*p*q
            else:yield n,armed,False,birth*p
def geom(c,n):
    count=np.array([4,4]);count[c.dest]=n
    a,b=(count-4)*c.R
    m=add(4,0,A+a)
    u=10*(root(10,.95)-root(10,1.3))+b
    M=add(10,m,u)
    alpha=1-u/(10*root(10,m))
    D=alpha/(2*(6+2*m*log((10-2*m)/(4-2*m))))
    return count,D,np.array([alpha*root(4,m),root(10,M)]),M
def visibility(c):
    # Two independently trapped, unobserved Gaussian supports.
    return np.exp(-(.5*2*.04*c.energy/h)**2)
def pair(c,n,rule,phi=0):
    q=n/c.m
    if rule=='local':q=float(n>0)
    v=0 if rule=='random' else 1 if rule=='local' else visibility(c)*np.exp(1j*phi)
    off=np.sqrt(q)*v/2
    B=np.array([[1-q/2,np.conj(off)],[off,q/2]])
    P=np.ones((2,2))/2
    return np.kron(P,B) if c.sender==0 else np.kron(B,P)
@lru_cache(None)
def meter(ratio,steps):
    # Use the archived spatial operators. Rebuild spectra when a held-out gap changes.
    gap[:]=basegap*[1,ratio]
    pulses.orbital.cache_clear()
    pulses.steps=steps
    try:
        res=np.array([[pulses.shaped(j,l,7.5*lapse[j],8) if steps else pulses.square(j,l,4,4,True)
                        for l in (0,1)] for j in (0,1)])
    finally:
        gap[:]=basegap;pulses.orbital.cache_clear()
    return res
def clock(c,n):
    count,D,N,M=geom(c,n)
    dst=c.dest
    hold=round(32*lapse[dst]*(c.delay+c.ret)/2)/32
    start=np.full(2,c.ret)
    start[dst]=hold/N[dst]
    duration=np.round(lapse*T*256)/(256*N)
    if c.simultaneous:start[:]=c.ret;duration[:]=T
    end=start+duration
    finish=end+7.5*lapse/N
    front=7/(16*D)
    return start,end,finish,front,hold
@lru_cache(None)
def channel(c,n,got):
    count,D,N,M=geom(c,n)
    start,end,finish,front,hold=clock(c,n)
    om,J,W,_=line_data(c.mesh)[0]
    sf=N*np.array([fA,fB])/D
    ps=np.stack([1-2*x,1-2*y],axis=1)*sf
    if not got:ps[:,c.sender]=0
    if c.split:
        J=np.kron(np.eye(2),np.ones((1,len(om))))*np.tile(J,(1,2))
        om=np.tile(om,2)
    if c.temperature:
        coth=1/np.tanh(om/(2*c.temperature))
    else:coth=np.ones_like(om)
    z=np.zeros((4,len(om)),complex)
    phase=np.zeros(4);work=np.zeros((4,2));peak=np.zeros(4)
    times=sorted(set([*start,*end]))
    was=np.zeros((4,2))
    for a,b in zip(times,times[1:]+[times[-1]]):
        F=ps*((a>=start)&(a<end))
        work-=D*(F-was)*((z.real*np.sqrt(2*h/om))@J.T)
        was=F
        delta=D*(b-a)*om
        rot=np.exp(-1j*delta)
        beta=(F@J)/np.sqrt(2*h*om**3)
        inc=beta*(1-rot)
        phase+=(beta**2)@(delta-np.sin(delta))+(inc*(z*rot).conj()).imag.sum(axis=1)
        z=z*rot+inc
        peak=np.maximum(peak,D*h*(abs(z)**2@om))
    energy=D*h*(abs(z)**2@om)
    assert max(abs(energy-work.sum(axis=1)))<1e-12
    gram=z@z.conj().T
    dist=((abs(z[:,None,:]-z[None,:,:])**2)@coth)
    K=np.exp(1j*(phase[:,None]-phase[None,:]+gram.imag)-dist/2)
    assert min(np.linalg.eigvalsh(K))>-1e-9
    vac=np.exp(-(abs(z)**2@coth))
    preload=D*((ps**2)@(W**2).mean(axis=1))/2
    return K,np.c_[work,energy,peak,vac,preload],phase,z
def restricted(c,n,got,steps):
    count,*_=geom(c,n)
    ops=meter(c.ratio,steps)
    blocks=[]
    for j,u in enumerate(count):
        ids=np.array([u,9+u-1])
        part=ops[j][:,:,ids,:][:,:,:,ids].copy()
        if not got and j==c.sender:
            part[:]=0;part[:,0]=np.eye(2)
        blocks.append(part)
    return np.array(blocks)
def evaluate(r,op):
    E=np.einsum('ijkl,aki,blj->ab',r.reshape(2,2,2,2),op[0,:,0],op[1,:,0]).real
    ra=r.reshape(2,2,2,2)
    loc=np.stack([np.einsum('ijkj->ik',ra),np.einsum('ijil->jl',ra)])
    data=np.einsum('sij,saxji->xsa',loc,op).real
    return np.r_[E.ravel(),E.ravel()@[1,1,1,-1],data.ravel()]
def entropy(p):
    return -np.sum(p*np.log2(np.maximum(1.e-100,p)))
def trial(c,rule,phi,steps,detail=None):
    total=np.zeros(17);ls=np.zeros(6);miss=np.zeros(3)
    for n,armed,got,p in records(c):
        if not armed or not n:
            total[:5]+=p*np.array([1.,1.,1.,1.,2.]);total[5:9]+=p
            ls[4]+=p
            miss[:2]+=p
            continue
        K,stats,phase,_=channel(c,n,got)
        r=pair(c,n,rule,phi)*K
        assert abs(np.trace(r)-1)<1e-9 and min(np.linalg.eigvalsh(r))>-1e-9
        val=evaluate(r,restricted(c,n,got,steps))
        s=r.diagonal().real@stats
        total+=p*val;ls+=p*s
        if not got:miss[1]+=p
        else:
            start,end,finish,front,hold=clock(c,n)
            if finish.max()-end.min()>=front:miss[2]+=p
        if detail:detail([c.name,rule,phi,n,int(got),p,*val,*s,*r.flatten().view(float)])
    ma,mb=total[5:7],total[7:9]
    joint=(1+ma[:,None,None]*(1-2*x)+mb[None,:,None]*(1-2*y)+total[:4].reshape(2,2,1)*(1-2*x)*(1-2*y))/4
    assert joint.min()>-1e-10
    H=sum(entropy((1+np.array([a,-a]))/2) for a in total[5:9])/2
    return np.r_[total,ls,miss,H,entropy(joint)/4]
labels='E00 E01 E10 E11 S A0 A1 B0 B1 leakA0 leakA1 leakB0 leakB1 workA0 workA1 workB0 workB1 switchA switchB residual maxAtSwitch waveReturn preload'
def run():
    f,put=table('scores','case scheme phase steps '+labels+' missBoth missAny timingFailure localBits jointBits')
    a,wr=table('conditional','case scheme phase n ack weight '+labels+' '+' '.join('r'+str(i)+q for i in range(16) for q in ['re','im']))
    b,save=table('events','case n armed ack prob ADM D NA NB radarProper startA startB endA endB finishA finishB front margin')
    for c in cases():
        for n,arm,got,p in records(c):
            count,D,N,M=geom(c,n);start,end,finish,front,hold=clock(c,n)
            save([c.name,n,int(arm),int(got),p,M,D,*N,hold,*start,*end,*finish,front,front+end.min()-finish.max()])
        for steps in [0,c.steps]:
            for name,phi in [('local',0),('direct',0),('direct',pi/2),('direct',-pi/2),('random',0)]:
                vals=trial(c,name,phi,steps,wr if c.name=='base' and steps else None)
                put([c.name,name,phi,steps,*vals])
                if steps:print(c.name,name,round(phi,3),'S %.8f leak %.7g missed %.5g timingFail %.5g'%(vals[4],max(vals[9:13]),vals[24],vals[25]),flush=True)
    for g in (a,b,f):g.close()
    f,w=table('stock','sent scheme phase '+labels+' missBoth missAny timingFailure localBits jointBits')
    for m in range(1,9):
        for rule in ['direct','local','random']:
            w([m,rule,0,*trial(Setup(m=m),rule,0,128)])
    f.close()
if __name__=='__main__':run()
