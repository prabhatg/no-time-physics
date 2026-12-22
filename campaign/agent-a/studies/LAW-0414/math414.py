"""Independent positive-Schur construction. Dependencies mpmath and python-flint."""
from mpmath import mp as m
m.dps=80

def diag(M): return [M[i,i] for i in range(3)]
def tr(M): return sum(diag(M))
def err(X): return max(abs(x) for x in X)
def J(V): return m.im(V[0,0]*V[1,1]*m.conj(V[0,1]*V[1,0]))
def unit(a,b,d,delta):
    def R(i,j,t,f=0):
        A=m.eye(3)
        A[i,i]=A[j,j]=m.cos(t)
        A[i,j]=m.sin(t)*m.exp(-1j*f)
        A[j,i]=-m.conj(A[i,j])
        return A
    return R(1,2,b)*R(0,2,d,delta)*R(0,1,a)

def rootsolve(U,V0):
    u,c,t=U
    r1,r2,r3=map(abs,diag(V0))
    beta=m.arg(m.fprod(diag(V0))/m.det(V0))
    assert 0<u/c<m.mpf('.01') and 0<c/t<m.mpf('.01')
    assert min(r1,r2,r3)>m.mpf('.9') and abs(beta)<m.mpf('.1')
    p=u*(t*t-c*c)/(c*(t*t-u*u))
    q=t*(c*c-u*u)/(c*(t*t-u*u))
    a,b=p*r2/r1,q*r2/r3
    l,h=-m.pi/2,m.pi/2
    for _ in range(256):
        z=(l+h)/2
        if z-m.asin(a*m.sin(z))-m.asin(b*m.sin(z))<beta:l=z
        else:h=z
    phases=[-m.asin(a*m.sin(z)),z,-m.asin(b*m.sin(z))]
    V=V0*m.diag([m.exp(1j*(phases[i]-m.arg(V0[i,i]))) for i in range(3)])
    T=m.diag(U)*V.H
    assert abs(m.det(V)-1)<1e-70
    assert abs(m.im(tr(T)))<1e-70 and abs(m.im(tr(T**-1)))<1e-60
    # Construct positive triangular representative explicitly.
    Q,F=m.schur(T)
    assert err(Q*F*Q.H-T)<1e-65
    assert all(m.re(f)>0 and abs(m.im(f))<1e-65 for f in diag(F))
    assert all(abs(F[i,j])<1e-65 for i in range(3) for j in range(i))
    assert abs(J(V)-J(V0))<1e-65
    return V,T,phases,F

def leak(U,D,V,T):
    Y=V*m.diag(D)
    P=m.fprod(U)
    A=m.re(tr(T))
    B=m.re(tr(T**-1))
    s=[m.im(V[i,i])*(D[i]*(B-U[i]**2/P)-(A-P/U[i]**2)/D[i]) for i in range(3)]
    det0=m.det(T*Y)
    assert abs(m.im(det0))<1e-64 and m.re(det0)>0
    exact=m.im(tr((T**-1)*Y+(Y**-1)*T))
    assert abs(sum(s)-exact)<1e-58
    def theta(eps):
        return m.arg(m.det(T+eps*Y)*m.det(Y+eps*T))
    assert abs(m.diff(theta,0)-exact)<1e-55
    return exact,s,theta

def printv(label,*values): print(label,*[m.nstr(x,13) for x in values])

def table(y7,y9):
    h=(m.log10(m.mpf("513974356.2636227"))-7)/2
    return [m.mpf(a)*(1-h)+m.mpf(b)*h for a,b in zip(y7.split(),y9.split())]

def shifted_input(T,Y):
    L,u,_=m.svd(T)
    R,d,_=m.svd(Y)
    V=(L.H*R)[::-1,::-1]
    s13=abs(V[0,2]); c13=m.sqrt(1-s13*s13)
    s12,s23=abs(V[0,1])/c13,abs(V[1,2])/c13
    c12,c23=m.sqrt(1-s12*s12),m.sqrt(1-s23*s23)
    cdelta=(abs(V[1,0])**2-(s12*c23)**2-(c12*s23*s13)**2)/(2*s12*c12*s23*c23*s13)
    sdelta=J(V)/(s12*c12*s23*c23*s13*c13*c13)
    return [u[2],d[2],d[1],u[1],d[0],u[0],m.asin(s12),m.asin(s23),m.asin(s13),m.atan2(sdelta,cdelta)]

