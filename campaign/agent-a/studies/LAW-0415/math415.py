"""Exact finite witnesses for the frame audit. No fitted inputs required."""
from sympy import Matrix, I, eye, diag, im, symbols, expand, zeros, Rational

e = symbols('e', real=True)
D = diag(1,2,3)
H = Matrix([[4,1,I],[1,5,1],[-I,1,6]])
U = Matrix([[1,1,0],[1,2,0],[0,0,1]])

def simp(X):
    return X.applyfunc(expand)

def eq(X,Y):
    assert simp(X-Y) == zeros(*X.shape)

def test(P,T,expected):
    A,B = P*T,P*H
    X = A.inv()*B
    assert T.is_positive_definite and P.is_positive_definite and H.is_positive_definite
    eq(T*X,X.H*T)
    assert A.det()>0 and B.det()>0
    F = expand((A+e*B).det())
    assert F == F.conjugate()
    G,K,J,L = [simp(Z) for Z in [A.H*A,B.H*B,A*A.H,B*B.H]]
    # Mixed traces of squared singulars agree under full parity.
    obstruction = expand((J*L-G*K).trace())
    assert obstruction == expand(((J+L)**2-(G+K)**2).trace())/2
    weak = expand((J*L-L*J).det())
    assert weak != 0 and weak == -weak.conjugate()
    assert im(expand((A.H*B).trace())) == 0
    # Crossing projection only. Explicitly no assertion of complete renormalization.
    dA = -2*(L*A+A*K)
    dB = -2*(J*B+B*G)
    invX = X.inv()
    DX = A.inv()*(dB-dA*X)
    DY = B.inv()*(dA-dB*invX)
    eq(DX,-2*(X*(G-K)+(G-K)*X))
    eq(DY,2*(invX*(G-K)+(G-K)*invX))
    assert im(expand((A.inv()*dA).trace())) == im(expand((B.inv()*dB).trace())) == 0
    slope = (im(expand(DX.trace())),im(expand(DY.trace())))
    if expected: assert (obstruction,weak,slope) == expected
    print('pencil', F, 'weak',weak,'moment',obstruction,'crossed slopes',slope)

if __name__ == '__main__':
    test(eye(3),D,(0,-230400*I,(0,0)))
    test(D,eye(3),(98,-8294400*I,(0,0)))
    test(D,U,(82,-89406504*I,(-48,Rational(-4,35))))

def com(X,Y):
    return X*Y-Y*X

def cubic():
    # Test the sole CP-odd cubic cycle with three free real eigenvalues.
    P=Matrix([[0,1,I],[1,0,1],[-I,1,0]])
    x,y,z=symbols('x y z',real=True)
    X=diag(x,y,z)
    Q=X*P*X
    G=P-Q
    S=P+Q
    R=P*X
    dG=4*(P**2-Q**2)-2*com(R,R.H)
    dS=4*(P**2+Q**2)-2*(P*Q+Q*P+R*R.H+R.H*R)
    p=expand(((2*dG-6*G**2)*com(X,S)+G*com(X,dS)).trace())
    assert expand(-4*p+8*com(P,X).det()*(1+x*y+x*z+y*z))==0
    print('cubic trace identity checked on symbolic cycle')

