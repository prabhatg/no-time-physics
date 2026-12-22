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
centre=arb('-0.000037574910943')
dr=arb('1e-13')
for j in [-1,1]:
    X=vec(centre+j*dr)
    W=X[0]*X[1]*X[2]
    assert W.real>0 and H.real>0 and j*(W.imag-H.imag)>0
for _ in range(135):
    Y=vec(centre)
    h=(Y[0]*Y[1]*Y[2]).imag-H.imag
    assert not h.contains(0)
    dr/=2
    centre+=dr if h<0 else -dr
X=vec(centre+arb(0,dr))
K=[[X[i]*X[j]-(X[3-i-j].conjugate() if i!=j else 0) for j in range(3)] for i in range(3)]
U=[u,c,t];D=[d,s,b]
from flint import acb_poly,arb_mat
def row(a,n):
    return [sum(K[i][j]*(D[j]/U[i])**a*(D[j]**2-U[i]**2)**n for i in range(3)) for j in range(3)]
rows=[row(a,n) for n in (0,1) for a in (1,-1)]
def terms(l):
    x=acb_poly([0,1])
    a,b,c=l
    return x*b-x*x*c.conjugate(),x*x*a-a.conjugate(),-x*b.conjugate()+c
p,q,r=terms(rows[0]);P,Q,R=terms(rows[1])
d1=p*Q-q*P
d0=p*R-r*P
res=d0**2-d1*(q*R-r*Q)
assert res[0].is_zero() and res.degree()==7
roots=acb_poly(res.coeffs()[1:]).roots(1e-32)
assert len(roots)==6
hits=0
for x in sorted(roots,key=lambda z:float(z.arg())):
    assert not d1(x).contains(0) and not p(x).contains(0) and not r(x).contains(0)
    y=-d0(x)/d1(x)
    if not abs(x).contains(1):
        print('off-circle %.9g'%float(abs(x)))
        continue
    # Laurent-conjugation involution sends a common zero to another one.
    assert all(not (1/x.conjugate()).overlaps(z) for z in roots if z is not x)
    assert abs(y).contains(1)
    a,b,m,n=[sum(a*b for a,b in zip(row,[x,y,1/(x*y)])) for row in rows]
    assert a.imag.contains(0) and b.imag.contains(0)
    w=4*(m.imag+n.imag)
    assert not w.contains(0) and w.rad()<arb('1e-20')
    print('h k slope %.10g %.10g %.10g'%(float(x.arg()),float(y.arg()),float(w)))
    hits+=1
assert hits==4
# Exclude even unrestrained common phases in four simultaneous moment equations.
T=[[z.imag for z in row]+[z.real for z in row] for row in rows]
def sub(cols):return arb_mat([[line[i] for i in cols] for line in T])
Z=-sub([2,3,4,5]).solve(sub([0,1]))
L=[[arb(1),arb(0)],[arb(0),arb(1)]]+Z.tolist()
def squares(i):
    (a,b),(c,d)=L[i],L[i+3]
    return [a*a+c*c,2*(a*b+c*d),b*b+d*d]
aa,ab,bb=arb_mat([squares(i) for i in range(3)]).solve(arb_mat([[1],[1],[1]])).entries()
assert not (aa*bb-ab**2).contains(0)
print('lift determinant',(aa*bb-ab**2).str(10))
