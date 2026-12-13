"""Static graph, scattering boundary and stationary cut currents."""
import csv
from itertools import combinations, product
import numpy as np
from scipy.linalg import solve

def check(a,b=0,tol=1e-9):
    err=np.max(abs(np.asarray(a)-b))
    assert err<tol,(err,a,b)
    return err

def save(name,rows):
    with open(name+'.csv','w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader();w.writerows(rows)

def graph(n,d,shift=0,bridge=1):
    X=list(combinations(range(2*n),n))
    def count(x):return sum(i>=n for i in x)
    nodes=[(0,x) for x in X if count(x)<=1]+[(1,x) for x in X]
    where={u:i for i,u in enumerate(nodes)}
    H=np.zeros((len(nodes),)*2)
    for i,(m,x) in enumerate(nodes):
        for p,r in enumerate(x):
            y=x[:p]+(r+1,)+x[p+1:]
            if (m,y) in where:
                j=where[m,y]; H[i,j]=H[j,i]=-1
        if not m and count(x)==1:
            j=where[1,x];H[i,j]=H[j,i]=-bridge*d**int(n in x)
        H[i,i]=((0 in x)*int(shift!=0)-(2*n-1 in x)*int(shift==2))/8
    ports=[0,where[1,X[0]],where[1,X[-1]]]
    return H,ports,np.array([count(x) if m else -1 for m,x in nodes])

def scatter(n,d,E=.6,shift=0,bridge=1):
    H,p,k=graph(n,d,shift,bridge)
    P=np.eye(len(k))[:,p]; v=np.sqrt(4-E*E); z=(-E+1j*v)/2
    M=E*np.eye(len(H))-H+z*(P@P.T)
    psi=solve(M,1j*v*P)
    S=psi[p]-np.eye(3)
    f=abs(S[:,0])**2
    err=max(check(S,S.T),check(S.conj().T@S,np.eye(3)),check(M@psi,1j*v*P))
    u=psi[:,0]
    current=-2*(u.conj()[:,None]*H*u).imag/v
    net=lambda mask: current[np.ix_(~mask,mask)].sum()
    cuts=[net(k>=j) for j in range(2,n+1)]
    err=max(err,check(net(k>=0),sum(f[1:])),check(cuts,f[2]))
    return S,net(k>=0),cuts,err

def probabilities(n,E=.6,shift=0):
    return np.array([abs(scatter(n,d,E,shift)[0][:,0])**2 for d in (1,-1)])

def run():
    rows=[];attacks=[];pack=[]
    for n,E,shift,d in product((2,4),(-.7,.6,1.1),range(3),(1,-1)):
        S,net,cuts,err=scatter(n,d,E,shift)
        r,q,t=abs(S[:,0])**2
        rows.append(dict(n=n,E=E,shift=shift,d=d,reflection=r,revoked=q,complete=t,
            netBridge=net,cut2=cuts[0],cut3=cuts[1] if n==4 else '',cut4=cuts[-1] if n==4 else '',err=err))
        # Reciprocal echo in the channel basis. All outputs, with payloads reversed.
        incoming=S[:,0].conj()
        check(S@incoming,[1,0,0])
        check(abs(S[:,0]*np.exp(13j*np.arccos(-E/2)))**2,[r,q,t])
        for phase in (1,-1,1j):
            # In dressed basis, incident revoke wave carries the matching sign record.
            out=S@np.array([1,phase,0])/np.sqrt(2)
            check(out.conj()@out,1)
            attacks.append(dict(n=n,E=E,shift=shift,d=d,phase=phase,complete=abs(out[2])**2,
              incoherent=(abs(S[2,0])**2+abs(S[2,1])**2)/2,returnFromDoneOnly=t,
              echoError=abs((S@incoming)[0]-1)))
    save('flux',rows);save('overlap',attacks)
    for n in (2,4):
        check(abs(scatter(n,1,bridge=0)[0][:,0])**2,[1,0,0])
        for shift in range(3):
            prev=None
            for order in (64,128):
                x,w=np.polynomial.legendre.leggauss(order)
                F=sum(p*probabilities(n,.6+.05*u,shift)/2 for u,p in zip(x,w))
                err=check(F,prev,1e-7) if prev is not None else 0.
                prev=F
                eta=(F[0,2]-F[1,2])/sum(F[:,2])
                pack.append(dict(n=n,shift=shift,order=order,reflection=F[:,0].mean(),
                    revoked=F[:,1].mean(),complete=F[:,2].mean(),plus=F[0,2],minus=F[1,2],eta=eta,error=err))
    save('packet',pack)
    print('max matrix / current error',max(r['err'] for r in rows))
    print('max quadrature change',max(r['error'] for r in pack))
    print('n=4 E=.6',probabilities(4))
if __name__=='__main__':run()
