"""Read certified integer bounds. All result intervals are outward via Arb."""
import csv,sys
from flint import arb as A
from periodic import cert,decimal,S
Q=list(csv.reader(open('tight.csv')))
tight={int(l):(int(a),int(b)) for l,j,r,a,b in Q if [j,r]==['1','4']}
assert sorted(tight)==[32,48,64] and len(Q)==3
out=csv.writer(sys.stdout,lineterminator='\n')
out.writerow('L invH regime kappaLo kappaHi B0Lo B0Hi B2Lo B2Hi B2overB0Lo B2overB0Hi scoreLo scoreHi inertialMassLo inertialMassHi inertialKineticLo inertialKineticHi speed clock'.split())
def interval(x,y):
    assert x<y
    return decimal(x),decimal(y,True)
def kin(m,g):return ((2*m)**2+4).sqrt()-((2*m-g)**2+4).sqrt()
cases=[tuple(map(int,row)) for row in csv.reader(open('levels.csv'))]
assert [r[:3] for r in cases]==[(L,J,3) for L in (32,48,64) for J in (1,2)]
for L,J,R,s,S0,f,F,g,G,m,M,t,T,k,n,N,u,U,l in cases:
    if J==1:
        mm,nn=tight[L]
        assert m<mm<M and n<nn<N
        m,N=mm,nn
    assert (t,T)==(2*s,2*S0) and 2*s+S>max(T,U)
    # Additive unit-rest subtraction per charge. Compare squared energies.
    d,D=S-S0,S-s
    def speed(a,b,v):
        assert b>=a>0 and a*a>v*v
        return a*a-v*v,b*b-v*v
    from grid import grid
    w2=int(grid(8,L,J,0,2).split()[5+L//4])
    speeds=[speed(w2,w2,S),speed(g+d,G+D,S)]
    speeds.append(((n+2*d)**2-(M+2*D)**2,(N+2*D)**2-(m+2*d)**2))
    assert min(x[0] for x in speeds)>0
    assert max(x[0] for x in speeds)*10000 > min(x[1] for x in speeds)*10201
    row=dict(W=8,L=L,invH=J,X=0,weight=2,cap=0,E0Lo=m+2*d,E0Hi=M+2*D,E2Lo=n,E2Hi=N,
             T0Lo=2*S,T0Hi=2*S,T2Lo=u,T2Hi=U,speedPass=0)
    c=cert(row)
    assert c[16:18]==['0','0']
    b,B,q,Q=[A(x)/S for x in (t-M,T-m,u-N,U-n)]
    if J==1:
        assert 100*(u-N)>101*(T-m) and c[6]=='localized' and A(c[11])>A('1.44')
    else:
        assert c[6]=='finite' and A(c[11])>A('1.10')
    a=A(2).sqrt()+A(s-F)/S
    z=A(2).sqrt()+A(S0-f)/S
    assert a>0 and 2*a>B and kin(a,b)>0
    x,y=q/kin(z,B),Q/kin(a,b)
    assert x>A('1.01')
    out.writerow([L,J,*c[6:9],*interval(b,B),*interval(q,Q),*interval(q/B,Q/b),
       *c[11:13],*interval(a,z),*interval(x,y),c[15],c[17]])
