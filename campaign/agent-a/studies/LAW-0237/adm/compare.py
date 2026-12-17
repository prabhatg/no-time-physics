"""General complementary link. ADM fields and elimination adapted from LAW-0236/cosmos/quartic.py."""
from mpmath import mp as m
from functools import lru_cache
import sympy as s
m.dps=95
z=m.mpf
p=z('.0086543123993')
r=1-2*p
c=p/r
def U(d,A,B):return 3*d+3*A*d*d+B*d**3
def V(t,d,A,B):return U(d,A,B)+(t-d)*(1+2*A*d+B*d*d)
def generating():
    S,t,a,n,B,l,x,h,N,k,w=s.symbols('S t a n B l x h N k w',positive=True)
    f=(x+S*(B-x))**2*((1-S)**2*N*l+S**2*h*B+S*(1-S)*(h*l+N*B-k))
    base=(B-x)**2*(h*B-N*l)+2*x*(B-x)*(h-N)*(B-l)
    # k is the second-order decrement of block-root trace
    assert s.expand(f).coeff(S,3)+s.expand(f).coeff(S,4) == s.expand(base+2*x*(B-x)*k)
    P,D,A,C=s.symbols('P D A C')
    xx=a*(1+t*P+t*t*P**2/2)
    ll=a*(1+t*(P+D)+t*t*(P+D)**2/2)
    q=base.subs({x:xx,l:ll,N:n*(1+t*A),h:1+t*C})
    q=s.expand(q).coeff(t,2)
    mon=[P**2,P*D,D**2,P*A,D*A,P*C,D*C]
    co=[q.coeff(u) for u in mon]
    assert s.expand(q-sum(c*d for c,d in zip(co,mon)))==0
    return s.lambdify((a,n,B),co,'mpmath')
link=generating()
@lru_cache(None)
def bg(logB,prec,kap):
    B=m.exp(logB)
    A,b,u0,v0,omitshift=kap
    h,k=1-A,1-2*A+b
    x0=c*(U(u0-1,h,k)+U(v0-1,h,k))
    load=[v*v*(x0-v*v*U(1/v-1,A,b)) for v in [u0,v0]]
    e=[q/B**4 for q in load]
    def eq(x,u,v):
        return [x-c*(U(u-1,h,k)+U(v-1,h,k))]+[x-y*y*U(1/y-1,A,b)-q/y**2 for y,q in zip([u,v],e)]
    x,u,v=m.findroot(eq,[x0,u0,v0])
    y=[u,v]
    P=[q/a**2 for a,q in zip(y,e)]
    J=[m.diff(lambda f:-f*f*U(1/f-1,A,b)-q/f**2,a) for a,q in zip(y,e)]
    out=[3*c*(1+2*h*(a-1)+k*(a-1)**2)/j for a,j in zip(y,J)]
    dx=-4*sum(i*d for i,d in zip(out,P))/(1+sum(out))
    n=[a+(-4*d-dx)/j for a,j,d in zip(y,J,P)]
    return B,m.sqrt(x/3),dx/6,[(u,n[0],p*load[0]),(v,n[1],p*load[1])],x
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
        al,be,_,_,omitshift=kap
        if al:
            for val,(t,v) in zip(link(a,n,B),[(P,P),(P,D),(D,D),(P,A),(D,A),(P,ac),(D,ac)]):
                add(p*al*val,t,v)
            if not omitshift:
                add(p*al*gap*a*a*B**2/((1+n/y)*k*k),b-bc,b-bc)
        add(-p*be*gap**2*a,ac-n*A,V)
        add(p*be*(1-n)*gap*a*a,P,3*P+2*D)
        add(-p*be*(1-n)*gap**2*a/2,P,3*P+2*D)
        add(-p*be*(1-n)*gap**2*a/2,D,D)
        add(p*be*gap**2*a*B**2/(2*(1+n/y)*k*k),b-bc,b-bc)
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
def predict(kap):
    B,H,_,leaves,X=bg(z(0),m.dps,kap)
    y=[a for a,n,E in leaves]
    n=[n for a,n,E in leaves]
    rho=[E/(p*a**4) for a,n,E in leaves]
    A,b,*_=kap
    def residual(n1,n2,y1,y2):
        N=[n1,n2]
        Y=[y1,y2]
        alpha,beta=1-A,1-2*A+b
        x=c*sum(U(f-1,alpha,beta) for f in Y)
        D=(x-3*c*sum(V(f-1,g-1,alpha,beta) for f,g in zip(N,Y)))/2
        out=[]
        for f,g,R in zip(N,Y,rho):
            t,d=1/f-1,1/g-1
            j=1+2*A*d+b*d*d
            w=j+(t-d)*(A+b*d)
            xi=R+U(d,A,b)
            di=(xi+R-3*V(t,d,A,b))/2
            out.append(2*(w*(xi-x/g**2)-j*(di-D/(f*g))))
        return out
    assert m.norm(residual(*n,*y))<z('1.e-55')
    E=-m.diag([f*g**3 for f,g in zip(n,y)])*m.jacobian(residual,n+y)
    return H,n,y,rho,E[:,:2],E[:,2:]/3
