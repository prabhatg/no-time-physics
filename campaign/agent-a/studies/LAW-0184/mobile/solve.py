"""Wilson Dirac in charge doublet basis on one C* direction."""
from pathlib import Path
import sys
import numpy as np
from scipy.sparse import coo_matrix,eye
from scipy.linalg.lapack import zgetrf,zgetrs
from itertools import combinations
I=np.eye(2)
X=np.array([[0.,1],[1.,0]])
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1.,-1])
gamma=[np.kron(X,M) for M in (X,Y,Z)]+[np.kron(Z,I)]
picks=[(1,0,0),(1,1,0),(1,0,1),(3,0,0),(0,0,0),(2,0,0),(0,1,0),(0,0,1)]
class Box:
 def __init__(self,N=4,L=4,T=8):
    V=T*L*L*N
    self.shape=(T,L,L,N)
    self.T,self.N,self.L,self.V=T,N,L,V
    t,z,y,x=self.coords=np.indices(self.shape).reshape(4,V)
    self.k=np.array(picks)*np.pi/[N,L/2,L/2]
    self.sign=(-1)**np.array(picks)[:,0]
    self.waves=np.exp(1j*self.k@np.array([x,y,z])[:,:V//T])/np.sqrt(V//T)
    pos=self.pos=np.argsort(np.argsort((x+y+z+t)%2,kind='stable'))
    ds=self.dst=np.array([np.roll(np.arange(V).reshape(self.shape),-1,axis=i).ravel() for i in range(3,-1,-1)])
    self.flip=np.ones((4,V));self.flip[0,x==N-1]=-1
    rows=[];cols=[];vals=[];links=[]
    for i in range(4):
     for s in [0,1]:
        l=2*pos+s
        r=2*pos[ds[i]]+(s^(self.flip[i]<0))
        time=1-2*((i==3)&(t==T-1))
        for j in [1,-1]:
            a,d=(l,r) if j==1 else (r,l)
            g=-(np.eye(4)-j*gamma[i])/2
            u,v=np.nonzero(g)
            rows.extend((4*a[:,None]+u).ravel())
            cols.extend((4*d[:,None]+v).ravel())
            vals.extend((time[:,None]*g[u,v]).ravel())
            links.extend(np.repeat(4*np.arange(V)+i+4*V*int(j*(1-2*s)<0),len(u)))
    self.row,self.col,self.val,self.link=map(np.array,(rows,cols,vals,links))
 def H(self,A):
    u=np.exp(2j*A.ravel())
    return coo_matrix((self.val*np.r_[u,u.conj()][self.link],(self.row,self.col)),shape=(self.V*8,)*2).tocsr()
 def lines(self,A):
    # Wilson string around x. A(x+N)=-A(x).
    a=A[:,0].reshape(self.shape)
    return np.exp(1j*(np.sum(a,axis=3,keepdims=True)-2*(a.cumsum(axis=3)-a))).reshape(self.T,-1)
 def gauge(self,A,g):
    return A+g[:,None]-(self.flip*g[self.dst]).T
 def faces(self,A):
    return np.stack([A[:,i]+self.flip[i]*A[self.dst[i],j]-self.flip[j]*A[self.dst[j],i]-A[:,j] for i,j in combinations(range(4),2)])
 def solve(self,A,check=False):
    V,T=self.V,self.T
    H=self.H(A)
    n=4*V;mass=getattr(self,"mass",4.1)
    B,C=H[:n,n:],H[n:,:n]
    S=(-C@B/mass).toarray(order='F')
    S[np.diag_indices(n)]+=mass
    lu,p,err=zgetrf(S,overwrite_a=True);assert not err
    v=np.diag(lu)
    assert abs(np.exp(1j*np.angle(v).sum())*(-1)**int(sum(p!=np.arange(n)))-1)<1e-8
    det=.5*(n*np.log(mass)+np.log(abs(v)).sum())
    nw=len(self.k);nt=T*nw*4; size=V//T
    rhs=np.zeros((2*n,nt+8),complex,order='F')
    idx=8*self.pos.reshape(T,size,1,1)+np.arange(8).reshape(1,1,2,4)
    W=self.lines(A)
    phi=self.waves[None,:,:,None]*np.stack([W,W.conj()],2)[:,None,:,:]*np.stack([np.ones(nw),self.sign],-1)[None,:,None,:]/np.sqrt(2)
    for j in range(T):
        for k in range(nw):
            rhs[idx[j],4*(j*nw+k)+np.arange(4)]=phi[j,k,:,:,None]
    rhs[8*self.pos[0]+np.arange(8),nt+np.arange(8)]=1
    o,err=zgetrs(lu,p,np.asfortranarray(rhs[n:]-C@rhs[:n]/mass),overwrite_b=True)
    assert err==0
    e=(rhs[:n]-B@o)/mass
    sol=np.vstack([e,o])
    if check:
        assert np.max(abs((H@sol+mass*sol)-rhs))<1e-9
        if V<=128:
            sign,value=np.linalg.slogdet(H.toarray()+mass*np.eye(2*n))
            assert abs(sign-1)<1e-9 and abs(det*2-value)<1e-8
    # Point source neutral connected norm. Include both charge components.
    norm=(abs(sol[idx,nt:])**2).sum((1,2,3,4))/2
    norm=.5*(norm+np.roll(norm[::-1],1))
    r=np.zeros((nw,T))
    for j in range(T):
        M=sol[idx[j],:nt].reshape(2*size,4,T,nw,4)
        d=M[:,0,:,:,0]+M[:,1,:,:,1]-M[:,2,:,:,2]-M[:,3,:,:,3]
        q=np.einsum('ki,itk->kt',phi[j].reshape(nw,-1).conj(),d).real
        r[:,(j-np.arange(T))%T]+=q*(1-2*(np.arange(T)>j))/T
    r=.5*(r+np.roll(r[:,::-1],1,axis=1))
    return np.r_[det,r[:,1:T//2+1].ravel(),norm[:T//2+1]]
def trial():
    rng=np.random.default_rng(184)
    for N,L,T in [(2,2,4),(4,4,8)]:
        b=Box(N,L,T);A=rng.normal(size=(b.V,4));g=rng.normal(size=b.V)
        a=b.solve(A,True);other=b.gauge(A,g)
        assert max(abs(a-b.solve(other)))<1e-8
        assert np.max(abs(np.exp(1j*b.faces(other))-np.exp(1j*b.faces(A))))<1e-9
        assert np.max(abs(b.lines(other).ravel()-b.lines(A).ravel()*np.exp(2j*g)))<1e-9
        print('Gauge and inversion checks',N,L,T)
    a=b.solve(np.zeros((b.V,4)),True)
    M=a[1:33].reshape(8,4)
    foo=np.arccosh((M[:,2]+M[:,0])/(2*M[:,1]))
    d=1.1+np.sum(1-np.cos(b.k),1)
    E=np.arccosh((1+d*d+np.sum(np.sin(b.k)**2,1))/(2*d))
    print('Free control',*(f'{e:.10g}' for e in foo))
    assert max(abs(foo-E))<1e-9
if __name__=='__main__':
 if len(sys.argv)==1:trial()
 else:
    root=Path(sys.argv[1]);key=sys.argv[2]
    b=Box(*map(int,sys.argv[3:6]))
    for a in np.fromfile(root/(key+'.bin')).reshape(-1,b.V,4):
        print(*('%.12g'%v for v in b.solve(a)),flush=True)
