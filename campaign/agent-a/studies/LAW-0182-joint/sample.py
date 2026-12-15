from anis import *
def winding(A,G,verify=False):
    # D row at last t hops forward on negative spin, row zero hops backward on positive spin.
    u=np.exp(1j*A[-1,:,:,3]).ravel().repeat(2)
    j=(4*np.arange(36)[:,None]+np.arange(2)).ravel()
    a=np.r_[1584+2+j,j]
    b=np.r_[2+j,1584+j]
    K=np.r_[u,u.conj()][:,None]*G[np.ix_(b,a)]
    s=np.repeat([1.,-1.],72)
    Q=s[:,None]*K
    first=1j*np.trace(Q)
    second=np.sum(Q*Q.T)-np.trace(K)+first**2
    assert abs(first.imag)+abs(second.imag)<1e-10
    out=[-second.real]
    for h in [.1,.05]:
        r=np.linalg.det(np.eye(144)+np.expm1(1j*h*s[:,None])*K)
        assert abs(r.imag)<1e-10
        rr=np.linalg.det(np.eye(144)+np.expm1(-1j*h*s[:,None])*K)
        out.append((2-r.real-rr.real)/(h*h))
        if verify:
            B=A.copy();B[-1,:,:,3]+=h
            assert abs(np.exp(invert(B,2)[0]-invert(A,2)[0])-r)<1.e-9
    assert abs(out[0]-(4*out[2]-out[1])/3)<1e-8
    return out
def diagnostics(A,G):
    # W=2 spin trace norm, no disconnected pseudoscalar (normal reflection)
    S=G.reshape(432,4,432,4)
    gamma5=gamma[0]@gamma[1]@gamma[2]@gamma[3]
    assert np.max(abs(np.einsum('iaib,ba->i',S,gamma5)))<1e-10
    N=(abs(S)**2).sum((1,3)).reshape(12,36,12,36).sum((1,3))/432
    v=np.arange(12)
    pair=[N[v,(v+t)%12].sum() for t in range(1,7)]
    js=np.arange(432).reshape(12,6,6)
    out=[]
    for i in [1,2]:
        nbr=np.roll(js,-1,axis=3-i)
        d=A[...,0].ravel()[nbr]-A[...,0]
        m=np.trace(S[nbr,:,js,:],axis1=-2,axis2=-1)/4
        r=np.exp(-1j*d)*m
        odd=(m-r).imag/2
        o=np.sin(d)
        assert np.max(abs(o*odd-(1-np.cos(d))*(m+r).real/2))<1e-12
        out.append([m.real.mean(),r.real.mean(),(.5*(m+r).imag*o).mean(),*(np.mean(odd*np.roll(o,h,0)) for h in range(7))])
    return [*pair,*np.mean(out,0)]
if __name__=='__main__':
    folder,k=Path(sys.argv[1]),int(sys.argv[2])
    tag=['2601','2611'][k//4]
    data=np.fromfile(folder/(tag+'.bin')).reshape(128,12,6,6,4)
    X=np.loadtxt(folder/(tag+'.fields'))
    for j in range(32*(k%4),32*(1+k%4)):
        A=data[j]
        out=[]
        for eta in [1.,.98,1.02]:
            w,G=invert(A,2,eta=eta)
            C=np.array(matter(A,G)+matter(A,G,True))
            if eta==1:
                assert np.max(abs(C-X[j,17:]))<1.e-8 and abs(w-X[j,2])<1.e-8
                out+=winding(A,G,j==0)+diagnostics(A,G)
            else:
                out.extend([w-X[j,2],*C])
        print(tag,j,*('%.12g'%v for v in out))
