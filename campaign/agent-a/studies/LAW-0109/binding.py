"""Spectral extension of the shell energy to the internal hopping generator."""
from local import *
from functools import lru_cache
from math import pi
def proper(e,b,q,k):
    m=ring.add(4,ring.add(2,0,e*(bits//2)),4*(1-ring.root(4,.95)))
    return b*(ring.root(b,.95)-ring.root(b,1.3))+d0*(k+q*(bits%2))-b*ring.root(b,m)
d0=ring.d
g=ring.root(10,.95)-ring.root(10,ring.add(4,ring.add(2,0,.02),4*(1-ring.root(4,.95))))
t0=2*pi*h/(d0*g)
def configs():
    original=recurrence.design(.75)
    for name,t,q,ex,rule in [('bound',original,.75,22,'flip'),('other',original,np.sqrt(2),22,'flip'),
              ('double',t0,10*g/d0,21,'flip'),('idle',t0,10*g/d0,21,'free'),
              ('late',t0*1.01,10*g/d0,21,'flip')]:
        yield name,t,q,2**ex,rule
def boundstate(L,K,i,masks,v,M,p):
    # Eigenvectors of K0+P use the bare speed. Restore the physical time for H.
    w,B,D,A,z,c=waves(L,v*K[i^masks],M,p)
    delta=z*h/(ring.T*v)
    start=K[i]
    shift=-(start+delta/2)*delta/10
    phases=np.exp(-1j*times[:,None]*(5-start**2/20+shift)*ring.T/h)
    return w,B,np.tile(phases*c,(1,2)),phases@(abs(c)**2),shift*ring.T/h,c
def boundblock(args):
    L,k,M,p,t,q,rule=args
    recurrence.fix(t)
    K=proper(.02,10,q,k)
    E=ring.mass(.02,10,q,k)
    v=-proper(.02,10,q,0).mean()/10
    floor=L*h/t/v
    assert 10*(ring.root(10,.95)-ring.root(10,1.3))-16*d0-floor>0
    assert max(abs(5-K*K/20-E))<1e-13
    masks=mask if rule=='flip' else 0*mask
    sp=[boundstate(L,K,i,masks,v,M,p) for i in bits]
    return form(E,sp,L,k)
def form(E,sp,L,k):
    w,B,D,A,z,c=[np.stack(x) for x in zip(*sp)]
    G=np.zeros((4,4,4),complex);P=np.zeros((4,3,4))
    for r,F in enumerate(fraction):
        U=D*B[:,r,None,:]
        for i in range(4):
            for j in range(i+1):
                K=kernel(w[i,r,:,None]-w[j,r],F,L)
                if i==j:
                    P[i,:,r]=np.sum((U[i]@K)*U[i].conj(),axis=1).real
                    G[r,i,i]=P[i,2,r]
                else:
                    G[r,i,j]=U[i,-1]@K@U[j,-1].conj()
                    G[r,j,i]=G[r,i,j].conj()
    prob=abs(c)**2
    r=1-prob.sum(axis=1)
    assert abs(P.sum(axis=2)-1+r[:,None]).max()<1e-7 and abs(r).max()<1e-7,(L,k,r)
    mom=np.stack([np.sum(prob*z**a,axis=1) for a in [1,2]],axis=1)
    return E,G,P,A[:,-1],r,mom,z,c
def run():
    f,w=ring.sheet('binding','name L N power active C negativity first middle end packet original ground common avg common_avg partial full phase Xre Xim Yre Yim purity tag max_deficit energy sigma floor_shift sigma_motion')
    g0,v=ring.sheet('binding_state','name L N power active '+' '.join('rho'+str(i)+t for i in range(16) for t in ['re','im']))
    a,put=ring.sheet('bound_sectors','name k xy first middle final packet_re packet_im deficit mean_sc second_sc')
    with multiprocessing.Pool(5) as pool:
        for name,t,q,L,rule in configs():
            recurrence.fix(t)
            cfg=(name,L,.02,10,q,1,rule,33,24,16)
            data=pool.map(boundblock,[(L,k,24,16,t,q,rule) for k in range(-16,18)])
            for k,(_,G,P,A,r,mom,z,c) in enumerate(data,-16):
                for i in bits:put([name,k,i,P[i,0,1],P[i,1,2],P[i,2,0],A[i].real,A[i].imag,r[i],*mom[i]])
            np.savez('temp/'+name+'.npz',**{a:np.array(t) for a,t in zip('EGPArm',zip(*data))})
            def store(row):
                K=proper(.02,10,q,0)
                row[-2]=L*h/t/(-K.mean()/10)
                row[-3]=np.sqrt(row[-3]**2) # energy refinement in audit
                w(row)
            report.evaluate(cfg,store,v)
            print(name,t,q,10*(ring.root(10,.95)-ring.root(10,1.3))-16*d0-L*h/t/(-proper(.02,10,q,0).mean()/10))
    for file in (a,f,g0):file.close()
if __name__=='__main__':run()
