"""Post-score exact angular expansion for spacelike shear and trace."""
import sympy as S
from math import factorial
v,u,t,w,mu,p=S.symbols('v u t w mu p')
def mean(f,x=mu):
    return sum(c/(k+1) for (k,),c in S.Poly(S.cancel(f),x).terms() if k%2==0)
def lens(f):
    poly=S.Poly(S.cancel(f),t,u)
    return S.expand(sum(c*2*(1-v**(k+1))/((k+1)*(j+1)) for (k,j),c in poly.terms() if j%2==0))
def unit(f):
    f=S.Poly(f,v)
    return sum(c*w**(k//2) for (k,),c in f.terms() if k%2==0)
def harmonic(l,k):
    j=(k-l+2)//2
    if j<0 or (k-l)%2: return S.S.Zero
    return (2*l+1)*(-1)**j/(S.factorial2(2*l+2*j+1)*2**j*S.factorial(j)*(k+1))
def ss(j):
    return S.Rational(2*(-1)**j,factorial(2*j+2))
def shear():
    a=(t+v*u)/2;b=t-a
    # V1 and V2 stripped of pi, covariance stripped of pi^2.
    ham=[]
    for k in range(5):
        mode=0
        for l in range(2,k+3):
            if not harmonic(l,k):continue
            basis=S.legendre(l,(v+t*u)/(2*a))
            coef=lens(S.cancel(a**(2+k)*b*basis))
            mode+=coef*harmonic(l,k)*S.I**(l-2)*S.assoc_legendre(l,2,mu)
        ham.append(mode)
    amp=[sum(ham[k]*(-S.I*v*mu/2)**(j-k)/factorial(j-k) for k in range(j+1)).expand() for j in (0,2,4)]
    Y=[]
    for m in range(3):
        var=mean((1-mu**2)**2*ss(m)*mu**(2*m)/4)
        path=-mean((4*mu**2*(1-mu**2)+(1-mu**2)**2/2)*ss(m)*mu**(2*m-2)) if m else 0
        d2=((S.Rational(2,3) if m==0 else 0)-var-path/2)/2
        V=-2*d2*lens(a**(2*m+2)*b)
        A=a.subs(t,1);B=1-A
        boundary=A*B*A**(2*m+2)*var
        for l in range(2,m+3):
            N=S.Rational((l-1)*l*(l+1)*(l+2),4*(2*l+1))
            P=S.legendre(l,(1-v**2)/(2*A*B)-1)
            for j in range(2*m+1):
                f=N*harmonic(l,j)*harmonic(l,2*m-j)
                if f:boundary+=f*S.cancel(A**(j+2)*B**(2*m-j+2)*P)
        V=unit(V+2*mean(boundary,u))
        U=unit(mean(sum(amp[j]*amp[m-j] for j in range(m+1))))
        P=S.cancel(U/(w**2*(1-w)**2))
        A=V+3*(w*(5-7*w)*P+2*w*w*(1-w)*S.diff(P,w))
        B=S.cancel(A/(1-w))
        Q=S.factor(24*(B+2*w*S.diff(B,w)))
        assert Q.is_polynomial(w)
        print('TT m',m,'kernel / pi',Q,flush=True)
        Y.append(Q)
    assert Y[0]==0
    return Y
def scalar(m):
    # Rest diamond f and endpoint cosine, coefficient of (qT)^(2j).
    a=w*mu**2/4;b=a+(1-w)/4
    f=[S.Rational((-1)**j*24,factorial(2*j+4))*sum((i+1)*a**(j-i)*b**i for i in range(j+1)) for j in range(3)]
    g=[(-a)**j/factorial(2*j) for j in range(3)]
    return S.factor(4*w*sum(mean(16*g[j]*g[m-j]-16*p*g[j]*f[m-j]+4*p*(p+1)*f[j]*f[m-j]) for j in range(m+1)))
def residue(Q,m):
    # minus the residue on closing a Mellin contour to the right.
    def betaPole(at):
        k=int(2*at-1)
        return sum(c*S.prod(S.Rational(j,1)+S.Rational(1,2)-i for i in range(1,k+1))*(-1)**(k+1)/(4*factorial(k))
                   for (j,),c in S.Poly(Q.subs(p,at),w).terms())
    M=-S.gamma(p)*(p-1)*(2*p-3)*(2*p-1)/3
    def pre(at):
        return -4*S.pi/S.sqrt(6)*(S.pi/24)**(-at)
    if m==1:
        z=S.Rational(3,2)
        lead=S.simplify(pre(z)*S.diff(M,p).subs(p,z)*betaPole(z)/4)
        assert S.degree(Q,w)<=2
        sub=S.simplify(-pre(2)*M.subs(p,2)*betaPole(2)/2)
        return lead,sub
    return S.simplify(-pre(2)*M.subs(p,2)*betaPole(2)/4)
if __name__=='__main__':
    TT=shear()
    for name,Q,R,target in [('shear',TT[1],TT[2],-S.Rational(1,2)),('trace',scalar(1),scalar(2),S.Rational(3,2))]:
        print(name,'q^2 and q^4 kernels / pi',Q,R)
        lead,sub=residue(Q,1)
        log=residue(R,2)
        print(name,'lead, sub, log, relative log',lead,sub,log,S.simplify(log/lead))
        assert lead==target
