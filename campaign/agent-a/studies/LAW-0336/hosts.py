from ar import np,ct,tempfile,subprocess,student,draw,N,rho
from layers import opt
def rec(p):
    p=np.ascontiguousarray(p)
    y=np.zeros(193,dtype=np.int64)
    gap=lib.hist(len(p),p.ctypes.data,y.ctypes.data)
    return gap,y
data=[]
with tempfile.TemporaryDirectory() as d:
    src=d+'/hosts.so'
    subprocess.run(['g++','-O3','-std=c++17','-march=native','-fPIC','-shared','hosts.cpp','-o',src],check=True)
    lib=ct.CDLL(src);lib.hist.argtypes=[ct.c_int,ct.c_void_p,ct.c_void_p];lib.hist.restype=ct.c_double
    for j in range(8):
        p,h=draw(j)
        x=p[::48]
        r=x[:,None]-x[None,:]
        D=np.tril(r[:,:,0]**2>(r[:,:,1:]**2).sum(2),-1)
        assert np.array_equal(rec(x)[1],np.bincount(((D*1)@D)[D].clip(max=192),minlength=193))
        g,y=rec(p)
        data.append([j,g,*y])
bins=np.array(data)
np.savetxt('hosts.dat',bins,fmt='%.13g')
assert np.array_equal(bins[:,2],np.loadtxt('fix-zero.dat')[::12,1])
print('minimum normalized gap',bins[:,1].min())
V,S,_=opt(192,True)
models=[([1,-9,16,-8],1),([16,-344,1536,-2744,2176,-640],4),(list(map(float,V)),float(S))]
results=[]
for v,s in models:
    A=4/np.sqrt(6*rho)*(N*s-bins[:,2:2+len(v)]@v)
    results.append(A)
    print('layers',len(v),'mean sd',A.mean(),A.std(ddof=1),'orders',A)
X=results[0]
ix=np.random.default_rng(336888).integers(0,8,(10000,8))
norm=X[ix].std(axis=1)
assert min(norm)>0
for Y in results[1:]:
    ratio=Y[ix].std(axis=1)/norm
    delta=Y-X
    print('sd ratio and bootstrap',Y.std()/X.std(),*np.quantile(ratio,[.025,.975]),'paired diff half95',delta.mean(),student.ppf(.975,7)*delta.std(ddof=1)/np.sqrt(8))
