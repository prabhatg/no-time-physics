from solve import *
from flint import arb_series as S, arb_mat as Mat
ctx.cap=3
n=len(rows0)
# Tighten only the old fitted extra mass. Retain the frozen inputs.
import solve as old
def tighten():
    def residual(m):
        g=solve(lambda x:B-score(5,m,x,False)[0],1,128,158)
        rr=base(m,g)
        a,u,c,d=rr[2];rr[2]=(a,u,c,A(22)/3)
        rr[-1]=(4*m*m,4*m*m+12/g,A(10),A(0))
        return sum(at0(*r) for r in rr)-Z
    m=M.mid()
    for _ in range(2):m=(m*(residual(m)/20).exp()).mid()
    low=m*(1-A("1e-32"));high=m*(1+A("1e-32"))
    assert M.contains(low.union(high)) and residual(low)>0>residual(high)
    rows0[-1]=(4*low.union(high)**2,*rows0[-1][1:])
tighten()
def K(t,q):return 12*q*q/((t+q)*(t+4*q))
def wave(U,q):
    # Taylor series in q at constant endpoints
    def rec(v):
        def term(r,u):
            a,c,d,j,h=r
            y=(1-a/u).sqrt()
            L=((1+y)**2*u/a).log()/2
            k=(1+a/v).sqrt()
            f=2*L-k*((k+y)**2*u*v/(a*(u+v))).log()
            z=(1+a/v)*f-2*a/v*(L-y)
            return j*z+h*((1+a/v)*z-2*a/v*(L-y-y**3/3))
        return 4*v*(P*((1+v)/v).log()+sum(term(r,u) for r,u in zip(rows0,U)))
    x=S([q,A(1)])
    return rec(x)-rec(4*x)/4
def system(X):
    U=X[:n];w,g,L,q=X[n:]
    b,z,s=values(U)
    W=wave(U,q)
    H=Mat(n+4,n+4)
    Y=[]
    for i,((a,c,d,j,h),u) in enumerate(zip(rows0,U)):
        v=1-a/u
        e=u-a;T=v*v.sqrt()*(j+h*v)
        r=(c+d*v)/((j+h*v)*e)
        dr=((d*j-h*c)*a/(u*u*(j+h*v)**2)-r)/e
        k=K(u,q)
        dq=k*(2/q-1/(u+q)-4/(u+4*q))
        Y.append(L*(u+w*(g-r))+k)
        H[i,i]=L*(1-w*dr)-k*(1/(u+q)+1/(u+4*q))
        H[i,n]=L*(g-r);H[i,n+1]=L*w;H[i,n+2]=u+w*(g-r);H[i,n+3]=dq
        H[n,i]=T;H[n+1,i]=T*r;H[n+2,i]=T*k
        H[n+3,i]=T*(2*L*u-q*dq)
    Y.extend([b,z,W[0]-B/20,2*L*s-q*W[1]])
    H[n+2,n+3]=W[1];H[n+3,n+2]=2*s;H[n+3,n+3]=-W[1]-2*q*W[2]
    return Mat([[t] for t in Y]),H
def root():
    w=A('5.851798841');g=A('15.751021')
    X=profile(w,g)+[w,g,A('.029'),(MP*A('.113369'))**2]
    for i in range(6):
        Y,H=system(X)
        X=[(x-v).mid() for x,v in zip(X,H.mid().solve(Y.mid()).entries())]
    y,h=system(X);D=h.mid().inv().mid()
    rad=A('1e-22')
    box=[x+A(0,rad) for x in X]
    _,HH=system(box)
    eps=max(abs(t).upper() for t in (D*y).entries())
    mat=Mat([[int(i==j) for j in range(n+4)] for i in range(n+4)])-D*HH
    fac=max(sum(abs(t).upper() for t in row) for row in mat.tolist())
    pr('Newton defect, Lipschitz, radius',eps,fac,rad)
    assert eps+fac*rad<rad
    box=[x+A(0,eps+fac*rad) for x in X]
    U=box[:n];w,g,L,q=box[n:]
    s=values(U)[2]
    R=kc(s)*MP/q.sqrt()
    pr('w g lambda Q',w,g,L,q)
    pr('rho causal gravity ratio',s,kc(s),q.sqrt()/MP,R)
    for i,u in enumerate(U):pr('row '+str(i)+' edge',u)
    assert R<A('1.16905') and R>A('1.16902')
    return U,w,g,L,q,s,R
if __name__=='__main__':root()
