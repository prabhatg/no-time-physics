"""Half-filled ring. All energies in initial hopping units. No continuum entropy input."""
import mpmath as m
m.mp.dps=75
pi=m.pi
def fmt(*items):
    return ' '.join('%.10f'%float(x) for x in items)
def entropy(e):
    return -sum(t*m.log(t)+(1-t)*m.log(1-t) for t in e)
def region(N,L):
    a=pi/N
    c=lambda d:m.mpf('.5') if d==0 else m.sin(d*pi/2)/(N*m.sin(a*d))
    C=m.matrix([[c(i-j) for j in range(L)]for i in range(L)])
    B=m.zeros(L)
    for j in range(1,L):
        B[j-1,j]=B[j,j-1]=-m.sin(a*j)*m.sin(a*(L-j))/(2*a*m.sin(a*L))
    e,U=m.eigsy(C)
    assert all(0<t<1 for t in e)
    k=[m.log((1-t)/t) for t in e]
    K=U*m.diag(k)*U.T
    w=m.eigsy(B,eigvals_only=True)
    assert m.norm(K*B-B*K)<m.mpf('1e-42')
    positive=lambda v:min(x for x in v if x>m.mpf('1e-40'))
    slope=positive(k)/positive(w)
    err=m.norm(K-2*pi*B)/m.norm(K)
    return C,B,K,slope,err,entropy(e)
def trace(X):return sum(X[i,i].real for i in range(X.rows))
def experiment(r):
    N=34
    a=pi/N
    g=m.mpf('.25')
    occ=[m.cos(2*a*i) for i in range(-8,9)]
    b0=2*sum(occ)/N
    q0=-g*b0
    J0=1+g*q0
    print('b0 q0 bareJ',fmt(b0,q0,J0))
    F=lambda t:t**2*(t**2-m.sin(a)**2)**2
    d=sum(t**3*F(t) for t in occ)/sum(t*F(t) for t in occ)
    rival=lambda t:t*(1+m.mpf('.9')*F(t)*(t*t-d))
    assert abs(sum(map(rival,occ))-sum(occ))<1e-65
    print('d',fmt(d))
    print('L8 k gap ratio, tilt, norm of sign-flip difference, central hopping expectation change')
    C,B,K,*_=r[8]
    gaps=m.eigsy(K,eigvals_only=True)
    O=m.eye(8);O[4,4]=-1
    print(fmt(gaps[5]/gaps[4],m.log(3)/m.log(1.5),m.norm(K-O*K*O)/m.norm(K),-4*C[3,4]))
    print('L4 slope / held L8 slope, rel low-gap error, full norm error',
          fmt(r[4][3],r[8][3],r[4][3]/r[8][3]-1,m.norm(K-r[4][3]*B)/m.norm(K)))
    for h in [1,3]:
        t=m.sin(h*a)
        db=-4*t/N
        gap=-N*db
        print('transition',h,'gap db force turn peakP recoilK_lattice rivalGap rivalTurn')
        print(fmt(gap,db,-g*db,-2*g*db,-g*db,-2*h*a,4*rival(t),8*g*rival(t)/N))
        if h==1:assert abs(4*rival(t)-gap)<1e-65
        def energy(q,p,b):return N*((p*p+q*q)/2-(J0-g*q)*b)
        for u in [0,pi/6,pi/2,pi,2*pi]:
            q=q0-g*db*(1-m.cos(u)); p=-g*db*m.sin(u)
            assert abs(energy(q,p,b0+db)-energy(q0,0,b0)-gap)<1e-60
            assert abs((-q-g*(b0+db))+(q+g*(b0+db)))<1e-60
        print('L dS_finite dK D 2pi_dB L4gapcal_dB fitted_transfer_theta')
        for L in [4,8]:
            C,B,K,_,_,S=r[L]
            def delta(j):
                return (m.exp(1j*j*(pi/2+h*a))-m.exp(1j*j*(pi/2-h*a)))/N
            E=m.matrix([[delta(i-j) for j in range(L)]for i in range(L)])
            assert abs(2*E[0,1].real-db)<1e-65
            change=entropy(m.eighe(C+E,eigvals_only=True))-S
            dk=trace(K*E); dbeta=trace(B*E)
            assert dk>=change
            print(L,fmt(change,dk,dk-change,2*pi*dbeta,r[4][3]*dbeta,dk/dbeta))
    print('aperture Boltzmann enhancement',fmt(m.cosh(.5)))
if __name__=='__main__':
    print('N L slope rel_slope_error rel_Frob entropy pass5')
    for N in [10,18,34]:
        r={}
        for L in range(2,N//2+1):
            r[L]=region(N,L)
            t,e,S=r[L][3:]
            print(N,L,fmt(t,t/(2*pi)-1,e,S),int(abs(t/(2*pi)-1)<=.05))
    experiment(r)
    # Prospective common readout. Filter to one particle in the union of the
    # lowest three positive-cost modes, tracing out all other modes.
    C,B,K=r[8][:3]
    e,U=m.eigsy(K)
    W=U[:,4:7]
    def dist(h):
        z=m.expm(-h)
        return z/trace(z)
    def entropy_matrix(M):return -sum(x*m.log(x) for x in m.eighe(M,eigvals_only=True))
    M=W.T*K*W
    truth=dist(M)
    zfull=m.fprod(1+m.exp(-x) for x in list(e)[4:7])
    print('accepted sector probability',fmt(trace(m.expm(-M))/zfull))
    G=W.T*B*W
    assert 0<G[0,0]<G[1,1]<G[2,2] and max(abs(G[i,j]) for i in range(3) for j in range(i))<1e-42
    R=m.eye(3); R[0,0]=R[1,1]=0; R[0,1]=R[1,0]=1
    tilt=m.diag([0,m.log(1.5),m.log(3)])
    for label,h in [('BW',2*pi*G),('tilted',tilt),('flat',m.zeros(3)),('swapped',R*M*R.T)]:
        loss=trace(truth*h)+m.log(trace(m.expm(-h)))-entropy_matrix(truth)
        print('prospective',label,'nats',fmt(loss))
