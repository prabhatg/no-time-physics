"""Finite Euclidean gauge-matter determinant sum. No sampling."""
import numpy as np
from scipy.special import logsumexp
from math import pi
I=np.eye(2);X=np.array([[0,1],[1,0]]);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1])
def kron(*a):
    out=1.
    for b in a:out=np.kron(out,b)
    return out
gam=[kron(X,s) for s in [X,Y,Z]]+[kron(Y,I)]
links=[np.cos(t)*I+1j*np.sin(t)*s for s,t in zip([X,Y,Z,X],[.31,.47,.53,.67])]
sites=np.arange(16);nb=[sites^(1<<j) for j in range(4)]
def operators(twist,gauge=False):
    S=np.eye(32,dtype=complex)*8
    F=np.eye(128,dtype=complex)*4
    G=np.array([np.cos(.39*i)*I+1j*np.sin(.39*i)*Y if gauge else I for i in sites])
    for mu in range(4):
        U=np.zeros_like(S)
        for i,j in enumerate(nb[mu]):
            U[2*i:2*i+2,2*j:2*j+2]=G[i]@links[mu]@G[j].conj().T
        if mu==0:U*=np.exp(.5j*twist)
        S-=U+U.conj().T
        if mu==3:U*=1j
        F-=.5*(kron(U,np.eye(4)-gam[mu])+kron(U.conj().T,np.eye(4)+gam[mu]))
    return S,F
def logweight(a,S,F,extra,check=False):
    s=S+np.diag((.7**2+extra)*np.repeat(a*a,2))
    f=F+np.diag(.45*np.repeat(a,8))
    l=-np.linalg.slogdet(s)[1]+2*np.linalg.slogdet(f)[1]
    if check:
        spectrum=np.linalg.eigvalsh(s)
        assert min(spectrum)>0
        alt=-np.log(spectrum).sum()+np.log(np.linalg.eigvalsh(f.conj().T@f)).sum()
        assert abs(l-alt)<1.e-8
        print('eigenvalue check',l,alt-l)
    return l
def run():
    b=((np.arange(65536)[:,None]>>sites)&1).astype(np.int64)
    # Every orbit under periodic translations contributes its exact multiplicity.
    reps=np.min([b[:,sites^j]@(1<<sites) for j in sites],axis=0)
    keys,counts=np.unique(reps,return_counts=True)
    print('representatives',len(keys),'total',counts.sum())
    y=b[keys];high=y.sum(1)
    J=sum((y!=y[:,j]).sum(1) for j in nb)
    a=.9+.2*y
    Vol=high*1.1**4+(16-high)*.9**4
    spin=2*y-1;pair=np.mean(spin*spin[:,sites^15],axis=1)
    mag=spin.mean(1)
    print('link commutator norm',np.linalg.norm(links[0]@links[1]-links[1]@links[0]))
    O=operators(0);T=operators(pi/2)
    for i in (0,111,2323,-1):
        for theta,arr in [(0,O),(pi/2,T)]:
            j=logweight(a[i],*arr,0,True)
            assert abs(j-logweight(a[i],*operators(theta,True),0))<1.e-9
            assert abs(j-logweight(a[i,sites^11],*arr,0))<1.e-9
    W=[]
    for arr,d in [(O,0),(O,.25),(T,0)]:
        W.append(np.log(counts)-.15*J+np.array([logweight(r,*arr,d) for r in a]))
    bins=[]
    for n in range(17):
        for j in np.unique(J[high==n]):
            sel=(high==n)&(J==j)
            bins.append([n,j,counts[sel].sum(),*[logsumexp(w[sel]) for w in W]])
    np.savetxt('weight.csv',bins,fmt='%.15g',delimiter=',',comments='',header='upper,unlike,count,logZ,logZ_mass,logZ_twist')
    for mode in range(4):
        mask=[high>=0,high==8,(high==8)&(J==16),high>=0][mode]
        assert mask.any()
        def read(d):
            val=[]
            for w in W:
                z=w[mask]-d*Vol[mask]-(.1*(high[mask]-8)**2 if mode==3 else 0)
                norm=logsumexp(z)
                p=np.exp(z-norm);V=p@Vol[mask]
                val.append([-norm,V,p@(Vol[mask]-V)**2,p@J[mask],p@pair[mask]-(p@mag[mask])**2])
            M=np.array(val)
            M[1:,0]-=M[0,0]
            return M
        start=read(0)
        print('ensemble count',mode,counts[mask].sum(),'rows base, mass, twist. F or deltaF, volume, variance, gradient, correlation')
        print(start)
        for d in [-.5,.5]:
            t=read(d)
            shift=t-start
            print('shift',d,'mean V',t[0,1],'response difference',shift[1:,0])
            if mode in (1,2):
                shift[0,0]-=d*start[0,1]
                assert abs(shift).max()<1e-9
            else:assert abs(shift[0,1])>.001
        if mode==2:assert min(abs(start[1:,0]))>1e-9
        err=(read(.00001)[0,1]-read(-.00001)[0,1])/.00002+start[0,2]
        print('susceptibility error',err)
        assert abs(err)<1e-5
if __name__=='__main__':run()