def calc(kap,Q,step,old=False):
    H,n,y,rho,K,G=predict(kap)
    a=system(z(1),z(Q),kap,step=step)
    T=m.eye(4)
    J=[1+2*kap[0]*(1/a-1)+kap[1]*(1/a-1)**2 for a in y]
    T[2:,:2]=m.diag(y)**2*(m.eye(2) if old else m.diag(J))/(2*H)
    out=[]
    for comp,mat,sound in zip([K,G],[a[0],a[1]/z(Q)**2],[[1,1],[(f/g)**2/3 for f,g in zip(n,y)]]):
        M=m.zeros(4)
        M[:2,:2]=comp
        M[2:,2:]=m.diag([2*p*R*g**3*s/f for f,g,R,s in zip(n,y,rho,sound)])
        D=m.diag([2/y[0]/m.sqrt(p),2/y[1]/m.sqrt(p),1,1])
        got=D*T.T*mat*T*D
        if Q==100000 and m.dps==95 and not old and not kap[-1]:
            print('expected',fmt([M[0,0],M[0,1],M[1,1]]),'ADM',fmt([got[0,0],got[0,1],got[1,1]]))
        out.append(m.norm(M-got)/m.norm(M))
    return out
def fmt(vals):return ' '.join(m.nstr(t,11) for t in vals)
if __name__=='__main__':
    primary=[('0','0','1','1.1'),('0','4','1','1.1'),('1','-1','1','1.1'),('.25','-4','1.01','1.12'),('1','-1','1.01','1.12')]
    extra=[('.5','-2','1.02','1.2'),('-1','3','1.02','1.18')]
    for row in primary+extra:
        m.dps=95
        kap=tuple(map(z,row))+(False,)
        H,n,y,rho,K,G=predict(kap)
        print('A B y',*row,'n rho',fmt(n+rho))
        if min(*n,*rho)<=0:
            print('outside physical branch')
            continue
        if row in primary:
            for q in (1000,100000):print('original',q,fmt(calc(kap,q,'1e-20',old=True)))
        if row==primary[2]:
            no=calc(kap[:-1]+(True,),100000,'1e-20')
            print('omitted A shift square',fmt(no))
            assert max(no)>z('1e-5')
        for digits,step in [(95,'1e-20'),(110,'1e-23')]:
            m.dps=digits
            kap=tuple(map(z,row))+(False,)
            mid=calc(kap,1000,step)
            fine=calc(kap,100000,step)
            print('corrected',digits,step,'q 1e3',fmt(mid),'q 1e5',fmt(fine))
            assert max(fine)<z('1e-5') and all(a<b or b<z('1e-16') for a,b in zip(fine,mid))
