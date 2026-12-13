"""Full sector propagation of two phase ladders, mass labels, source and mobile line."""
from strip import *
from mobile import modes
from functools import lru_cache
from itertools import product
@lru_cache(None)
def line_data(L):
    return modes(L,(.05,.05),(1000,1000))
x,y=bits//2,bits%2
def sector(n):
    a=np.sin(pi*np.arange(1,n+1)/(n+1))*sqrt(2/(n+1))
    amp=np.array([np.pad(a,(s,1-s)) for s in [0,1]]).T
    k,u,v=np.indices((34,n+1,n+1)).reshape(3,-1)
    w=weights(1)[k]*amp[u[:,None],x]*amp[v[:,None],y]/2
    assert abs(np.sum(w*w)-1)<1e-12
    m=add(4,0,A+(u-(n-1)/2)*gap[0])
    mass=10*(root(10,.95)-root(10,1.3))+d*(k-16)+(v-(n-1)/2)*gap[1]
    M=add(10,m,mass)
    alpha=1-mass/(10*root(10,m))
    D=alpha/(2*(6+2*m*np.log((10-2*m)/(4-2*m))))
    N=np.stack([alpha*root(4,m),root(10,M)],axis=1)
    return k,u,v,w,M,D,N
def gates(n,port,hold=False,offset=0):
    r,t=device(hold=hold)
    t={'Z':r[:,5],'X':r[:,6],'perfect':np.ones(2)}[port]
    axes=np.array([[pi/2,pi/2],np.arccos([1/sqrt(3),-1/sqrt(3)])])
    ph=np.array([[0,-pi/2],[offset,offset]])
    out=np.zeros((2,2,n+1,2,2),complex)
    for j,l in product(range(2),repeat=2):
        for speed,prob in zip([.99,1,1.01],[.25,.5,.25]):
            a=axes[j,l]*t[j]*speed
            z=np.cos(a);b=np.sin(a)*np.exp(1j*ph[j,l])
            out[j,l,1:n]+=prob*np.array([[z,b.conjugate()],[b,-z]])
        out[j,l,[0,n]]=np.diag([1.,-1.])
    return out
def read(rho,port,hold=False,offset=0):
    n=len(rho)-1
    a,b=gates(n,port,hold,offset)
    g=rho.reshape(n+1,n+1,2,2,2,2)
    E=np.einsum('uvijkl,auki,bvlj->ab',g,a,b).real
    I=np.broadcast_to(np.eye(2),(n+1,2,2))
    ma=np.einsum('uvijkl,auki,vlj->a',g,a,I).real
    mb=np.einsum('uvijkl,uki,bvlj->b',g,I,b).real
    p=(1+ma[:,None,None]*(1-2*x)+mb[None,:,None]*(1-2*y)+E[:,:,None]*(1-2*x)*(1-2*y))/4
    assert p.min()>-1e-10
    # Energy into local clock (initial excited fraction 1/2), negative in its analyzer.
    work=-np.array([ma,mb])*gap[:,None]/2
    entropy=lambda m: -sum(v*np.log2(np.maximum(v,1e-30)) for v in [(1+m)/2,(1-m)/2])
    H=entropy(ma).mean()+entropy(mb).mean()
    return [*E.flat,E[0,0]+E[0,1]+E[1,0]-E[1,1],*ma,*mb,*work.flat,H,-np.sum(p*np.log2(np.maximum(p,1e-30)))/4]
