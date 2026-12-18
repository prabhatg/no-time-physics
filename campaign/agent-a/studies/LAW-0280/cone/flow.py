from flint import arb as A,ctx
import z3
ctx.prec=160
def row(*xs):
    print(*(x.str(10) if isinstance(x,A) else x for x in xs))
e0=A(2941929)/10**7
limit=A(3)/10**15
emax=limit/(1-limit)
area=(e0/emax).log()
row('nominal ratio, deltaGW, |deltaGW|/3e-15',1+e0,-e0/(1+e0),e0/(1+e0)/limit)
row('maximum eta, required integrated damping',emax,area)
assert area>32 and area<33
row('threshold, x, eta_ref, eta_best, p_min_at_a2, constant_rate_min, eta_rate_.8')
for name,ratio in [('Wilson',1/(A('1.25').log())),('EW',A(10)**17),
                   ('electron',A(10)**25/511),('long',A(10)**41/4)]:
    x=ratio.log()
    ref=e0*(-(A(2)/5)*(1+x/A(2).log()).log()).exp()
    best=e0/(1+2*x)**4
    fast=e0*(-A(4)/5*x).exp()
    row(name,x,ref,best,area/(1+2*x).log(),area/x,fast)
    assert 0 < x < 94 and best>emax and ref>best
    assert (fast<emax) == (name in ('electron','long'))
    if name=='electron':
        row('largest initial eta admitted for best logarithmic flow at electron',emax*(1+2*x)**4)
row('largest initial eta admitted over x<=94',emax*(1+2*94)**4)
row('formal minimum ln(U/mu) in log rectangle',((area/4).exp()-1)/2)
def query(name,expected,*conds):
    solver=z3.SolverFor('QF_NRA')
    solver.add(*conds)
    result=solver.check()
    assert str(result)==expected
    print(name,result)
q=z3.Q
e,d,b=z3.Reals('e delta b')
obs=[e>=0, d*(1+e)==-e, d>=-q(3,10**15), d<=q(7,10**16)]
query('sign','unsat',*obs,d>0)
query('inversion','unsat',*obs,e>q(3,10**15-3))
query('whole_log_box','unsat',*obs,b>0,b<=189**4,e*b==q(2941929,10**7))
query('equality','sat',*obs,e==0)
query('tuned_UV','sat',*obs,e*189**4==q(1,10**7))
u,v,w=z3.Reals('nx2 ny2 nz2')
s=1-u*u-v*v-w*w
shell=[u>=0,v>=0,w>=0,u+v+w==1]
query('cubic_nonnegative','unsat',*shell,s<0)
query('cubic_ceiling','unsat',*shell,s>q(2,3))
query('axis_blind','sat',*shell,u==1,e==s/10,*obs)
query('diagonal_resolves','unsat',*shell,u==v,v==w,e==s/10,*obs)
