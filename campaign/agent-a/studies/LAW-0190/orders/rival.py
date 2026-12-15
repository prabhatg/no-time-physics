from field import smeared,get,volume,intervals,extend,pairs,straight,exact,inverse
from scipy.linalg import solve_triangular
import numpy as np,csv
def repair(H,T,rho,a):
    # T includes the bundle transport. Reuse common A and original massless contact.
    A=a*(np.eye(len(H))-H)
    V=(A@T)@A/(8*np.pi*rho)
    assert np.max(abs(np.diag(V)))==0
    lhs=inverse(H,a,rho,0)
    I=np.eye(len(H))
    mass=rho*solve_triangular(A+V,I)
    change=-solve_triangular(I+T@A/(8*np.pi*rho),T,unit_diagonal=True)/(8*np.pi)
    assert np.max(abs(change-(mass-lhs)))<1e-9
    assert np.max(abs(lhs@V@lhs/rho-T/(8*np.pi)))<1e-9
    return lhs,change,np.linalg.norm(H@T-T@H)
def one(n,r):
    P,R=get(4,n,r)
    h=intervals(R);L=R&(h==0)
    rho=n/volume(4);e=n**(-1/3);a=4*np.sqrt(e*rho/6)
    w=smeared(4,e,n);H=w[h]*R
    U,W=straight(P)
    X=extend(L,U)
    p,q,z=repair(H,R.astype(float),rho,a)
    y,v,_=repair(H*X,X,rho,a)
    i,j,s,eta=pairs(P,R)
    f=exact(4,s,W[i,j],f=0)
    c=exact(4,s,W[i,j]);c0=exact(4,s,W[i,j],m=0)
    d=v[i,j]*U[i,j].conj()
    B=y[i,j]*U[i,j].conj()-p[i,j]
    tests=[q[i,j]-f,d+B-c,d-c+c0,B-c0]
    for b,m in enumerate([eta<.5,eta>1]):
        yield [n,r,b,m.sum(),z,*[np.mean(abs(t[m]*8*np.pi)**2) for t in tests]]
with open('rival.csv','w') as stream:
    w=csv.writer(stream,lineterminator='\n')
    w.writerow('N r band pairs commutator freeMSE chargedMSE incrementMSE masslessMSE'.split())
    print('N band min_commutator_Frobenius RMS free charged charged-increment massless-charged')
    for n in [128,256,512]:
        rows=np.array([z for r in range(12) for z in one(n,r)])
        for row in rows:w.writerow(['%.10g'%x for x in row])
        for b in range(2):
            z=rows[rows[:,2]==b]
            print(n,b,'%.5g'%z[:,4].min(),*['%.7g'%x for x in np.sqrt(np.average(z[:,5:],axis=0,weights=z[:,3]))],flush=True)
