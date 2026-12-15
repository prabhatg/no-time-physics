"""Open-path and positive-completion diagnostic. Matrix indices follow LAW-0190."""
from shared import get,phase,volume
from common import intervals
import numpy as np
from scipy.linalg import solve_triangular,cho_factor,cho_solve
import csv
def smeared(d,e,n):
    # LAW-0190/orders/field.py
    c=(2,-4,2) if d==2 else (1,-9,16,-8)
    h=np.arange(n+1,dtype=float)
    p=(1-e)**h
    w=c[0]*p
    for k,v in enumerate(c[1:],start=1):
        p=p*(h+1-k)/k*e/(1-e)
        w=w+v*p
    return e*w

def tr(A,B):
    return np.einsum("ij,ji",A,B)

def work(d,n,r):
    P,R=get(d,n,r)
    h=intervals(R)
    L=R&(h==0)
    e=n**(-1/3)
    rho=n/volume(d)
    a=2*e*rho if d==2 else 4*np.sqrt(e*rho/6)
    F=R*smeared(d,e,n)[h]*(a/(a+1))
    I=np.eye(n)
    D=I-F
    assert np.array_equal(np.tril(D),I)
    if n>512:
        # lower triangle checked exactly, so support test alone on large histories
        return [d,n,r,int(L.sum()),int(R.sum()),"structure",0,0,0],[],[]
    def inv(D):
        return solve_triangular(D,I,unit_diagonal=True,check_finite=False)
    G=inv(D)
    b=G*G.T
    bmax=np.max(abs(b-I))
    S=inv(I-L)
    Z=F/np.maximum(1,S)
    assert abs(Z*S-F).max()<1e-15
    def perturb(T):
        # D'(0)=-iX, D''(0)=Y, T real link potential
        J=L*T
        A=S@J
        X=Z*(A@S)
        Y=Z*((S@(J*T)+2*A@A)@S)
        return X,Y
    X,Y=perturb(phase(P,1))
    k=tr(G,Y)+tr(G@X,G@X)
    assert k==bmax==0
    field=phase(P)
    charged=I-Z*inv(I-L*np.exp(1j*field))
    U=inv(charged)
    assert np.array_equal(U*U.T,I)
    change=np.linalg.norm(U-G)/np.linalg.norm(G)
    main=[d,n,r,int(L.sum()),int(R.sum()),"dense",bmax,k,change]
    if d==2:return main,[],[]
    # Optional state response for the original field at zero connection
    vals,V=np.linalg.eigh(1j*(G-G.T))
    W=(V*np.maximum(vals,0))@V.conj().T
    M=2*(W*W).imag
    sp=~(R|R.T|I.astype(bool))
    state=[n,r,np.max(abs(2*W.imag-(G-G.T))),np.max(abs(M[sp])),
           np.linalg.norm(M[R])/np.linalg.norm(G[R]),np.linalg.norm(W[sp])/np.linalg.norm(W)]
    assert max(state[2:4])<1e-9
    fields={'E01':phase(P,1),'B12':phase(P[:,[1,2]],1)}
    if n==128:
        for i,j in [(0,2),(0,3),(1,3),(2,3)]:
            fields[('E' if i==0 else 'B')+str(i)+str(j)]=phase(P[:,[i,j]],1)
    chi=np.sin(np.arange(n))
    fields['grad']=chi[None,:]-chi[:,None]
    Cs=[]
    Q=D.T@D
    for lam in [0.,.01,1.,100.]:
        C=cho_solve(cho_factor(Q+lam*I),I)
        H=C*C.T
        off=np.linalg.norm(H-np.diag(H.diagonal()))
        frac=np.linalg.norm(H[sp])/off
        assert off>0 and 0<frac<1
        Cs.append((lam,C,off,frac))
    aux=[]
    for label,T in fields.items():
        X,Y=perturb(T)
        A=X.T@D-D.T@X
        J=Y.T@D+D.T@Y+2*X.T@X
        for lam,C,off,frac in Cs:
            B=C@A
            contact=tr(C,J)
            f=contact+tr(B,B)
            err=0.
            if r==0 and n==128:
                def value(t):
                    Df=I-Z*inv(I-L*np.exp(1j*t*T))
                    c,_=cho_factor(Df.conj().T@Df+lam*I)
                    return 2*np.log(np.diag(c).real).sum()
                q0=value(0.)
                diff=lambda t:2*(value(t)-q0)/t**2
                err=abs((4*diff(.02)-diff(.04))/3-f)
                assert err<2e-7
            if label=='grad' or lam==0:assert abs(f)<1e-8
            aux.append([n,r,lam,label,off,frac,contact,f,err])
    return main,aux,state

if __name__=='__main__':
    with open('open.csv','w') as a,open('completion.csv','w') as b,open('state.csv','w') as c:
        def writer(f,head):
            out=csv.writer(f,lineterminator='\n')
            out.writerow(head.split())
            def row(R):out.writerow([('%.11g'%x if isinstance(x,(float,np.floating)) else x) for x in R])
            return row
        u=writer(a,'d N rep covers related test bubbleMax stiff fieldChange')
        v=writer(b,'N rep lam axis offNorm spaceFrac contact stiff fdError')
        w=writer(c,'N rep SJerr spaceLeak bubbleRatio WspaceFrac')
        for d in [2,4]:
            for n in ([128,256,512] if d==2 else [128,256,512,2048]):
                for r in range(4 if n==2048 else 12):
                    row,extra,state=work(d,n,r)
                    u(row)
                    for s in extra:v(s)
                    if state:w(state)
                print(d,n,'done',flush=True)
