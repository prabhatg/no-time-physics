"""After matching the zero momentum coefficient with an elementary plaquette.
All units are dimensionless. This is an exploratory fixed-background test."""
from charge import m0, cut, me, clifford, triplet, wilson, np, pi, log
from math import sin
g=clifford()
I=np.eye(4)
v=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/np.sqrt(3)
U=[np.kron(I,q[:,None]) for q in v]
def bubble(n,q):
    # Average even part in k_x explicitly. Other reflections leave trace invariant.
    a=pi*(np.arange(n)+.5)/n
    s=np.zeros(2)
    for block in np.array_split(np.arange(n**4),max(1,n**4//1200)):
        k=a[np.array(np.unravel_index(block,(n,)*4))]
        def V(j):
            return np.sin(k[j])[:,None,None]*I+1j*np.cos(k[j])[:,None,None]*g[j]
        def H(j,t):
            x=k[j][:,None,None]+t
            return np.cos(x)*I-1j*np.sin(x)*g[j]
        A=(4+m0)*np.eye(12)-sum(U[j]@H(j,0)@U[j].T for j in range(1,4))
        B=(12+3*m0)*I-sum(H(j,0) for j in range(1,4))
        def propag(t):
            h=H(0,t)
            return np.array([U[1].T@np.linalg.solve(A-U[0]@h@U[0].T,np.broadcast_to(U[1],(len(block),12,4))),np.linalg.inv(B-h)])@V(1)
        z=propag(0)
        s+=np.trace(z@((propag(q)+propag(-q))/2-z),axis1=-2,axis2=-1).real.sum(axis=1)
    return s*np.array([1,3])/n**4
K=np.array([triplet(m0,13),3*wilson(8,24)])
print('heavy K directional control',*['%.12g'%x for x in K])
for q in [.37,1.]:
    for n in [9,13,15]:
        b=bubble(n,q)
        residual=b-4*sin(q/2)**2*K
        difference=residual[0]-residual[1]
        print('q %.4g n %s Pi %.11g %.11g residual %.10g %.10g matched_diff %.10g'%(q,n,*b,*residual,difference))
        if n==13: ref=difference
    assert abs(ref-difference)<1e-12
    print('target SE %.9g'%(abs(difference)/3.53))
a=1/137.035999206
print('granted electron running %.9g eight %.9g'%(a*log(6.07/1.81)/(3*pi),8*a*log(6.07/1.81)/(3*pi)))
for M,n in [(cut*log(8/3),1),(cut*log(9),3)]:
    print('Dirac analogy count %d energy GeV %.8g running upper %.8g anomaly upper %.8g'%(n,M,n*a*(6.07-1.81)/(15*pi*M**2),n*(a/pi)**2*(me/M)**2/45))
# Agent B #1074. Leading log sensitivity only, not fitted matter content.
from math import exp,expm1
masses=[.000511,.10566,1.777,.0022,.0047,.095,1.27,4.18,172.7]
w=[1,1,1,4/3,1/3,1/3,4/3,1/3,4/3]
for L in [1.22e19,cut]:
    k=2/(3*pi)
    base=k*sum(q*log(L/m) for q,m in zip(w,masses))
    gap=137.035999-base
    print('L %.8g base %.9g gap %.9g electron max %.9g'%(L,base,gap,3*k*log(L/1140)))
    for N in [9,24,8]:
        r=exp(-gap/(N*k))
        print('weights',N,'required ratio %.10g mass %.10g deviation from identity %.10g'%(r,L*r,expm1(r)/(4+expm1(r))))
        assert abs(base+N*k*log(1/r)-137.035999)<1e-10
