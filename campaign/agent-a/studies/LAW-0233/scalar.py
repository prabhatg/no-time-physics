from background import *
from functools import lru_cache
z=m.mpf
y0=z('1.003')
x0=p/r*(y0**3-1)
EL=p*x0
ER=p*y0*y0*(x0+3*y0*y0-3*y0)
@lru_cache(None)
def bg(logB,prec):
    B=m.exp(logB)
    e=(EL+ER)/B**4
    sol=state(e,ER/(EL+ER),4)
    if isinstance(sol,str): raise ValueError(sol)
    x,u,v,n,l,R=sol[:6]
    H=m.sqrt(x/3)
    return B,H,(R-4*x)/6,[(u,n,EL),(v,l,ER)],sol
def raw(logB,k,omit=False):
    B,H,Ht,leaves,_=bg(logB,m.dps)
    e=[m.eye(18)[:,i] for i in range(18)]
    ac,bc=e[16:]
    T=m.zeros(18)
    def add(c,u,v):
        for i in range(18):
            if u[i]:
                for j in range(18):
                    if v[j]:T[i,j]+=c*u[i]*v[j]
    add(-3*r*B**3*H**2,ac,ac)
    add(-2*r*B**3*H,ac,bc)
    for i,(y,n,load) in enumerate(leaves):
        a=y*B
        rho=load/a**4
        F=H/y
        L=n*F
        Ft=Ht/y-H**2*(n-y)/y**2
        D,U,X=e[6+i],e[8+i],e[10+i]
        dD,dU,dX=e[i],e[i+2],e[i+4]
        A,b=e[12+i],e[14+i]
        P=F*X
        dP=F*dX+Ft*X
        V=3*P+D
        w=dP-L*A
        h=-p*a**3/n
        add(3*h,w,w)
        add(2*h,w,dD-b)
        add(2*L*h,3*dP+dD,V)
        add(3*L**2*h/2,V,V)
        if not omit: add(-3*L**2*h,A,V)
        add(p*n*a*k*k,P,P+2*A)
        W=(dU+dX-L*(X+U))/n
        d=n*a**3*rho/3
        add(6*d,W-A,W-A)
        add(d,4*W-3*A,V)
        add(d/2,V,V)
        add(4*d/n,b,X+U)
        add(-2*d*k*k/a**2,X+U,X+U)
        g=-p*n*a**3
        add(g/n,V,ac+V/2)
        add(g/y,2*P,A+P)
        add(2*g/y,2*P+D,A+P+D/2)
        add(-3*g,V,A+V/2)
        add(p*a**3*B**2/(2*(1+n/y)*k*k),b-bc,b-bc)
    T=(T+T.T)/2
    Z=T[12:,12:]
    T=T[:12,:12]-T[:12,12:]*(Z**-1)*T[12:,:12]
    assert m.norm(T[4:6,0:6])<m.mpf('1e-35') and m.norm(T[4:6,10:12]-T[4:6,10:12].T)<m.mpf('1e-35')
    return T
def reduce(A,Ad):
    C=A[10:12,10:12]-Ad[4:6,10:12]
    R=A[6:10,10:12]-Ad[4:6,6:10].T
    Z=A[0:4,10:12]-A[4:6,6:10].T
    J=C**-1
    return (A[0:4,0:4]-Z*J*Z.T,A[0:4,6:10]-Z*J*R.T,A[6:10,6:10]-R*J*R.T)
def system(F,q,step='1e-18',omit=False,frozen=False):
    b=-m.log(F)/4
    k=q*m.exp(b)
    h=z(step)
    ts=[b+i*h for i in range(-2,3)]
    T=[raw(b if frozen else t,k,omit) for t in ts]
    H=[bg(t,m.dps)[1] for t in ts]
    (K0,M0,O0),(K,M,O),(K1,M1,O1)=[reduce(T[i],(T[i+1]-T[i-1])*H[i]/(2*h)) for i in range(1,4)]
    dM=(M1-M0)*H[2]/(2*h)
    dK=(K1-K0)*H[2]/(2*h)
    scale=m.diag([k*k,k*k,1,1])
    return [scale*u*scale for u in (K,(dM+dM.T)/2-O,M-M.T,dK,dM-O)]