def propagate(n,L,temp,rule,hold=False):
    (om,J,W,_),ends=line_data(L)
    k,u,v,w,M,D,Nloc=sector(n)
    wt=w*w
    occ=1/np.expm1(np.minimum(om/temp,700)) if temp else np.zeros_like(om)
    coeff=1+2*occ
    rail,t=device(hold=hold)
    f=bare*rail[:,4]
    if rule=='gap': f*=gap/orig
    g=Nloc*f/D[:,None]
    pol=np.stack([1-2*x,1-2*y])
    if rule=='plus':pol[1]=1
    if rule=='minus':pol[1]=-1
    split=rule=='split'
    blindweight=wt[:,0]+wt[:,1]-wt[:,2]-wt[:,3]
    moment=Nloc.prod(axis=1)
    den=moment@blindweight
    mix=.5*(1+(moment@(wt@pol.prod(axis=0)))/den) if rule=='active' else 0
    # Entrywise norm bound uniform in line time. Thermal purification of each sector.
    vacuum=np.sqrt((J*J)@(coeff*h/(2*om)))
    mean=2*(abs(J)/om**2@abs(J).T)@g.max(axis=0)
    bound=T/h*np.sum(Nloc.max(axis=0)*bare*t*np.hypot(vacuum,mean))
    rho=np.zeros((n+1,n+1,4,4),complex)
    proj=np.zeros((n+1,n+1,4),complex)
    phase=[];total=np.zeros(7)
    # Squared displacement, interaction phase, support energy without thermal background.
    for start in range(0,len(w),256):
        sl=slice(start,start+256)
        G=g[sl]
        z=D[sl,None]*T*om
        c=1-np.cos(z);s=np.sin(z)
        ph=(z-s)@(J[0]*J[1]/(h*om**3))*G.prod(axis=1)*(not split)
        phase.extend(4*ph)
        K=np.array([J[0]**2,J[1]**2,J[0]*J[1]*(not split)]).T
        scales=np.c_[G*G,2*G.prod(axis=1)]
        q=(c@(K*(coeff/(h*om**3))[:,None]))*scales
        def dist(p):
            return q[:,0]*p[0]**2+q[:,1]*p[1]**2+q[:,2]*p[0]*p[1]
        r=np.empty((len(G),4,4),complex)
        val=w[sl]*np.exp(1j*ph[:,None]*pol.prod(axis=0))
        for i in bits:
            for j in bits:
                r[:,i,j]=val[:,i]*val[:,j].conj()*np.exp(-dist(pol[:,i]-pol[:,j])/2)
        np.add.at(rho,(u[sl],v[sl]),r)
        amp=val*np.exp(-np.stack([dist(p) for p in pol.T],axis=1)/2)
        np.add.at(proj,(u[sl],v[sl]),amp*weights(1)[k[sl],2,None])
        stats=wt[sl]
        total[0]+=np.sum(abs(amp)**2)
        total[1]+=stats.sum(axis=1)@D[sl]*(h*(om@occ))*(1+int(split))
        total[2]+=stats.sum(axis=1)@(D[sl]*((G*G)@(W**2).mean(axis=1))/2)
        def avg(data):
            return (data[:,:2].sum(axis=1)@stats.sum(axis=1)+data[:,2]@(stats@pol.prod(axis=0)))
        total[3]+=avg((c@(K/om[:,None]**2))*scales*D[sl,None])
        for a in (0,1):
            pos=c@(ends[a,:,None]*J.T/om[:,None]**2)*G
            vel=s@(ends[a,:,None]*J.T/om[:,None])*G
            second=lambda p:np.c_[p*p,2*p.prod(axis=1)*(not split)]
            total[4+a]+=avg((1000*second(pos)+.05*second(vel))*D[sl,None]/2)
        total[6]+=avg((K.T@(coeff*h/(2*om)))*scales*D[sl,None]**2)
    common=np.sum(abs(proj)**2)
    assert abs(np.trace(rho.sum(axis=(0,1)))-1)<1e-10
    assert np.min(np.linalg.eigvalsh(rho))>-1e-10 and -1e-11<=common<=1+1e-10
    return rho,np.array([common,*total,min(phase),max(phase),bound,mix])
def run():
    out,w=table('measure','L levels theta tuning rule port phase E00 E01 E10 E11 S A0 A1 B0 B1 dA0 dA1 dB0 dB1 bitsLocal bitsJoint')
    b,put=table('line','L levels theta tuning rule common fieldReturn thermal preload wave left right variance phaseMin phaseMax normBound pPlus')
    saved,dump=table('blocks','u v '+' '.join('r'+str(i)+c for i in range(16) for c in ['re','im']))
    for L,n,temp,hold in [(256,9,0,False),(512,9,0,False),(1024,9,0,False),(512,9,80,False),(512,9,0,True)]+[(512,n,0,False) for n in (1,5,17)]:
        args=[L,n,temp,'bias' if hold else 'both']
        bulk=n==9 and not hold and L==512
        for rule in (['active','plus','minus','blind','split','gap','erased'] if bulk else ['active']):
            if rule=='blind':
                rho=p*rp+(1-p)*rm;stats=p*sp+(1-p)*sm
                assert abs(stats[7]-s0[7])<1e-14
            elif rule=='erased':
                rho=r0*np.eye(4);stats=s0
            else:
                rho,stats=propagate(n,L,temp,rule,hold)
                if rule=='active':
                    r0,s0=rho,stats;p=stats[-1]
                    assert 0<=p<=1
                    if bulk and temp==0:
                        for u,v in product(range(n+1),repeat=2):dump([u,v,*rho[u,v].ravel().view(float)])
                if rule=='plus':rp,sp=rho,stats
                if rule=='minus':rm,sm=rho,stats
            put([*args,rule,*stats])
            for port in ('Z','X','perfect'):
                for delta in ([0,.7] if bulk and port=='X' and rule=='active' else [0]):
                    vals=read(rho,port,hold,delta)
                    w([*args,rule,port,delta,*vals])
                    if port=='X':print(*args,rule,delta,'S %.8f common %.8f bound %.6g'%(vals[4],stats[0],stats[-2]),flush=True)
    out.close();b.close();saved.close()
if __name__=='__main__':run()
