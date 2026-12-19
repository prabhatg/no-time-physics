"""Single-cut electric centre and representation entropy, ground states."""
from cells import *
from chains import graph,setup,sector
from scipy.special import xlogy
def analyze(s,n):
    A,W,M,O,C=raw(s,n)
    H=A*n/(2*np.sqrt(2))+W*np.sqrt(2)/(32*n)+M*(.75 if s else 1)
    c,Q=eigh(C);P=Q[:,abs(c)<1e-9]
    e,Z=eigh(P.T@H@P)
    assert e[1]-e[0]>1e-8
    psi=P@Z[:,0]
    if s:
        weights=np.zeros(n-1);weights[n//2-1]=1
        _,V,_,_=setup(n,weights,unit=True)
        e,U=eigh(V.toarray()*4)
        labels=np.rint(np.sqrt(1+4*e)).astype(int)
        assert np.max(abs(labels**2-1-4*e))<1e-9
        weights=(U.T@psi)**2
    else:
        labels=graph(n,0,0)[1][:,n//2-1]
        weights=psi**2
    pp=np.array([weights[labels==q].sum() for q in np.unique(labels)])
    sh=-xlogy(pp,pp).sum()
    rep=pp@np.log(np.unique(labels)) if s else 0.
    # Bipartition site occupations. Fixed color counts mean one fermion
    # reordering sign per occupation block, irrelevant to singular values.
    masks=sector(n,n//2)[1];lo=2**(n//2)
    z=np.zeros((lo**(s+1),lo**(s+1)))
    i=masks%lo;j=masks//lo
    if s:
        i=(i[:,None]*lo+i).ravel();j=(j[:,None]*lo+j).ravel()
    z[i,j]=psi
    p=np.linalg.svd(z,compute_uv=False)**2
    total=-xlogy(p,p).sum()
    assert total+1e-9>=sh+rep
    print('color n full Shannon rep residual',s,n,total,sh,rep,total-sh-rep)
for n in [2,4,6]:
    for s in [0,1]:analyze(s,n)
def energies(s):
    n=6
    A,W,M,O,C=raw(s,n)
    H=A*n/(2*np.sqrt(2))+W*np.sqrt(2)/(32*n)+M*(.75 if s else 1)
    c,Q=eigh(C);P=Q[:,abs(c)<1e-9]
    return np.linalg.eigvalsh(P.T@H@P)
a,b=map(energies,[0,1])
q=(a[:,None]+b[None,:]).ravel()
i=np.argsort(q);k=np.argmin(np.diff(q[i]))
r,s=i[k:k+2]
gap=q[s]-q[r];beta=.25
prob=gibbs(q)
p=prob[r]+prob[s]
print('resonant pair',divmod(r,len(b)),divmod(s,len(b)),'gap',gap,'lower p',prob[r],'upper p',prob[s])
print('bit cost per identified event',np.log(2)/beta,'flag cost at lower weight',-(xlogy(prob[r],prob[r])+xlogy(1-prob[r],1-prob[r]))/beta)
