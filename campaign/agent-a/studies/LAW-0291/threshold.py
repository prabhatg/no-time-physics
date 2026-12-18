"""Numerical search for witnesses. All certificates independently use QQ polynomials."""
import sympy as S
from scipy.optimize import brentq,root
from math import sqrt,floor
R=S.Rational
k=S.Symbol('k')
G=R(4,27)
def minors(p,e,q):
    x=1+p*p-(e-q*R(1,3))**2
    b=M+p*p-(e-q*mu)**2
    d=x+1
    return d,b*d-G*p*p,x*(b*d-G*p*p)-G*p*p*d
def pd(p,e,q):return all(x>0 for x in minors(p,e,q))
def upper(p,e,q):
    assert e>0 and min(minors(p,e,q))<0
def E(p,q):
    def f(e):
        x=1+p*p-(e-q/3)**2
        b=float(M)+p*p-(e-q*float(mu))**2
        return x-Gf*p*p/(b-Gf*p*p/(x+1))
    if p<1.e-7:return 1+q/3
    # stay on the positive satellite side
    lo,hi=1+q/3,q/3+sqrt(1+p*p)
    for _ in range(57):
        z=(lo+hi)/2
        x=1+p*p-(z-q/3)**2
        b=float(M)+p*p-(z-q*float(mu))**2-Gf*p*p/(1+x)
        if b>0 and f(z)>0:lo=z
        else:hi=z
    return lo
def velocity(p,q):
    e=E(p,q)
    x=1+p*p-(e-q/3)**2
    b=float(M)+p*p-(e-q*float(mu))**2
    D=x+1
    bx=b-Gf*p*p/D
    w=Gf*p*p/bx**2
    v=w*Gf*p*p/D**2
    return (p*(1+w+v)-Gf*p/bx-w*Gf*p/D)/((e-q/3)*(1+v)+w*(e-q*float(mu)))
def rat(n):return R(floor(n*10**10),10**10)
def support(v,q,p):
    c=rat(E(p,q)-float(v)*p)-R(1,10**9)
    assert 0<v<1 and pd(0,c,q)
    for a in minors(k,k*v+c,q):
        P=S.Poly(a,k)
        assert P.eval(0)>0 and P.count_roots(0,S.oo)==0
    return c
def test(n,init):
    # n positive daughters, one negative. Parent photon or positive particle.
    def eq(par):
        p,t=par
        K=n*p+t
        return velocity(p,1)-velocity(t,-1), n*E(p,1)+E(t,-1)-(K if n==1 else E(K,1))
    sol=root(eq,init,tol=1e-11)
    p,t=sol.x
    assert max(map(abs,eq((p,t))))<1e-9
    v=rat(velocity(p,1))
    c=support(v,1,p)
    d=support(v,-1,t)
    C=n*c+d
    assert c+d>0
    K=n*p+t
    L=R(floor((K-0.00001)*10**5),10**5)
    U=L+R(3,10**5)
    print('n',n,'support',v,c,d,'sharing %.7f %.7f'%(p,t),'threshold',L,U,'~ %.7f %.7f'%(L,U))
    if n==1:
        assert (1-v)*L<C
    else:
        # For p<sqrt(8) use the rest bound. A negative minor certifies
        # the parent lies below the sum of daughter supports.
        def cover(a,b,depth):
            F=minors(k,v*k+C,1)
            for f in F:
                P=S.Poly(f,k)
                if P.eval(a)<0 and P.count_roots(a,b)==0:return
            assert depth>0,(a,b)
            cover(a,(a+b)/2,depth-1)
            cover((a+b)/2,b,depth-1)
        cover(R(14,5),L,14)
        for U0 in [R(1073,100),R(106,10),R(10)]:
            z,y,x=minors(k,v*k+C,1)
            P=S.Poly(x+G*k*k*(z-1)*R(2,3),k)
            if P.eval(R(14,5))<0 and P.count_roots(R(14,5),U0)==0:
                print("all directions safe through",U0)
                break
        else:raise ArithmeticError
    a=rat(p)
    b=U-n*a
    e1=rat(E(float(a),1))+R(1,10**8)
    e2=rat(E(float(b),-1))+R(1,10**8)
    upper(a,e1,1);upper(b,e2,-1)
    assert (n*e1+e2<U if n==1 else pd(U,n*e1+e2,1))
    print('upper witness',a,b,e1,e2)
Gf=float(G)
for label,M,mu in [('A',R(931,432),R(1,12)),('B',R(169,81),R(1,9))]:
    print(label)
    test(1,[2.7,2.8])
    test(2,[4,4])
    print('equal split photon %.8f triple %.8f'%(brentq(lambda K:E(K/2,1)+E(K/2,-1)-K,2,9),brentq(lambda K:2*E(K/3,1)+E(K/3,-1)-E(K,1),6,20)))
    if label=='A':
        assert pd(12,R('11.98'),1)
        upper(4,R('4.147'),1);upper(4,R('3.683'),-1)
