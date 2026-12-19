from weyl import *
from scipy.linalg import eigvalsh
def action(u,v,e):
    n=len(u);v=v[np.argsort(u)]
    C=np.triu(v[:,None]<v,1).astype(float)
    l=C@C
    w=C*(1-e)**l*(1-2*e*l/(1-e)+e**2*l*(l-1)/(2*(1-e)**2))
    B=2*n*e*(-np.eye(n)+2*e*w)
    D=(B+B.T)/2
    mu=eigvalsh(D)/(2*n*e)
    assert np.allclose(B,np.triu(B)) and np.allclose(np.diag(B),-2*n*e)
    # Re Gamma after division by the magnitude of the diagonal
    return [.5*np.log(2*n*e),*[np.log(mu**2+z**2).sum()/4 for z in (.05,.25)],np.mean(mu>0)]
for n in [100,200,400]:
    g=np.random.default_rng(324900+n);A=[]
    for _ in range(32):
        x,y=draw(g,n,0,3);u,v=draw(g,n,.9,3)
        A.append([[action(i,j,e) for i,j in [(x,y),(u,v),(u,1-v)]] for e in (.1,.2,.4)])
    A=np.array(A);save('action%d.dat'%n,A.reshape(-1,4))
    for i,e in enumerate([.1,.2,.4]):
        D=(A[:,i,1,1:3]-A[:,i,2,1:3])/2
        print(n,e,'retarded offset and flat offsets, positive fraction, odd SE',fmt(A[0,i,0,0],*A[:,i,0,1:3].mean(0)/n,A[:,i,0,3].mean(),*D.mean(0),*sem(D)))
