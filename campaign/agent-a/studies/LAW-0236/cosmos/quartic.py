"""Adapted from LAW-0233/scalar.py and LAW-0235/deform/cosmo.py."""
from mpmath import mp as m
from functools import lru_cache
m.dps=95
z=m.mpf
p=z('.0086543123993')
r=1-2*p
c=p/r
y0=z('1.003')
x0=c*(y0**3-1)
EL=p*x0
ER=p*y0*y0*(x0+3*y0*y0-3*y0)
@lru_cache(None)
def bg(logB,prec,kap):
    B=m.exp(logB)
    total=(EL+ER)/(p*B**4)
    e=[EL/(p*B**4),ER/(p*B**4)]
    def eq(x,u,v):
        return [x-c*sum(y**3-1+kap*(y-1)**3 for y in [u,v])]+[x+3*y*(y-1)+kap*(y-1)**3/y-z/y**2 for y,z in zip([u,v],e)]
    x,u,v=m.findroot(eq,[total*p,1,(1+total/3)**m.mpf('.25')])
    y=[u,v]
    P=[z/a**2 for a,z in zip(y,e)]
    J=[6*a-3+kap*(a-1)**2*(2*a+1)/a**2+2*d/a for a,d in zip(y,P)]
    b=[3*c*(a**2+kap*(a-1)**2)/j for a,j in zip(y,J)]
    dx=-4*sum(i*d for i,d in zip(b,P))/(1+sum(b))
    n=[a+(-4*d-dx)/j for a,j,d in zip(y,J,P)]
    C=[2+(2+dx/x)*a/h for a,h in zip(y,n)]
    assert min(x,*n,*J)>0
    for a,h,z0 in zip(y,n,C):
        t=1/h-1
        g=1/a-1
        assert abs(z0*x/a**2-3*(t+3*g)-kap*(g**3+3*t*g*g))<m.mpf('1e-48')
    return B,m.sqrt(x/3),dx/6,[(u,n[0],EL),(v,n[1],ER)],C
def raw(logB,k,kap,omit=False):
    B,H,Ht,leaves,_=bg(logB,m.dps,kap)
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
        gap=B-a
        add(-p*kap*gap**2*a,ac-n*A,V)
        add(p*kap*(1-n)*gap*a*a,P,3*P+2*D)
        add(-p*kap*(1-n)*gap**2*a/2,P,3*P+2*D)
        add(-p*kap*(1-n)*gap**2*a/2,D,D)
        add(p*kap*gap**2*a*B**2/(2*(1+n/y)*k*k),b-bc,b-bc)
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
def system(F,q,kap,step='1e-20',omit=False,frozen=False):
    b=-m.log(F)/4
    k=q*m.exp(b)
    h=z(step)
    ts=[b+i*h for i in range(-2,3)]
    T=[raw(b if frozen else t,k,kap,omit) for t in ts]
    H=[bg(t,m.dps,kap)[1] for t in ts]
    (K0,M0,O0),(K,M,O),(K1,M1,O1)=[reduce(T[i],(T[i+1]-T[i-1])*H[i]/(2*h)) for i in range(1,4)]
    dM=(M1-M0)*H[2]/(2*h)
    dK=(K1-K0)*H[2]/(2*h)
    scale=m.diag([k*k,k*k,1,1])
    return [scale*u*scale for u in (K,(dM+dM.T)/2-O,M-M.T,dK,dM-O)]
def trial(E,kap,q,step='1e-20'):
    F=z(E)*p/(EL+ER)
    q=z(q)
    B,H,_,leaves,C=bg(-m.log(F)/4,m.dps,kap)
    K,V,J,*_=system(F,q,kap,step=step)
    a=m.eigsy(K,eigvals_only=True)
    if q>1:
        assert a[0]>0
        g=m.eig(K**-1*V/q**2,left=False,right=False)
        skew=max(map(abs,m.eig(K**-1*J/q,left=False,right=False)))
        assert max(abs(m.im(t)) for t in g)<z('1e-40')
        return [H,C[0],min(m.re(t) for t in g),skew]
    return [H,C[0],a[0],a[1]]
def fmt(s):return ' '.join(m.nstr(x,11) for x in s)
if __name__=='__main__':
    for E in ['10.36560','802','804','2644','2646']:
        for kap in [0,4]:
            for q in (['.001','.0001'] if int(float(E))<1000 else [])+(['10000','100000'] if int(float(E)) not in (802,804) else []):
                print(E,kap,q,fmt(trial(E,kap,q)),flush=True)
