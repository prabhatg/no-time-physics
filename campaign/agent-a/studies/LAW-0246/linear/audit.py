"""Radiation toy. No SM likelihood or expansion backreaction."""
import math
import z3
from flint import arb, ctx
from scipy.integrate import solve_ivp

ctx.prec = 256
q = arb(1)/4
p = arb.pi()/8
k = (2/arb.pi()).sqrt()*arb(2)**(3*q)

def tail(x, nu):
    # Mellin transform, removing the k=0 pole when nu = -q.
    assert 0 < x and x <= arb(1)/2
    c = arb(2)**(-nu)/(1+nu).gamma()
    s = q+nu
    if nu == q:
        total = arb(2)**(-3*q)*q.gamma() - c*x**s/s
    else:
        assert nu == -q
        total = c*(arb(2).log()-arb.const_euler()/2+(3*q).digamma()/2-x.log())
    for j in range(1, 26):
        c *= -x*x/(4*j*(j+nu))
        term = c*x**s/(s+2*j)
        if j == 25:
            # Series ratio <= 1/12, including at j=1.
            total += arb(0, 2*abs(term))
        else:
            total -= term
    return total

def report(tag,*vals):
    for v in vals:
        assert v.rad() < arb('1e-20')
    print(tag,*[v.str(19) for v in vals])

def audit(n):
    x = (-2*arb(str(n))).exp()/2
    ip = tail(x,q)
    im = tail(x,-q)
    a,b = p*(arb(2).sqrt()*im-ip),p*ip
    # W^-1 (v',-u'), d[x^-nu Z_nu]/dx = -x^-nu Z_(nu+1).
    r = 4*p*x**(5*q)
    u,v = -r*x.bessel_y(1+q), r*x.bessel_j(1+q)
    d = u*u+v*v
    opt = -(a*u+b*v)/d
    least = k*abs(u*b-v*a)/d.sqrt()
    raw = (2*(a*a+b*b)/arb.pi()).sqrt()
    full = k*(a*a+b*b).sqrt()
    print('N',n)
    report('A B raw full optimum floor',a,b,raw,full,opt,least)
    assert least > 0
    # Independently integrate the physical variables in log(a/a0).
    end = 1000
    for init, goal in [(0,full), (float(opt),least)]:
        def evolve(t,y):
            return y[1], 1-y[1]-math.exp(4*(t-n))*y[0]
        stop = n+math.log(2*end)/2
        sol = solve_ivp(evolve,[0,stop],[init,0],method="DOP853",rtol=2e-12,atol=2e-15)
        assert sol.success
        y,z = sol.y[:,-1]
        approx = math.hypot(y,z/(2*end))*(2*end)**.75
        print('DOP853',format(approx,'.7g'))
        assert abs(approx-float(goal)) < .005

for n in (0,2,4.3,6.6):
    audit(n)

report('slope floorLimit', k*2*p*arb(2).sqrt()*arb(2)**q/(3*q).gamma(),
       k*p*arb(2)**(-3*q)*q.gamma())

# Post-freeze diagnosis using B's precise cutoffs and final-cycle estimator.
def samples():
    # Subtract the analytic lower integral up to X, including its finite part.
    ctx.prec = 940
    q = arb(1)/4
    twopi = 2*arb.pi()
    for i in range(400):
        X = 400-twopi*(399-i)/399
        def lower(nu):
            c = arb(2)**(-nu)/(1+nu).gamma()
            s = q+nu
            total = c*X**s/s if s != 0 else c*X.log()
            for j in range(1,701):
                c *= -X*X/(4*j*(j+nu))
                if j == 700:
                    total += arb(0,2*abs(c)/(s+2*j)*X**s)
                else:
                    total += c/(s+2*j)*X**s
            if s != 0:
                return arb(2)**(-3*q)*q.gamma()-total
            c0 = arb(2)**q/(3*q).gamma()
            return c0*(arb(2).log()-arb.const_euler()/2+(3*q).digamma()/2)-total
        ip,im = lower(q),lower(-q)
        Q = arb.pi()/8
        factors = [Q*(arb(2).sqrt()*im-ip),Q*ip]
        assert max(float(f.rad()) for f in factors) < 1e-30,factors
        ctx.prec = 180
        z = X**(-q)
        yield (X,*factors,z*X.bessel_j(q),z*X.bessel_y(q),
               -z*X.bessel_j(1+q),-z*X.bessel_y(1+q))
        ctx.prec = 940
    ctx.prec = 256

