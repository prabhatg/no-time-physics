from pathlib import Path
import numpy as np
import sys
I=np.eye(2)
X=np.array([[0,1],[1,0]])
Z=np.diag([1.,-1])
Y=np.array([[0,-1j],[1j,0]])
gamma=[np.kron(X,M) for M in [X,Y,Z]]+[np.kron(Z,I)]
def action(L,A):
    V=L**4
    ids=np.arange(V)
    D=4.1*np.eye(4*V,dtype=complex).reshape(V,4,V,4)
    for i,G in enumerate(gamma):
        j=ids+L**i*np.where(ids//L**i%L==L-1,1-L,1)
        z=np.exp(1j*A[:,i])
        if i==3:z[j<ids]*=-1
        D[ids,:,j,:]=-z[:,None,None]*(np.eye(4)-G)/2
        D[j,:,ids,:]=-z.conj()[:,None,None]*(np.eye(4)+G)/2
    z,f=np.linalg.slogdet(D.reshape(4*V,4*V))
    assert abs(z-1)<1e-9
    return f
if __name__=="__main__":
    p=Path(sys.argv[1])
    for m in (1,4):
        for L in (3,4,6,8):
            obs=[]
            for h in (0,1):
                tag=f'{m}{L}{h}'
                A=np.loadtxt(p/('p'+tag))
                assert len(A)==(400 if L==8 else 600)
                raw=A[:,1:]
                b=raw.reshape(20,-1,7).mean(axis=1)
                val=raw.mean(axis=0)
                err=b.std(axis=0,ddof=1)/np.sqrt(20)
                print(tag,'acc plaq defects stiffness C0 C1 C2',' '.join('%.6g'%s for s in val))
                print(' block-errors',' '.join('%.4g'%s for s in err))
                if m==1 and L<=4:
                    links=np.fromfile(p/('U'+tag)).reshape(20,L**4,4)
                    logs=np.array([action(L,a) for a in links])
                    obs.extend(zip(logs,raw[::len(raw)//20]))
                    print(' raw log weights',' '.join('%.7f'%s for s in logs))
            if obs:
                logs,data=map(np.array,zip(*obs))
                w=np.exp(logs-max(logs))
                w/=sum(w)
                print('L',L,'ESS %.5g max-weight %.5g'%(1/(w@w),w.max()))
                for key,z in [('unweighted',data.mean(axis=0)),('Wilson',w@data)]:
                    print(key,' '.join('%.6g'%s for s in z))
