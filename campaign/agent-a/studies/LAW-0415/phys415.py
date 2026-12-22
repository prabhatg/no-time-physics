"""Independent symbolic 2HDM check. Real x, first-order tangent and formal one-loop series."""
import sympy as s

I = s.I
x = s.symbols("x", real=True)
tr = s.trace

def imag(q):
    return s.factor(s.im(s.cancel(q)))

def source(A, H):
    B = A*H
    M, N = A+x*B, B+x*A
    # Crossed quark vertex in Ferreira et al. eqs 3c and 4c.
    U = -2*(B*N.H*A+A*N.H*B)
    D = -2*(A*M.H*B+B*M.H*A)
    W = imag(tr(M.inv()*U)+tr(N.inv()*D))
    K = B.H*B-A.H*A
    a,b,r = tr(H),tr(H.inv()),H.det()
    u,v = imag(tr(H*K)),imag(tr(H.inv()*K))
    assert all(q.is_real for q in (a,b,r))
    f,g = 1+a*x+r*b*x**2+r*x**3,1+b*x+a*x**2/r+x**3/r
    assert s.cancel(W-4*x*((u-r*x*v)/f-(v-x*u/r)/g))==0
    print("weak commutator determinant",s.expand((A*A.H*B*B.H-B*B.H*A*A.H).det()))
    print("u,v",u,v,"one-loop source",W)
    return W

def conv(a,b,n):
    return sum((a[k]*b[n-k] for k in range(n+1)),0*(a[0]*b[0]))

def series(A0,B0,N=4):
    # Gaugeless, no leptons. Coefficients of s=ln(mu/mu0)/(16 pi^2).
    A,B=[A0],[B0]
    V,W=[s.Integer(1)],[s.Integer(0)]  # first column of the VEV evolution
    L,R,f,c=[],[],[],[]
    for n in range(N):
        ad,bd=[m.H for m in A],[m.H for m in B]
        left,right=conv(A,ad,n),conv(B,bd,n)
        L.append((left-right).expand())
        R.append((conv(ad,A,n)-conv(bd,B,n)).expand())
        f.append(3*tr(left+right).expand())
        c.append(6*tr(conv(A,bd,n)).expand())
        assert c[-1].is_real
        dA=conv(f,A,n)+conv(c,B,n)+conv(L,A,n)+conv(A,R,n)
        dB=conv(f,B,n)+conv(c,A,n)-conv(L,B,n)-conv(B,R,n)
        dV=-conv(f,V,n)-conv(c,W,n)
        dW=-conv(f,W,n)-conv(c,V,n)
        A.append((dA/(n+1)).expand())
        B.append((dB/(n+1)).expand())
        V.append(dV/(n+1))
        W.append(dW/(n+1))
    # The other column of the VEV evolution is (W,V).
    P=[conv(V,A,k)+conv(W,B,k) for k in range(N+1)]
    Q=[conv(V,B,k)+conv(W,A,k) for k in range(N+1)]
    for ratio,want in [(0,[0,0,0,0,21120]),(s.Rational(1,2),[0,0,0,-s.Rational(64,35),-s.Rational(168608,175)])]:
        t=s.symbols("t",real=True)
        X=sum((t**k*(P[k]+ratio*Q[k]) for k in range(N+1)),s.zeros(3))
        Y=sum((t**k*(Q[k]+ratio*P[k]) for k in range(N+1)),s.zeros(3))
        F=(X.det()*Y.det()).expand()
        got=[imag(F.coeff(t,k)/F.coeff(t,0)) for k in range(N+1)]
        assert got==want
        print("initial x",ratio,"normalized determinant imaginary series",got)

def polynomial():
    a,b,u,v,r=s.symbols("a b u v r",real=True,nonzero=True)
    p=(u-r*x*v)*(1+b*x+a*x**2/r+x**3/r)-(v-x*u/r)*(1+a*x+r*b*x**2+r*x**3)
    terms=s.Poly(p,x).all_coeffs()
    assert terms==terms[::-1]
    assert s.cancel(p.subs({u:v,a:r*r*b})/(v*x*(1+x*x))-(1-r*r)*(b+1/r))==0
    print("palindromic numerator",terms)

if __name__=="__main__":
    polynomial()
    F=s.Matrix([[1,1,0],[0,1,1],[0,0,1]])
    J=s.Matrix([[1,I,0],[0,2,0],[0,0,3]])
    assert s.cancel(source(F,J)-12*x/((x+2)*(2*x+1)))==0
    A=s.Matrix([[1,1,I],[0,2,1],[0,0,3]])
    H=s.diag(1,2,3)
    assert source(A,H)==0
    series(A,A*H)
    P=A.H*A
    C=imag((P*H-H*P).det())
    def e2(X):
        return (tr(X)**2-tr(X*X))/2
    c=6*tr(P*H)
    assert -c*(e2(H.inv())-e2(H))*C == 21120
    print("aligned quartic cross-check",c,C)
