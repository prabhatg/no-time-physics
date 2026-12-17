"""Matched null at the production windows, including the changed two-line mass."""
import sys
from pair import *
rows=[]
for L,T in [(4,12),(4,32),(6,12),(6,18),(8,12)]:
    for m in ([M,.3] if T==12 else [M]):
        for r in [RAYS[i] for i in (0,1,3,2,4)]:
            P,k,l=split(L,r)
            a,d=mode(k,m)
            b,e=mode(l,m)
            A=a,b,np.column_stack([np.ones(len(k)),2*np.cos(k[:,2])]),1/(d*e*np.sinh(a)*np.sinh(b)*L**3)
            E0=threshold(A)[0]
            E,D=mode(P,m)
            C=matrix(A,T)
            C0=matrix(A,T,True)
            _,_,p=basis(C,2)
            S=np.array([periodic(E,T,t)/(D*np.sinh(E)) for t in range(T//2+1)])
            rows.append(np.column_stack([C[:,0,0],C[:,0,1],C[:,1,1],S,S]))
            for t in [2,3]:
                assert abs(acosh(S,t)-E)<1e-10
                loc=acosh(C[:,0,0],t)
                val=[E,photon(P),E0,loc,acosh(C[:,1,1],t),acosh(p,t),acosh(C0[:,0,0],t),E0-loc]
                print(L,T,ray(r),m,t,*[f'{v:.8f}' for v in val])
if len(sys.argv)>1:
    ref=np.loadtxt(sys.argv[1])
    err=np.max(abs(np.vstack(rows)-ref))
    assert err<1e-7
    print('C++ free absolute agreement <1e-7')
