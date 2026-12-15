"""LAW-0179 Schur reduction, all vector couplings, J=N=1."""
import numpy as np
def modes(L):
    n=L//2+1
    for lo in range(0,n,4):
        ijk=np.mgrid[lo:min(lo+4,n),0:n,0:n].reshape(3,-1).T
        ijk=ijk[ijk.sum(axis=1)!=0]
        k=ijk*(2*np.pi/L)
        mult=np.prod(1+((ijk!=0)&(ijk!=L//2)),axis=1)
        q=2*np.sin(k/2)
        X=np.zeros((len(k),6,3))
        for i in range(3):
            a,b=(i+1)%3,(i+2)%3
            X[:,i,i]=2*np.sqrt(np.maximum(4-(q[:,a]**2+q[:,b]**2)/2,0))
            X[:,3+i,a]=2*q[:,b]
            X[:,3+i,b]=2*q[:,a]
        M=np.diag([4.]*3+[16.]*3)-X@X.swapaxes(1,2)/4
        lam,U=np.linalg.eigh(M)
        assert abs(lam[:,0]).max()<1.e-10
        w=np.sqrt(lam[:,1:])
        A=(U[:,:,1:].swapaxes(1,2)@X)/np.sqrt(8)
        yield k,q,w,A,mult/L**3
def total(L):
    stat=np.zeros(9)
    gap=np.inf
    for k,q,w,A,d in modes(L):
        s=np.linalg.norm(q,axis=1)/2
        h=np.linalg.norm(np.sin(k),axis=1)/2
        gap=min(gap,(w[:,0]-h).min())
        assert np.min(w[:,0]-s)>-1.e-11
        var=A[:,:,0]**2/(2*w)
        ab=A[:,:,0]*q[:,1,None]-A[:,:,1]*q[:,0,None]
        # centered link form factor for the one-photon vertex from k_defect=0
        v2=np.sum((A*np.cos(k[:,None,:]/2))**2,axis=-1)/(8*w)
        den=w-h[:,None]
        other=w+h[:,None]
        weight=d[:,None]
        stat+=np.array([(weight*z).sum() for z in (
           var, var*w, var*w*w, ab**2/(4*w),
           .5*v2*(1/den+1/other),.5*v2*(1/den**2+1/other**2),
           .5*v2,.5*v2/den,.5*v2/den**2)])
    return stat,gap
if __name__=='__main__':
    print('L variance mean var_work sigma_square |dE2| norm2 min_gap dE2/L norm2/L^4 soft_frac')
    for L in [8,16,32,64,128]:
        (v,work,wvar,sig,c,z,s,cm,zm),gap=total(L)
        print(L,*('%.10g'%x for x in (v,work,wvar,sig,c,z,gap,c/L,z/L**4,cm/c)))
        assert gap>0
        if L==64:
            print('unit diagonal quartic', '%.12g'%((1-np.exp(-sig))/512), 'visibility %.10g'%np.exp(-sig))
            for e in (0,.01,.1,.25,.5,1,2):
                print('e',e,'cloud slope %.10g perturbative norm e²Z %.10g'%(.5*np.exp(-e**2*v/2),e**2*z))
