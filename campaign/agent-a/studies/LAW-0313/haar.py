"""Independent one-edge quadrature. Verify all necessary Haar moments first."""
import numpy as np
from itertools import product,permutations
I=np.eye(3,dtype=complex);w=np.exp(2j*np.pi/3)
F=w**np.outer(np.arange(3),np.arange(3))/np.sqrt(3)
S=np.diag([1,w,w]);P=I[[0,2,1]]
X=I[[2,0,1]];Z=np.diag([1,w,w*w])
B=[I,F,S@F,S@S@F]
def powm(a,n):return np.linalg.matrix_power(a,n)
lifts=[]
for i,j,r,s,U in product(range(3),range(3),range(2),range(3),B):
    g=powm(X,i)@powm(Z,j)@U@powm(S,s)@powm(P,r)
    g*=np.exp(-1j*np.angle(np.linalg.det(g))/3)
    lifts.extend([g,w*g,w*w*g])
U=np.array(lifts);n=len(U)
assert n==648 and np.max(abs(np.linalg.det(U)-1))<1e-11
A=U.reshape(n,9)
AA=(A[:,:,None]*A[:,None,:]).reshape(n,81)
eps=np.zeros((3,3,3))
for p in permutations(range(3)):eps[p]=np.linalg.det(I[list(p)]).real
T=np.einsum('ijk,abc->iajbkc',eps,eps).reshape(81,9)/6
D=np.eye(3)
def M(s):return np.einsum(s+'->iajbkcld',D,D,D,D).reshape(81,81)
Q=(M('ik,jl,ac,bd')+M('il,jk,ad,bc'))/8-(M('ik,jl,ad,bc')+M('il,jk,ac,bd'))/24
for val in [A.mean(0),A.T@A.conj()/n-np.eye(9)/3,AA.T@A/n-T,AA.T@AA.conj()/n-Q,AA.T@AA/n,AA.T@A.conj()/n]:
    assert abs(val).max()<1e-10
print('balanced moments 1,2 and center, determinant moments passed')
def v(a,b):return np.outer(a,b.conj())
def sym(a,b):return (np.kron(a,b)+np.kron(b,a))/2
def traceless(a,b):return (v(a,b)-I*(b.conj()@a)/3).ravel()
def unit(x):return x/np.linalg.norm(x)
L=F@S@F;R=S@F
for x,y in [(0,0),(1,1),(.4+.3j,-.2+.6j),(1,0)]:
    a=L[:,0];b=L@unit(np.array([x,np.sqrt(1-abs(x)**2),0]))
    c=R[:,0];d=R@unit(np.array([y,np.sqrt(1-abs(y)**2),0]))
    for k in [1,.5]:
        W=(1+k*((U@c)@a.conj()).real)*(1+k*((U@d)@b.conj()).real)
        g=np.einsum('s,sij->ij',W,U)/n
        h=np.einsum('s,sij,skl->sikjl',W,U,U).mean(0).reshape(9,9)
        h=(h+h.reshape(3,3,9).swapaxes(0,1).reshape(9,9))/2
        j=np.einsum('s,sij,skl->sikjl',W,U,U.conj()).mean(0).reshape(9,9)
        j-=W.mean()*v(I.ravel(),I.ravel())/3
        pred=k/6*(v(a,c)+v(b,d))+k*k/24*v(np.cross(a,b).conj(),np.cross(c,d).conj())
        hs=k*k/24*v(sym(a,b),sym(c,d))
        js=k*k/32*(v(traceless(a,b),traceless(c,d))+v(traceless(b,a),traceless(d,c)))
        assert abs(W.mean()-1-k*k/6*(np.conj(x)*y).real)<1e-9
        for obs,ref in [(g,pred),(h,hs),(j,js)]:assert abs(obs-ref).max()<1e-9
        print('projected 3,6,8 passed',x,y,k)