def revisit(samples):
    for x0 in ['.01','.0001','.000001']:
        x = arb(x0)
        n = -(2*x).log()/2
        ip,im = tail(x,q), tail(x,-q)
        a,b = p*(arb(2).sqrt()*im-ip),p*ip
        r = 4*p*x**(5*q)
        u,v = -r*x.bessel_y(1+q), r*x.bessel_j(1+q)
        opt = -(a*u+b*v)/(u*u+v*v)
        for label,delta in [('rest',arb(0)), ('Bshift',-n), ('min',opt)]:
            A,B = a+delta*u,b+delta*v
            peak = arb(0)
            for X,tA,tB,j,y,dj,dy in samples:
                Y = (A-tA)*j+(B-tB)*y-1/(4*X**2)
                V = (A-tA)*dj+(B-tB)*dy
                peak = peak.max(Y**2+V**2)
            raw = (2*(A*A+B*B)/arb.pi()).sqrt()
            report(x0+' '+label+' N displacement raw Bmax',
                   n,delta,raw,peak.sqrt()*arb(400)**(3*q))
revisit(list(samples()))

# Exact cancellation in the true radiation transfer matrix.
x = arb('.01')
ip,im = tail(x,q), tail(x,-q)
a,b = p*(arb(2).sqrt()*im-ip),p*ip
r = 4*p*x**(5*q)
u,v = -r*x.bessel_y(1+q), r*x.bessel_j(1+q)
s,t = -r*x.bessel_y(q), r*x.bessel_j(q)
zero_y = (b*s-a*t)/(u*t-v*s)
zero_v = (a*v-b*u)/(u*t-v*s)
report('tuned .01 Y Yprime',zero_y,zero_v)
assert abs(a+u*zero_y+s*zero_v)<arb('1e-40')
assert abs(b+v*zero_y+t*zero_v)<arb('1e-40')

A,B,U,V,S,T,Q,P = z3.Reals("A B U V S T Q P")
def check(label, pred, expected):
    solver = z3.SolverFor('QF_NRA')
    solver.add(*pred)
    result = solver.check()
    print('Z3',label,result)
    assert result == expected
    if result == z3.sat:
        m = solver.model()
        print('witness',m[Q],m[P])
        assert all(z3.is_true(m.eval(c)) for c in pred)

check('one_column',[U*B-V*A != 0,A+U*Q==0,B+V*Q==0],z3.unsat)
det = U*T-V*S
check('two_column_inverse',[det!=0,det*Q==B*S-A*T,det*P==A*V-B*U,
       z3.Or(A+U*Q+S*P!=0,B+V*Q+T*P!=0)],z3.unsat)
# Rounded preparations test a 10^(-10) coefficient box. Enclose residual
# of that same rational witness again using the full real-ball matrix.
col = [format(float(w),'.15g') for w in [a,b,u,v,s,t,zero_y,zero_v]]
M,N,C,D,E,F,G,H = map(z3.RealVal,col)
eps = z3.RealVal('1/10000000000')
check('pair',[Q==G,P==H,z3.Abs(M+C*Q+E*P)<eps,z3.Abs(N+D*Q+F*P)<eps],z3.sat)
check('null',[Q==0,P==0,C*Q+E*P==0,D*Q+F*P==0],z3.sat)
assert abs(a+u*arb(col[6])+s*arb(col[7])) < arb('1e-10')
assert abs(b+v*arb(col[6])+t*arb(col[7])) < arb('1e-10')