if __name__=='__main__':
    goal=table('4.39e-6 9.70e-6 1.93e-4 2.22e-3 .00961 .6462 .22706 .04486 .00396 1.139',
               '3.90e-6 8.70e-6 1.72e-4 1.98e-3 .00844 .5838 .22706 .04560 .00403 1.139')
    sigma=table('1e-7 1e-7 3e-6 4e-5 8e-5 .0047 .00082 .00044 .00009 .023',
                '9e-8 1e-7 2e-6 4e-5 7e-5 .0048 .00082 .00045 .00009 .023')
    U=[goal[i] for i in [0,3,5]]
    D=[goal[i] for i in [1,2,4]]
    V0=unit(*goal[6:])
    V,T,ph,F=rootsolve(U,V0)
    printv('beta J',m.arg(m.fprod(diag(V0))/m.det(V0)),J(V))
    printv('diag phases',*ph)
    printv('positive roots',*sorted(map(m.re,diag(F))))
    W=m.diag([m.exp(1j*x) for x in [1,-2,5]])
    B=m.diag([m.exp(1j*x) for x in [2,-6,3]])
    V2,T2,ph2,_=rootsolve(U,W*V0*B)
    assert err(W*V*W.H-V2)<1e-60
    eps=m.mpf('1e-6')
    for n,sign in enumerate([[1,1,1],[-1,-1,1],[-1,1,-1],[1,-1,-1]]):
        D1=[x*q for x,q in zip(D,sign)]
        C,parts,theta=leak(U,D1,V,T)
        printv('sign '+str(sign)+' slope | exact phase(1e-6)',C,theta(eps))
        if not n:
            printv('column slopes',*parts)
            assert abs(leak(U,D1,V2,T2)[0]-C)<1e-60
            Y=V*m.diag(D1)
            for e in [0,eps,-eps]:
                target=shifted_input(T+e*Y,Y+e*T)
                dx=[abs(a-b)/s for a,b,s in zip(target,goal,sigma)]
                if e:printv('max abs normalized shift and 0-based index',max(dx),dx.index(max(dx)))
                else:assert max(dx)<1e-65
    Z=V*m.diag(D)*V.H
    rec=m.im(tr((T**-1)*Z+(Z**-1)*T))
    assert abs(rec-sum(m.im(v)*(y/x-x/y) for v,x,y in zip(diag(V),U,D)))<1e-60
    printv('receiver intensity slope',rec)
    def extra(h,k):
        return Y*m.diag([m.exp(1j*x) for x in [h,k,-h-k]])
    def conditions(h,k):
        M=extra(h,k)
        return m.im(tr((T**-1)*M)),m.im(tr((M**-1)*T))
    h,k=m.findroot(conditions,(0,0))
    M=extra(h,k)
    printv('rival phases',h,k,-h-k)
    printv('rival traces',m.re(tr((T**-1)*M)),m.re(tr((M**-1)*T)))
    assert max(map(abs,conditions(h,k)))<1e-60
    assert abs(m.det(M)-m.det(Y))<1e-60
    assert err(M*M.H-Y*Y.H)<1e-60
    assert err(M.H*M-Y.H*Y)<1e-60
    # Verify a second solution with ball arithmetic. Only centre guesses use mpmath.
    from flint import arb,acb,ctx
    ctx.prec=256
    f=(arb('513974356.2636227').log()/arb(10).log()-7)/2
    a7='4.39e-6 9.70e-6 1.93e-4 2.22e-3 .00961 .6462 .22706 .04486 .00396 1.139'
    a9='3.90e-6 8.70e-6 1.72e-4 1.98e-3 .00844 .5838 .22706 .04560 .00403 1.139'
    u,d,s,c,b,t,th12,th23,th13,delta=[arb(a)*(1-f)+arb(b)*f for a,b in zip(a7.split(),a9.split())]
    assert 0<u/c and u/c<arb('.01') and 0<c/t and c/t<arb('.01')
    C,S,E=th12.cos(),th23.cos(),th13.cos()
    H=acb(C*E)*(C*S-th12.sin()*th23.sin()*th13.sin()*acb(0,delta).exp())*(E*S)
    r1,r3=C*E,E*S
    r2=abs(H)/(r1*r3)
    assert min(r1,r2,r3)>arb('.9') and abs(H.arg())<arb('.1')
    p=u*(t*t-c*c)/(c*(t*t-u*u))
    q=t*(c*c-u*u)/(c*(t*t-u*u))
    def vec(rho):
        return [acb((r*r-z*z).sqrt(),z) for r,z in zip([r1,r2,r3],[-p*rho,rho,-q*rho])]
    centre=arb(m.nstr(m.im(V[1,1]),60))
    dr=arb('1e-40')
    for j in [-1,1]:
        X=vec(centre+j*dr)
        W=X[0]*X[1]*X[2]
        assert W.real>0 and H.real>0 and j*(W.imag-H.imag)>0
    X=vec(centre+arb('0 +/- 1e-40'))
    K=[[X[i]*X[j]-(X[3-i-j].conjugate() if i!=j else 0) for j in range(3)] for i in range(3)]
    U=[u,c,t];D=[d,s,b]
    A=[D[j]*sum(K[i][j]/U[i] for i in range(3)) for j in range(3)]
    B=[-sum(K[i][j]*U[i] for i in range(3))/D[j] for j in range(3)]
    assert arb('2.557997772263')<sum(A+B).imag<arb('2.557997772265')
    def get(h,k):
        Y=[acb(0,x).exp() for x in [h,k,-h-k]]
        return [[a*y for a,y in zip(row,Y)] for row in [A,B]]
    H0,K0=arb(m.nstr(h,40)),arb(m.nstr(k,40))
    Z=get(H0,K0)
    G=get(H0+arb('0 +/- 1e-15'),K0+arb('0 +/- 1e-15'))
    F=[sum(row).imag for row in Z]
    jac=lambda arr:[[(row[i]-row[2]).real for i in [0,1]]for row in arr]
    ((a,b),(c,d))=jac(Z)
    jacdet=a*d-b*c
    assert abs(jacdet)>0
    W=[[d/jacdet,-b/jacdet],[-c/jacdet,a/jacdet]]
    # x->x-WF(x) sends the closed ball strictly inside itself and contracts.
    for i in [0,1]:
        assert abs(sum(W[i][j]*F[j] for j in [0,1]))<arb('1e-22')
        assert sum(abs((i==k)-sum(W[i][j]*jac(G)[j][k] for j in [0,1])) for k in [0,1])<arb('1e-7')
    aa=sum(G[0]).real
    bb=-sum(G[1]).real
    assert abs(aa)<1 and abs(bb)<62
    Q=u*U[1]*t/(D[0]*D[1]*D[2])
    assert abs(Q)<1000 and abs(1/Q)<1000
    print('Arb inverse-Jacobian contraction: radius 1e-15, residual below 1e-22, norm below 1e-7')
    print('Arb normalized cubic coefficients bounded, both determinants positive for |epsilon| <= 1e-4')
