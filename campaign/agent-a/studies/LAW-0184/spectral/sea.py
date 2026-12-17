from renew import setup,half,coo_matrix,np,sys,Path,matrix
from scipy.sparse import eye
from scipy.sparse.linalg import splu
def sea(A):
    T,L=A.shape[:2];V=T*L*L
    _,r,c,s,e=setup(T,L)
    a=A[...,1:].ravel()
    H=coo_matrix((s*np.exp(1j*np.r_[a,-a])[e],(r,c)),shape=(2*V,2*V)).tocsr()
    S=4.1*eye(V,format='csc')-(H[V:,:V]@H[:V,V:]).tocsc()/4.1
    LU=splu(S,permc_spec='NATURAL')
    return 2*(V*np.log(4.1)+np.log(abs(LU.U.diagonal())).sum())
root=Path(sys.argv[1])
k=int(sys.argv[2])
h=k//2
data=np.fromfile(root/f'{h}.bin').reshape(1024,24,6,6,4)
for j in range(k%2*512,(k%2+1)*512):
    A=data[j]
    d=sea(A)
    if j%512==0:assert abs(half(A)[0]-d)<1e-8
    print(h,j,*('%.11g'%x for x in [d,*matrix(A)]))
