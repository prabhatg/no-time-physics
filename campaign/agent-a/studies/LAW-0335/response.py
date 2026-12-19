import ar
from ar import np,ct,tempfile,subprocess,student,sparse
from scipy.special import expn
from scipy.integrate import quad
M=1/16
orig=ar.kernel
def massive(lib,p):
    D=orig(lib,p)
    if len(p)!=ar.N:return D
    L=sparse.tril(D,k=-1,format='csr')/ar.norm
    Lt=L.T.tocsr()
    g=M*ar.norm/np.sqrt(ar.rho)
    def solve(x,reverse):
        x=np.ascontiguousarray(x)
        y=np.empty_like(x)
        A=Lt if reverse else L
        assert A.indices.dtype==np.int32 and A.indptr.dtype==np.int32
        lib.sweep(len(p),A.indptr.ctypes.data,A.indices.ctypes.data,x.ctypes.data,y.ctypes.data,g,reverse)
        return y
    q=np.random.default_rng(335).normal(size=len(p))
    for i,A in enumerate([L,Lt]):
        r=solve(q,i)
        assert abs(r+g*(A@r)-A@q).max()<1e-9
    def mv(x):return ar.norm*(solve(x,0)-solve(x,1))
    O=sparse.linalg.LinearOperator(D.shape,matvec=mv,dtype=float)
    O.nnz=D.nnz # ar.run logs parent link count for pairing
    return O
ar.kernel=massive
with tempfile.TemporaryDirectory() as tmp:
    path=tmp+'/lib.so'
    subprocess.run(['g++','-std=c++17','-O3','-shared','-fPIC','ar_links.cpp','response.cpp','-o',path],check=True)
    lib=ct.CDLL(path)
    lib.links.argtypes=[ct.c_int,ct.c_void_p,ct.c_void_p,ct.c_int]
    lib.sweep.argtypes=[ct.c_int]+[ct.c_void_p]*4+[ct.c_double,ct.c_int]
    lib.sweep.restype=None
    a=np.vstack([ar.run(lib,j) for j in range(8)])
    np.savetxt('response.dat',a,fmt='%.12g')
