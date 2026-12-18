"""UV log with a rank-one Dirac mass, scalar light pole subtracted. No fit."""
import sympy as S
from flint import arb as A,ctx
ctx.prec=192
t=S.Symbol('t')
F=S.factor
p=(1+2*t-t*t)/(1+t*t)
q=p-4*t/(1+t*t)
g=F(p*p-1)
R=S.Rational
def average(func):return F(sum(func(c) for c in (p,q))/2)
def at(f):return F(f.subs(t,R(1,5)))
def P(f):return S.Poly(F(f).as_numer_denom()[0],t)
def arb(f,v):
    def comp(a):
        z=A(0)
        for b in S.Poly(a,t).all_coeffs():z=z*v+int(b)
        return z
    a,b=F(f).as_numer_denom()
    return comp(a)/comp(b)
def report(label,f,v):
    print(label,arb(f,v).str(15))
for sig in [1,-1]:
    vs=[p,sig*q]
    us=[p,q]
    w=F((1-vs[1])/(p-vs[1])); z=F(1-w)
    assert F(w*p+z*vs[1])==1
    a=[average(lambda c:2*u*u/(c*(u+c)**2)) for u in us]
    b=[F(R(2,3)*j-v*x/3) for j,v,x in zip((1,sig),vs,a)]
    def h(i,j):
        u,v=us[i],us[j]
        e=1 if i==j else sig
        return average(lambda c:(1+e)/(u+v)+2*e*u*v*(c+e*(u+v+c))/(c*(u+v)*(u+c)*(v+c)))
    h1,h2,hx=h(0,0),h(1,1),h(0,1)
    mass=F(w*z*(h1+h2-2*hx))
    heavy=F(z*z*h1+w*w*h2+2*w*z*hx-z*a[0]-w*a[1])
    rot=F(2*w*z*(p-vs[1])*(z*(hx-h1)+w*(h2-hx)))
    ferm=F(w*(b[0]-a[0])+z*(b[1]-a[1])+rot)
    ze=F(R(2,3)*(1/p+1/q))
    phot=F((R(2,3)*(p+q)-ze)/2)
    diff=F(ferm-phot)
    induced=F(diff+(p-1)*(1-vs[1])*mass)
    dv=[F(y-u*x) for x,y,u in zip(a,b,vs)]
    dtr=F(2*sum(i*j for i,j in zip(vs,dv)))
    ddet2=F(2*p*vs[1]*(dv[0]*vs[1]+p*dv[1]))
    dqf=F(ddet2-dtr+2*g*g*heavy)
    dqg=F(g*g*ze)
    dq=F(dqf-dqg)
    print('sign',sig)
    # Arbitrary matched spectators, eliminate electric logarithm.
    inv=F(2*g*g*ferm+(1-p*q)*dqf)
    assert F(inv-2*g*g*diff-(1-p*q)*dq)==0
    # Both numerators have the root zero only in [0,5/12].
    assert P(inv).count_roots(0,R(5,12))==1 and P(inv).eval(0)==0 and at(inv)>0
    print('spectator invariant',inv,'value/(2g²)',at(inv/(2*g*g)))
    de=at(dq/g**2)
    db=F(de+2*at(diff))
    assert de>0 and db>0
    print('unequal control E B speed charge²',de,db,S.sqrt(db/de).evalf(12),(3*S.sqrt(de*db)/2).evalf(12))
    for label,f in [('mass',mass),('heavy',heavy),('rotation',rot),('fermion',ferm),
                    ('photon',phot),('diff',diff),('unsubtracted',induced),('quartic',dq)]:
        print(label,F(f),'at 1/5',at(f))
    L=P(diff); U=P(induced)
    Q=P(dq)
    assert S.gcd(L,Q).monic().as_expr()==(t**2 if sig==1 else t)
    print('gcd',S.gcd(L,Q).monic().as_expr(),'leading diff',S.series(diff,t,0,4))
    for poly in (L,U):
        assert poly.count_roots(0,R(5,12))==(1 if sig==1 else 2) # includes t=0
        if sig==1:continue
        l,r=R(1,10),R(1,3)
        assert poly.eval(l)*poly.eval(r)<0
        for i in range(130):
            m=(l+r)/2
            if poly.eval(m)*poly.eval(l)>0:l=m
            else:r=m
        def val(x):return A(int(x.p))/int(x.q)
        v=val(l).union(val(r))
        print('root','mass fixed' if poly==L else 'unsubtracted',v.str(15))
        report('g',g,v)
        if poly==L:
            for tag,f in [('mass',mass),('heavy',heavy),('relative speed',diff),('fermion Q',dqf),('photon Q',dqg),('difference Q',dq)]:
                report(tag,f,v)
            assert not arb(dq,v).contains(0)
    if sig==1:
        assert at(diff)==-R(110899,668304)
        report('coefficient at t=0.2',diff,A(1)/5)
        print('including coupling and ln 10',(arb(diff,A(1)/5)*A(10).log()/(137*A.pi())).str(12))
u=1/(137*A.pi())
print('IR factor for log span 50',(1/(1+100*u/3)**3).str(13))
