from kinetic import *
for F in (1,1000,100000,1000000):
    B,H,_,ls,sol=bg(-m.log(F)/4,m.dps)
    y=m.diag([a for a,n,E in ls])
    sound=m.diag([(n/a)**2/3 for a,n,E in ls])
    P=m.diag([2*(B*a)**3*E/(B*a)**4/n for a,n,E in ls])
    shift=m.eye(4)
    shift[2:,:2]=-B**2*y*y/(2*H)
    targets=[]
    for Q,U in zip(principal(F),[P,P*sound]):
        T=m.zeros(4)
        T[:2,:2]=p*B**7*y*Q*y/4
        T[2:,2:]=U
        targets.append(shift.T*T*shift)
    for q in (z(100),z(10000),z(100000)):
        K,V,J,*_=system(F,q)
        a,b=[m.norm(t-u)/m.norm(t) for t,u in zip(targets,[K,V/q**2])]
        print(F,q,fmt([a,b,m.norm(J/q)/m.norm(K)]))
        if q==100000:assert max(a,b)<z('1e-5')
