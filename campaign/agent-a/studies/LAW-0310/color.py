"""SU(3) transport, Haar conjugacies and amplitude tests."""
import numpy as np
I=np.eye(3,dtype=complex)
def dag(a):return np.swapaxes(a.conj(),-2,-1)
def Haar(r,n):
    a=r.standard_normal((n,3,3))+1j*r.standard_normal((n,3,3))
    q,b=np.linalg.qr(a)
    q*=np.sign(np.diagonal(b,axis1=1,axis2=2).real)[:,None,:]
    q[:,:,0]*=np.linalg.det(q).conj()[:,None]
    return q
def jumps(r,n,p,law):
    if law=='sharp':
        x=1-1.5*p;z=x+1j*np.sqrt(1-x*x)
        g=Haar(r,n)
        return (g*np.array([1,z,z.conjugate()]))@dag(g)
    u=np.tile(I,(n,1,1))
    if law=='zero':return u
    if law=='center':
        pick=np.where(r.random(n)<2*p/3)[0]
        u[pick]*=np.exp(2j*np.pi/3*r.choice([-1,1],len(pick)))[:,None,None]
    else:
        pick=np.where(r.random(n)<p)[0];m=len(pick);g=Haar(r,m)
        z=np.full(m,1j)
        if law=='A':z[r.random(m)<.5]=-1
        x=(g*np.stack([np.ones(m),z,z.conj()],axis=1)[:,None,:])@dag(g)
        if law=='B':x*=np.exp(2j*np.pi/3*r.integers(3,size=m))[:,None,None]
        u[pick]=x
    return u
def characters(W):
    t=np.trace(W,axis1=-2,axis2=-1)
    return np.stack((t.real/3,(np.abs(t)**2-1)/8,((t*t-t.conj())/6).real),axis=-1)
def log(*xs):print(*(format(x,'.10g') if isinstance(x,(float,np.floating)) else x for x in xs))
def product(a):
    w=I
    for v in a:w=v@w
    return w
def run():
    r=np.random.default_rng(310656)
    for mu in [4,16,64,256]:
        p=1/mu
        for law in ['sharp','center','A','B']:
            if law=='sharp':q=np.array([1-p,1-2.25*p+1.125*p*p,(9*(1-p)**2-3*(1-p))/6])
            if law=='center':q=np.array([1-p,1,1-p])
            if law=='A':q=np.array([1-p,1-p,1-5*p/6])
            if law=='B':q=np.full(3,1-p)
            samples=[]
            for t in range(32):
                N=r.poisson(mu,128)
                U=jumps(r,int(N.sum()),p,law)
                assert abs(np.linalg.det(U)-1).max()<1e-9
                W=np.tile(I,(128,1,1));Z=W.copy()
                off=np.cumsum(N)-N
                v=r.random((128,N.max()))
                # scan v in ascending u from right to left, identify boundary records
                v[np.arange(N.max())[None,:]>=N[:,None]]=2
                seen=(v>np.minimum.accumulate(v[:,::-1],axis=1)[:,::-1])
                # products taken in v order
                order=np.argsort(v,axis=1)
                for j in range(N.max()):
                    z=np.where(N>j)[0]
                    k=order[z,j]
                    m=U[off[z]+k];W[z]=m@W[z]
                    y=seen[z,k]
                    Z[z[y]]=m[y]@Z[z[y]]
                assert np.max(abs(dag(W)@W-I))<1e-9
                X=characters(W);Y=characters(Z)
                A=np.column_stack([X,Y,(N-mu)*X[:,0],(N-mu)*Y[:,0]])
                samples.append(A)
                log('batch',mu,law,t,int(N.sum()),*A.sum(0),*(A*A).sum(0))
            S=np.concatenate(samples);std=S.std(axis=0,ddof=1)/np.sqrt(len(S))
            ph=np.exp(-mu*(1-q));theta=np.ones(3)
            mass=np.exp(-float(mu));T=mass*theta;cross=-mu*mass
            for i in range(1,2*mu+150):
                mass*=mu/i;theta*=q+(1-q)/i
                T+=mass*theta;cross+=mass*theta[0]*(i-mu)
            target=np.r_[ph,T,-ph[0],cross]
            mean=S.mean(axis=0)
            assert np.all(abs(target-mean)<6*std+1e-9)
            log('summary',mu,law,'mean',*mean,'se',*std,'maxZ',np.max(abs(target-mean)/(std+1e-9)))
if __name__=='__main__':run()
