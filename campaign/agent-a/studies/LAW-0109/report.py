"""Unconditional scoring, retaining the reference, controller and all clock branches."""
from ring import *
def evaluate(cfg,out,put,sub=False):
    name,L,e,b,q,dr,rule,N,M,p=cfg
    data=np.load('temp/'+name+'.npz')
    E,G,P,A,r,mom=[data[a] for a in 'EGPArm']
    if sub:
        a=N//2
        E,G,P,A,r,mom=[x[a:a+2] for x in (E,G,P,A,r,mom)]
        N=1
    c=sine(N)
    C=c[1:]@c[:-1]
    for active in (0,1):
        s=active*(1-bits//2)
        u=np.stack([np.pad(c,(j,1-j)) for j in s]).T
        density=np.zeros((4,4),complex)
        for g,m in enumerate(mask if rule in ('flip','sum') else mask*0):
            block=np.einsum('kij,ki,kj->ij',G[:,g],u,u)/4
            idx=bits^m
            density[np.ix_(idx,idx)]+=block
        tag=density.copy()
        tag[:2,2:]=0;tag[2:,:2]=0
        assert neg(tag)<1e-8
        n=neg(density)
        assert abs(np.trace(density)-1)<1e-6 and np.linalg.eigvalsh(density).min()>-1e-7
        minima=(P*u[:,:,None,None]**2).sum(axis=0).min(axis=0)
        first=minima[0,1 if dr==1 else 3];mid=minima[1,2]
        ret=minima[2,0];packet=np.sum(abs(A*u)**2,axis=0).min()
        # project onto the incoming packet and one reference standard. Leave clock bits free.
        def joint(target,frequency):
            result=np.sum(target*u*A*np.exp(1j*T/h*frequency[:,None]),axis=0)
            return np.mean(abs(result)**2)
        zero=0*E[:,0]
        bare,ground,avg=[joint(u,ref) for ref in [zero,E[:,0],E.mean(axis=1)]]
        common=joint(np.r_[c,0][:,None],E[:,0])
        sameavg=joint(np.r_[c,0][:,None],E.mean(axis=1))
        # Initial energy moments. The localized packet is real, hence <P> is zero.
        w=u**2/4
        mean=np.sum(w*E)
        sigma=np.sqrt(np.sum(w*((E-mean)**2+mom[:,:,1]*(h/T)**2)))
        X=2*(density[2,0]+density[3,1]);Y=2*(density[1,0]+density[3,2])
        phase=np.angle(density[3,1]*density[0,2])
        success=C>.99 and n>.20 and min(first,mid,packet)>.99
        header=[name,L,N,p,active]
        out([*header,C,n,first,mid,ret,packet,bare,ground,common,avg,sameavg,int(success),int(success and ground>.99),phase,X.real,X.imag,Y.real,Y.imag,
             np.trace(density@density).real,neg(tag),abs(r).max(),mean,sigma,2*L*h/T/np.tan(pi/(2*L)),np.sqrt(np.max(mom[:,:,1]))*h/T])
        put([*header,*density.flatten().view(float)])
def summarize(cfgs,suffix=''):
    f,w=sheet('results'+suffix,'name L N power active C negativity first middle end packet original ground common avg common_avg partial full phase Xre Xim Yre Yim purity tag max_deficit energy sigma floor_shift sigma_motion')
    g,v=sheet('density'+suffix,'name L N power active '+' '.join('rho'+str(i)+t for i in range(16) for t in ['re','im']))
    for cfg in cfgs:
        evaluate(cfg,w,v)
        if cfg[0]=='band26':evaluate(cfg,w,v,True)
    f.close();g.close()
if __name__=='__main__':summarize(list(configs()))
