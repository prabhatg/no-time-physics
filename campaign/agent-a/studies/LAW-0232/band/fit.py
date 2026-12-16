import sympy as S
p,s,q,x=S.symbols('p s q x')
k=S.Rational(1,100000)
r=S.Rational(1,2)-p
P,H,g2,G,J=map(S.Rational,['.443923313481635','.0296930900839314','13.2910390806844','3.39927','.00189014247736816'])
B=r*q+s/2
C=q*B+2*k*(q+s)
Y=k*s**2/(B*C)
F=(r*q+p*s)/(p*B)-Y
def moment(i):
    return S.cancel((F.subs(q,S.Rational(1,4**(i-1)))-F.subs(q,S.Rational(1,4**i)))/(4**(i-1)*g2))
m1,m2=[moment(i) for i in [1,2]]
from flint import arb as A, ctx
import z3 as Z
ctx.prec=300
def arb(y):
    return A(int(y.p))/int(y.q)
def val(expr,var,a):
    v=A(0)
    for c in S.Poly(expr,var).all_coeffs():v=v*a+arb(c)
    return v
def ar(expr,a,b):
    # p and s, respectively
    def poly(z):
        u=A(0)
        for c in S.Poly(z,p).all_coeffs():u=u*a+val(c,s,b)
        return u
    top,bot=S.fraction(S.cancel(expr))
    y=poly(bot)
    assert abs(y)>0
    return poly(top)/y
def show(label,*vs):
    print(label,*['%.13g'%float(y) for y in vs])
def exclude(label,*rels):
    solver=Z.SolverFor('QF_NRA')
    solver.set(timeout=10000)
    solver.add(*rels)
    answer=solver.check()
    print(label, answer)
    assert answer==Z.unsat
X,Zed=Z.Reals('x z')
D0=Zed*(4*Zed+1)*(Zed+1)*(16*Zed+1)
D1=Zed*(4*(16*Zed+1)-18*(Zed+1))
exclude('pointwise derivative violation',Zed>=0,X>=1,X<=2,D0<D1*(X-Zed)**2)
Cmin=g2*(4*P/3-6*H)
show('derivative floor, minimum maximum amplitude endpoints and bins', Cmin,G/10*Cmin/(1+S.Rational(1,2)),G/10*Cmin*S.Rational(8,10)/(1+S.Rational(10,19)))
print('independent check of path')
Pi=S.diag(p,r,r,p)
L=S.zeros(4)
for i,spring in enumerate([p*s,k,p*s]):
    e=S.eye(4)[:,i]-S.eye(4)[:,i+1]
    L+=spring*e*e.T
I=(q*Pi+L).inv()*q
assert S.cancel(I[0,0]-F)==0 and S.cancel(I[0,3]-Y)==0
assert S.cancel(Y.subs(q,0))==1 and S.cancel(F.subs(q,0))==1
assert S.cancel(S.limit(Y*q**3,q,S.oo)-k*s**2/r**2)==0
u,v=[S.fraction(S.cancel(f))[0] for f in (m1-P,m2-H)]
lin,res=S.subresultants(u,v,p)[-2:]
poly,=[f for f,m in S.factor_list(S.Poly(res,s))[1] if f.degree()==13]
(lo,hi),=[b for b,m in S.intervals(poly,eps=S.Rational(1,10**60)) if b[0]>13 and b[1]<14]
ell=S.Poly(lin,p)
assert ell.degree()==1
D=ell.nth(1)
N=-ell.nth(0)
for expr in (u,v):
    z=S.Poly(expr,p)
    check=sum(c*N**j*D**(z.degree()-j) for j,c in enumerate(reversed(z.all_coeffs())))
    assert S.Poly(check,s).rem(poly).is_zero
S0=arb((lo+hi)/2)+A(0,arb(hi-lo))
assert abs(val(D,s,S0))>0
P0=val(N,s,S0)/val(D,s,S0)
assert A('.0085474')<P0<A('.0085475') and A('13.12079')<S0<A('13.12080')
assert ar(m1-P,P0,S0).contains(0) and ar(m2-H,P0,S0).contains(0)
show('p, s, unmatched J, J relative error',P0,S0,ar(moment(3),P0,S0),ar(moment(3)/J-1,P0,S0))
R=A('.5')-P0
Disc=(S0/2+2*arb(k))**2-8*R*arb(k)*S0
mlo,mhi=[(S0/2+2*arb(k)+a*Disc.sqrt())/(2*R) for a in [-1,1]]
show('squared poles',mlo,S0/(2*R),mhi)
for a in [1,2]:
    diag=ar(F.subs(q,-a)*G*a/10,P0,S0)
    cross=ar(Y.subs(q,-a)*G*a/10,P0,S0)
    show('x, diagonal, split, scaled split at weak G',a,diag,cross,cross/arb(G)*A('1e-12'))
pr,sr=Z.Reals('p s')
br=sr/2-(Z.RealVal('0.5')-pr)*X
cr=-X*br+Z.RealVal('0.00002')*(sr-X)
box=[pr>Z.RealVal('.0085474'),pr<Z.RealVal('.0085475'),sr>Z.RealVal('13.12079'),sr<Z.RealVal('13.12080'),X>=1,X<=2]
exclude('denominator changes sign',*box,Z.Or(br<=0,cr>=0))
exclude('split >= .00002 in absolute value',*box,Z.RealVal('3.39927')*X*sr**2>=-20*br*cr)
show('soft comparison q=1e-7, q=.001, q=1',*[ar(Y.subs(q,a),P0,S0) for a in [S.Rational(1,10**7),S.Rational(1,1000),1]])