def nominal():
    from mpmath import mp as m
    m.dps=75
    w=(m.log10(m.mpf('513974356.2636227'))-7)/2
    a,b=[list(map(m.mpf,line.split())) for line in [
        '4.39 .97 1.93 2.22 .961 .6462 .22706 4.486 3.96 1.139',
        '3.90 .87 1.72 1.98 .844 .5838 .22706 4.560 4.03 1.139']]
    u,d,s,c,b,t,r12,r23,r13,delta=[(x+w*(y-x))*m.mpf(10)**k for x,y,k in zip(a,b,[-6,-5,-4,-3,-2,0,0,-2,-3,0])]
    def rot(i,j,h,phase=0):
        M=m.eye(3)
        M[i,i]=M[j,j]=m.cos(h)
        M[i,j]=m.sin(h)*m.exp(-1j*phase)
        M[j,i]=-M[i,j].conjugate()
        return M
    # Column phase lift drops out of both tests.
    V=rot(1,2,r23)*rot(0,2,r13,delta)*rot(0,1,r12)
    A=m.diag([u,c,t])
    D=m.diag([d,s,b])
    P=A*A
    def tr(M):
        return sum(M[i,i] for i in range(3))
    def moment(B):
        return tr(P*(B*B.H-B.H*B))
    rec=(abs(V[0,1])**2-abs(V[1,0])**2)*m.det(m.matrix([[1,u*u,d*d],[1,c*c,s*s],[1,t*t,b*b]]))
    assert abs(rec-moment(V*D*V))<m.mpf('1e-60')
    L,Z=m.eighe(A**-1*V*(D*D)*V.H*A**-1)
    X=Z*m.diag([m.sqrt(y) for y in L])*Z.H
    C=com(P,X)
    pol=m.norm(C)**2/2
    assert abs(pol-moment(A*X))<m.mpf('1e-60')
    assert abs(pol-tr(P*(V*(D*D)*V.H-X*P*X)))<m.mpf('1e-55')
    print('Delta reciprocal, polar',m.nstr(rec,18),m.nstr(pol,18))
    j=m.im(m.det(C))
    def e2(X):
        return m.re(tr(X)**2-tr(X*X))/2
    ds,dt=-8*(1+e2(X))*j,8*(1+e2(X**-1))*j
    r=m.re(m.det(X))
    x=m.mpf('1e-6')
    s3=(x*ds+x*x*r*dt)/m.det(m.eye(3)+x*X)+(x*dt+x*x*ds/r)/m.det(m.eye(3)+x*X**-1)
    print('Im det commutator, D3Im tr X, D3Im tr X^-1',*[m.nstr(q,18) for q in (j,ds,dt)])
    print('cubic phase at 1e-6, one log down',m.nstr(-m.re(s3)/(6*(16*m.pi**2)**3),18))
    mix=6*m.re(tr(P*X))
    print("polar c and aligned quartic phase one log down",m.nstr(mix,16),m.nstr(-mix*(ds+dt)/(8*(16*m.pi**2)**4),16))

if __name__ == '__main__':
    cubic()
    nominal()

def direct_toy():
    # Independent Taylor differentiation of the swapped Yukawa-only system.
    import sympy as sp
    def op(X,Y,n):
        return simp(sum([X[j]*Y[n-j] for j in range(n+1)],zeros(3)))
    A=[D]
    B=[D*H]
    J,G,a,b=[],[],[],[]
    for n in range(3):
        ad,bd=[[M.H for M in V] for V in (A,B)]
        J.append(op(A,ad,n)-op(B,bd,n))
        G.append(op(ad,A,n)-op(bd,B,n))
        a.append(3*(op(ad,A,n)+op(bd,B,n)).trace()*eye(3))
        b.append(6*op(A,bd,n).trace()*eye(3))
        assert b[-1]==b[-1].H
        def dot(T,V,sign):
            return simp((sign*(op(J,T,n)+op(T,G,n))+op(a,T,n)+op(b,V,n))/(n+1))
        A1,B1=dot(A,B,1),dot(B,A,-1)
        A.append(A1)
        B.append(B1)
    def jets(T,V):
        X=[T[0].inv()*V[0]]
        for n in range(1,4):
            X.append(simp(T[0].inv()*(V[n]-op(T[1:],X,n-1))))
        return [im(M.trace())*sp.factorial(n) for n,M in enumerate(X)]
    s,t=jets(A,B),jets(B,A)
    C=im(com(D**2,H).det())
    e2=lambda X:(X.trace()**2-(X**2).trace())/2
    assert s==[0,0,0,-8*(1+e2(H))*C]
    assert t==[0,0,0,8*(1+e2(H.inv()))*C]
    print('direct toy derivatives of imaginary traces',s,t)
if __name__=='__main__':
    direct_toy()
