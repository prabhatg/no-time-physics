"""Exploratory review attacks after primary scoring."""
from monitor import *
def cases():
    rows=[]
    for pad,n in [(0,2),(0,3),(0,4),(1,3),(1,4)]:
        H,k,X=graph(n,pad)
        pre=np.flatnonzero(k<=1);H0=H[pre][:,pre]
        issue=np.flatnonzero(k[pre]==1).tolist()
        ends=np.flatnonzero((k==0)|(k==n)).tolist()
        Q0,_=bright(H0,issue);Q,_=bright(H,ends)
        g=1.;I=np.eye(len(k))
        if pad:
            a=X.index((0,*range(2,n+1)));b=X.index(tuple(range(1,n+1)))
            sources=[(s,(I[a]+s*1j*I[b])/sqrt(2)) for s in [1,-1]]
        else:sources=[(0,I[0])]
        full=[]
        for phase,v in sources:
            rho=np.outer(v,v.conj())[np.ix_(pre,pre)]
            F,e0,_=integrated(H0,Q0,issue,g,rho)
            U=np.zeros_like(H,dtype=complex);sel=pre[issue]
            U[np.ix_(sel,sel)]=F[np.ix_(issue,issue)]
            check(np.trace(U),1,1e-8)
            bit=np.array([n+pad in x for x in X])
            for leak in (['none'] if pad else ['none','site','whole']):
                R={'none':U,'site':U*(bit[:,None]==bit),'whole':np.diag(U.diagonal())}[leak]
                check(R.diagonal(),U.diagonal())
                Y,e1,_=integrated(H,Q,ends,g,R)
                rev=Y.diagonal()[ends[:-1]].real.sum();success=Y[-1,-1].real
                dark=1-np.trace(Q.T@R@Q).real
                check(rev+success+dark,1,1e-8)
                if leak=='site' and n==2:check(dark,76/873)
                full.append(success)
                rows.append(dict(N=n,pad=pad,phase=phase,leak=leak,full=success,revoked=rev,
                    pending=dark,error=max(e0,e1)))
                print(n,pad,phase,leak,success,rev,dark)
        if pad:
            f,h=full;post=(f-h)/(f+h)
            print('bias, opposite accuracies',post,(1+cos(pi/5)*post)/2,(1-cos(pi/5)*post)/2)
            assert abs(post)>.02
    write('attacks',rows)
if __name__=='__main__':cases()
