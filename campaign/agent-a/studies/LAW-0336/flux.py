from ar import np,ct,tempfile,subprocess,student,draw,N,kernel,norm
def run(lib,j):
    pos,h=draw(j)
    z=pos[:,3];x=pos[:,1]
    D=kernel(lib,pos)
    from scipy.sparse import tril
    L=tril(D,k=-1,format='csr')
    i=np.repeat(np.arange(N),np.diff(L.indptr))
    k=L.indices
    assert np.all(i>k)
    source=np.zeros(N);source[0]=1
    a0=1/16/(2*np.pi*np.sqrt(6))
    args=N,L.indptr.ctypes.data,k.ctypes.data
    def jac(A,g=a0):
        out=np.empty((3,N))
        lib.jets(*args,A.ctypes.data,g,out.ctypes.data)
        b,c,d=out
        return b,c*c-2*b*d
    def prop(A,q,g=a0):
        y=np.empty(N,dtype=np.complex128)
        lib.full(*args,A.ctypes.data,g,q,y.ctypes.data)
        return y
    def length(b):return np.linalg.norm(b)
    out=[]
    for q in (0,1,2,4,8):
        A=(x[i]-x[k])*np.cos(q*(z[i]+z[k])/2)*np.sinc(q*(z[i]-z[k])/(2*np.pi))
        b,f=jac(A)
        base=b*b
        assert length(b-(L@(source-a0*b))/norm)<1e-10
        assert length(jac(A,0.)[1])<1e-11
        if q==0:assert length(f)<1e-10
        else:assert length(f)>1e-10
        t=.01
        plus=prop(A,t)
        minus=prop(A,-t)
        assert length(plus-minus.conj())<1e-10
        fd=((abs(plus)**2+abs(minus)**2)/2-base)/t**2
        err=length(fd-f)/max(length(f),1e-8)
        assert q==0 or err<.001
        X=prop(A,5.)
        chi=.3*np.sin(5*x+z)
        Y=prop(A+chi[i]-chi[k],5.)
        assert length(Y-X*np.exp(5j*(chi-chi[0])))<1e-9
        J=abs(X)**2
        SU=(2*abs(prop(A,5*np.sqrt(1.5)))**2+base)/3
        # Independent reverse check of source Jacobian using a selected endpoint window.
        test=(h<.5).astype(float)
        from scipy.sparse.linalg import spsolve_triangular
        from scipy.sparse import eye
        K=L.astype(complex)
        K.data=np.exp(5j*A)
        H=eye(N,format='csr')+a0*K
        adj=spsolve_triangular(H.conj().T.tocsr(),test,lower=False)
        assert abs(test@X-adj.conj()@(K@source))<1e-8
        out.append([j,q,L.nnz,np.sum(base==0),base.sum(),f.sum()/base.sum(),length(f)/length(base),err,
           (J-base).sum()/base.sum(),length(J-SU)/length(base),length(f[test>0]),np.sum(f>1e-12),np.sum(f< -1e-12)])
    print('host',j,flush=True)
    return out
if __name__=='__main__':
    with tempfile.TemporaryDirectory() as d:
        f=d+'/flux.so'
        subprocess.run(['g++','-std=c++17','-shared','-O3','-fPIC','flux.cpp','ar_links.cpp','-o',f],check=True)
        lib=ct.CDLL(f)
        ptr=ct.c_void_p
        lib.links.argtypes=[ct.c_int,ptr,ptr,ct.c_int]
        for proc,n in [(lib.jets,1),(lib.full,2)]:
            proc.argtypes=[ct.c_int,ptr,ptr,ptr]+[ct.c_double]*n+[ptr]
            proc.restype=None
        a=np.array([run(lib,j) for j in range(8)])
        np.savetxt('flux.dat',a.reshape(-1,13),fmt='%.11g')
        for rows in a.transpose(1,0,2):
            def ci(v):
                return tuple('%.8g'%x for x in (v.mean(),student.ppf(.975,7)*v.std(ddof=1)/np.sqrt(8)))
            print('q',int(rows[0,1]),'net',*ci(rows[:,5]),'rms',*ci(rows[:,6]),'max FD norm err %.6g'%rows[:,7].max(),'finite',*ci(rows[:,8]),'color',*ci(rows[:,9]))
        print('zeros min max',np.min(a[:,:,3]),np.max(a[:,:,3]))
