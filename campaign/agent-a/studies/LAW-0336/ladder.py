from fix import ar,np,ct,tempfile,subprocess,student,massive,skew,eigh,ent,inner,compress,eigvalsh
def sample(lib,j):
    p,h=ar.draw(j)
    U,s,J=ar.host(ar.kernel(lib,p))
    D=massive(lib,p)
    X=skew(U.T@np.hstack([D@B for B in np.split(U,14,axis=1)]))
    out=[]
    for c in (0,1):
        k=2*ar.cut(ar.N,c)
        d,V=eigh(1j*X[:k,:k])
        CF=((V*abs(d))@V.conj().T).real/2
        for n,r in zip(ar.counts[:3],ar.radii[:3]):
            C,A=compress(U[:,:k],np.diag(s[:k]/2),J[:k,:k],h<r)
            E,B=compress(U[:,:k],CF,X[:k,:k],h<r)
            for den in (4,2):
                P=inner(A,n//den) if den==4 else np.eye(n)
                def val(C,A):
                    H=P.T@C@P;M=skew(P.T@A@P)
                    t=eigvalsh(1j*M,H)[len(M)//2:]
                    return ent(H,M),t.min(),t.max()
                a,u,v=val(C,A);b,y,z=val(E,B)
                out.append([j,c,n,den,a,b,2*(b-a),min(u,y),max(v,z)])
    print('host',j,flush=True)
    return out
with tempfile.TemporaryDirectory() as tmp:
    path=tmp+'/lib.so'
    subprocess.run(['g++','-std=c++17','-O3','-shared','-fPIC','ar_links.cpp','response.cpp','-o',path],check=True)
    lib=ct.CDLL(path)
    lib.links.argtypes=[ct.c_int,ct.c_void_p,ct.c_void_p,ct.c_int]
    lib.sweep.argtypes=[ct.c_int]+[ct.c_void_p]*4+[ct.c_double,ct.c_int]
    lib.sweep.restype=None
    a=np.vstack([sample(lib,j) for j in range(8)])
np.savetxt('ladder.dat',a,fmt='%.11g')
x=np.sqrt(24*np.pi*ar.counts[:3])
for c in (0,1):
    for d in (4,2):
        v=a[(a[:,1]==c)&(a[:,3]==d)]
        s=v[:,6].reshape(8,3)@(x-x.mean())/sum((x-x.mean())**2)
        print('rule denominator shift half95 dmin dmax',c,d,s.mean(),student.ppf(.975,7)*s.std(ddof=1)/np.sqrt(8),min(v[:,7]),max(v[:,8]))
