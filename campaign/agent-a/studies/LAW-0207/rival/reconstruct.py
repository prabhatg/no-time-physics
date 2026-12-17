from proof import i,j,prod,F,frac,S,arb,secant,coef,log
from z3 import SolverFor,Real,Or,unsat
t=Real('t')
z=SolverFor('QF_NRA')
z.add(t>=-1,t<=1,Or(8*t**4-8*t*t+1>1,8*t**4-8*t*t+1< -1))
assert z.check()==unsat
print('Chebyshev bound',z.check())
s,y=S.symbols('s y')
points=[F(0),F(1,4),F(1),F(4)]
poles=[20,24,32,48,96,384]
R=prod(s+v for v in points)*(s-i)*(s-j)/prod(v-s for v in poles)
r={v:frac(S.cancel((v-s)*R).subs(s,v)) for v in poles}
A=-sum(-v/(t-s) for t,v in r.items() if v<0)
B=-sum(v/(t-s) for t,v in r.items() if v>0)
assert S.cancel(R-A+B)==1
print("UV signed coefficient",*(str(v)+":"+str(k) for v,k in r.items()))
for n in (i,j):
    assert S.cancel(A-B).subs(s,n)==-1
    da,db=[frac(-f.diff(s).subs(s,n)) for f in (A,B)]
    assert da>0 and db>0
    for v in points:
        assert all(S.cancel(f-f.subs(s,n)).subs(s,-v)>0 for f in (A,B))
        assert S.cancel(A-B).subs(s,-v)==-1
    print("n, dA dB and difference",n,da,db,da-db)
    # y=1/t, 0≤y≤1/20. Constant y=0 component is allowed.
    P=prod(1+q*y for q in points)
    T=S.chebyshevt(4,40*y-1)
    eps=frac(P.subs(y,1/n)/T.subs(y,1/n))
    assert 0<eps<F(1,1000)
    f=S.cancel((P-eps*T)/(1-n*y))
    assert S.degree(f,y)==3
    basis=[S.cancel(P/(1+q*y)) for q in points]
    c=[frac(f.subs(y,-1/q)/b.subs(y,-1/q)) if q else frac(f.coeff(y,3)/b.coeff(y,3))
       for q,b in zip(points,basis)]
    assert S.cancel(sum(a*b for a,b in zip(c,basis))-f)==0
    print("coefficients exactly",*c)
    gain=sum(abs(a)/(n+q) for a,q in zip(c,points))
    log("error, noise gain, worst relative span two nodes (decimal ticks 1e-14)",arb(eps),arb(gain),
        arb(n*(n+4)/(4*(20-n)/6))*(1-arb(F(5,6)).sqrt())**2)
    if n==j:
        assert da<db
        m=F(199,100);U=secant(n,n)
        for mu in (F(1,2),F(1,4)):
            p=coef(m,mu)/arb(2-m)
            k=(100*p-U)*2/arb(da+db)
            aa=p/(U+k*arb(da));bb=p/(U+k*arb(db))
            assert aa>arb('0.01')>bb
            log("mu "+str(mu)+" factor, width A B, dB-dA",k,aa,bb,k*arb(db-da))
            X=100*p-U
            log("recovery error at width boundary incl 1e-6 absolute",X*arb(eps)+arb(gain)/10**6)
