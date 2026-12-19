"""Selector basis X eigenstates. Bob holds the energy shell."""
from pump import boost,shell,np
I=np.eye(2);Z=np.diag([1.,-1.]);X=I[::-1]
kron=np.kron
def tests():
    rng=np.random.default_rng(32801);N=2**18
    data=[]
    _,xi=boost()
    for n in [1,256]:
        v=shell(1,64,n*xi)
        i=np.arange(len(v))
        w=(-1.)**i*v
        chi=v@w;s=np.sqrt(1-chi**2)
        even=v*(i%2==0);odd=v-even
        basis=np.array([even/np.linalg.norm(even),odd/np.linalg.norm(odd)])
        psi=np.r_[even,odd]
        # Trace pump explicitly (j uniquely labels its complementary level).
        vec=np.zeros((2,len(v),len(v)))
        vec[:,i,64-i]=psi.reshape(2,-1)
        rho=np.einsum('ijk,lmk->ijlm',vec,vec).reshape(len(psi),-1)
        assert abs(rho-np.diag(psi**2)).max()<1e-12
        joint=np.array([basis@even,basis@odd]).ravel()
        for eta in (1.,.9,.5,0.):
            # Pointer overlap eta in the original selector basis, i.e. X flips here.
            flip=kron(X,I)@joint
            rho=(1+eta)/2*np.outer(joint,joint)+(1-eta)/2*np.outer(flip,flip)
            assert abs(np.trace(kron(Z,I)@rho)-eta*chi)<1e-12
            # Explicit dilation with two pure record states
            p0=np.array([1.,0]);p1=np.array([eta,np.sqrt(1-eta**2)])
            plus=np.r_[1.,1]/np.sqrt(2);minus=Z@plus
            vec=(np.outer(kron(plus,basis@v),p0)+np.outer(kron(minus,basis@w),p1))/np.sqrt(2)
            assert abs(vec@vec.T-rho).max()<1e-12
            # Helstrom pointer distinguishability and return energy match
            diff=np.outer(p0,p0)-np.outer(p1,p1)
            distinguish=np.linalg.eigvalsh(diff)[1]
            assert abs(distinguish**2+eta**2-1)<1e-12 and abs(i@(v*v-w*w))<1e-14
            L=np.hypot(s,eta)
            B=[(eta*Z+t*s*X)/L for t in [1,-1]]
            for eff in [1.,.98,.8]:
                Aout=np.zeros((2,2,2,2));counts=np.zeros_like(Aout)
                for l,A in enumerate([Z,X]):
                    for r,D in enumerate(B):
                        def effects(O):
                            neg=eff*(I-O)/2
                            return I-neg,neg
                        P=np.array([[np.trace(kron(a,b)@rho) for b in effects(D)] for a in effects(A)])
                        assert P.min()>-1e-12 and abs(P.sum()-1)<1e-12
                        Aout[l,r]=P
                        counts[l,r]=rng.multinomial(N,P.ravel().clip(0,1)/P.clip(0,1).sum()).reshape(2,2)
                        data.append([n,eta,eff,l,r,*P.ravel(),*counts[l,r].ravel()])
                assert abs(np.diff(Aout.sum(3),axis=1)).max()<1e-12
                assert abs(np.diff(Aout.sum(2),axis=0)).max()<1e-12
                def corr(T):return np.einsum('ijab,a,b->ij',T,[1,-1],[1,-1])*np.array([[1,1],[1,-1]])
                E=corr(Aout);S=E.sum()
                if eff==1:
                    assert abs(S-2*L)<1e-10
                    assert (S>2)==(eta>abs(chi))
                if eta==0:assert S<=2
                print(n,eta,eff,'S sampled SE',S,corr(counts/N).sum(),np.sqrt((1-E**2).sum()/N))
    np.savetxt('bell.dat',data,fmt='%.16g')
    for U in (I,(Z+X)/np.sqrt(2)):
        marginal=U@U.T/2
        assert abs(marginal-I/2).max()<1e-14
        print('remote basis mean Z and mean squared conditional Z',np.trace(Z@marginal),np.mean(np.diag(U.T@Z@U)**2))
if __name__=='__main__':tests()
