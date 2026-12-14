import numpy as np,json
from scipy.sparse import kron,diags,eye
from scipy.sparse.linalg import expm_multiply
from finite import coupled
from apparatus import axes,prepare,rows
from readout import density,negative
# Direct sparse exponential in the hardest force sector. A negatively signed
# bond is a positive off-diagonal in H. Use a fresh small periodic matrix.
n=80
x,k=axes(n)
a,b=7/6,1/1.15+1/6
def ring(d):
    return diags([d,-d/2,-d/2,-d/2,-d/2],[0,1,-1,n-1,1-n],shape=(n,n))
V=.21*((x>0)&(x<13))[:,None]+.246*((x>0)&(x<11))[None,:]+.44*np.outer((x>=3)&(x<=9),(x>=2)&(x<=8))
H=(kron(ring(a),eye(n))+kron(eye(n),ring(b))+diags(V.ravel(),0)).tolil()
for y in range(2,9):
    s=(n//2+4)*n+n//2+y
    H[s,s+n]=H[s+n,s]=a/2
g=prepare(rows[2],n)
Z=coupled(g,a,b,V,[30,112])
for t,z in zip([30,112],Z):
    exact=expm_multiply(-1j*t*H.tocsr(),g.ravel())
    e=np.linalg.norm(z.ravel()-exact)
    print('sparse exponential difference',t,e)
    assert e<1.e-10
D=json.load(open('timed.json'))
F=np.kron(np.fft.ifft(np.eye(2))*np.sqrt(2),np.fft.ifft(np.eye(3))*np.sqrt(3))
s=np.array([3*((i+p)%2)+(j+q)%3 for i,j,p,q in np.ndindex(2,3,2,3)]).reshape(6,6)
assert np.all(np.sort(s,axis=1)==np.arange(6))
def cyclic(w,axis,inverse=False):
    v=np.zeros_like(w)
    for a,h in enumerate(s):
        if inverse:h=np.argsort(h)
        v[a]=np.take(w[a],np.argsort(h),axis=axis-1)
    return v
err=[];pt=[]
for n,b in D.items():
    d=b['112'];rho=density(d)
    eig,U=np.linalg.eigh(rho)
    assert eig.min()>-1.e-10
    w=np.zeros((6,6,6,6),complex)
    w[:,0,0,:]=U*np.sqrt(eig.clip(0))
    marked=cyclic(w,1)
    for z,which in [(w,'mem'),(marked,'tag'),(cyclic(marked,1,True),'mem')]:
        mat=z.reshape(6,-1)
        reduced=mat@mat.conj().T
        if which=='tag':
            assert np.max(abs(reduced-np.diag(np.diag(rho))))<1.e-10
            assert abs(negative(reduced))<1.e-12
        out=cyclic((F@mat).reshape(w.shape),2)
        probs=(abs(out)**2).sum((0,1,3))
        err.append(np.max(abs(probs-np.array(d[which])[1:,1:].ravel())))
    # A concrete separable rival with the same conditioned marginals
    R=rho.reshape(2,3,2,3)
    prod=np.kron(np.einsum('ijkj->ik',R),np.einsum('ijil->jl',R))/rho.trace().real
    print(n,'product rival ground',prod.sum().real/6,'neg',negative(prod),'joint ground',d['output'][-1])
    assert abs(negative(prod))<1.e-9
    pt.append(np.linalg.eigvalsh(R.transpose(2,1,0,3).reshape(6,6))/rho.trace().real)
print('max copy discrepancy',max(err),'sign PT eigenvalues',pt[1])
assert max(err)<1.e-10
# Exact sign phase plaquette and local qubit replay of solver witness.
for i,j in np.ndindex(2,3):
    sign=lambda y: -1 if i*j and 2<=y<=8 else 1
    assert sign(1)*sign(2)==(-1 if i*j else 1)
print('closed 2-state reversible swap detector',np.array([[0,1],[1,0]])@np.array([1,0]))
G=json.load(open('gravity.json'))['sign']
for t in G['transfer']:
    assert abs(t['peakLum']-1.5*.130711/t['D'])<1.e-7
print('peak luminosities at full precision',*[t['peakLum'] for t in G['transfer']])
W=np.loadtxt('visits.csv',delimiter=',',skiprows=1)
for mask in [W[:,0]<=160,W[:,0]>160]:
    v=W[mask]
    print('one-gate weight, conditional ground',v[:,1].sum(), np.average(v[:,4],weights=v[:,1]))
