from kernel import *
from itertools import product

def check():
    d=4;n=8;p=.37;rho=n/volume(4)
    P,R=get(d,n,15)
    P=np.vstack((np.zeros(d),P,[2,0,0,0]))
    R=relation(P)
    h=intervals(R)
    u=np.exp(1j*phase(P))
    x=extend(R&(h==0),u)
    c=np.sqrt(p*rho/6)/(2*np.pi)
    z=solve(c*x*(1-p)**h,1,rho)[0,-1]
    a=0j
    for row in product([False,True],repeat=n):
        mask=np.ix_([True,*row,True],[True,*row,True])
        y=solve(c*x[mask]*covers(R[mask]),1,p*rho)
        a+=p**sum(row)*(1-p)**(n-sum(row))*y[0,-1]
    assert abs(z-a)<1e-12
    print('256-subset average',round(z.real,10),round(z.imag,10),'verified')
def test(n,r):
    P,R,h,L,A,U,w,X=data(4,n,r)
    g=np.exp(1j*np.arange(n)**2*.037)
    rot=g.conj()[:,None]*g
    Y=extend(L,U)
    assert np.max(abs(Y*rot-extend(L,U*rot)))<1e-9
    i,j,s,e=pairs(P,R)
    target=exact(4,s,w[i,j])
    result=[]
    for p in [1.,.25,n**(-1/3)]:
        c=np.sqrt(p*n/volume(4)/6)/(2*np.pi)
        B=c*(1-p)**h*Y
        K=solve(B,1,n/volume(4))
        assert np.max(abs(K[~R]))==0 and np.max(abs(K[L]-c*U[L]))<1e-10
        residual=(K-B)[i,j]*U[i,j].conj()-target
        row=[np.linalg.matrix_rank(1j*(K.T-K.conj()),tol=1e-9)] if r==0 else [0]
        for mask in [e<.5,e>1]:
            row.extend([np.mean(residual[mask].real),np.mean(abs(residual[mask])**2)**.5*8*np.pi])
        result.append(row)
    return result
if __name__=='__main__':
    check()
    for n in Ns:
        z=np.array([test(n,r) for r in reps])
        for t,p in enumerate([1.,.25,n**(-1/3)]):
            print('N p rank-first',n,p,int(z[0,t,0]),'bias and rms rest,fast',
                  *['%.6g(%.3g)'%(w.mean(),w.std(ddof=1)/np.sqrt(len(w))) for w in z[:,t,1:].T])
