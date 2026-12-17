from flint import arb as A,ctx
from z3 import *
ctx.prec=160
f=(A('2.435e18')*A('.938272')).sqrt()
H=A('1555848.307')**2/(A('2.435e18')*A(3).sqrt())
eps=f/A(6).sqrt()/A('2.435e18')
rate=A('9059.32')**3/(32*A.pi()*f**2*H)
y=A('1e8').log()+A('.001')
xi=A('.03')
k=(2*eps*xi).exp()-1+A('1e-18')
ds=(2+xi)*k
area=3*y+6*rate*A(10)**4
q=ds*area/9
dn=(ds+q)*y/9
print('eps Gamma0/H y_upper Kbound Dcorr intL q expansionBound')
print(*[a.str(12) for a in [eps,rate,y,k,ds,area,q,dn]])
assert dn<A('3e-9')
# initial energy sensitivity at fixed B from perturbing initial log density
# m'(y)=(1-L/D)m. At start L<=3.018, D>=3, D<=4.
# m_i difference rate <= .26. Transport with derivative bounded by 1 - 3/4.
# Simpler log m derivative nonincreasing along log-fraction propagation.
assert 3*rate*A('.0005').exp()<A('.018')
print('dN/dlogArrival upper', (A(1)/3+y*A('.26')/9).str(12))
assert (A(1)/3+y*A('.26')/9)<A('.87')
def check(name,answer,*conds):
    s=Solver()
    s.add(*conds)
    assert s.check()==answer
    print(name,answer)
    if answer==sat:
        print('witness',*sorted((str(a),str(s.model()[a])) for a in s.model().decls()))
x,m,k,L,e,w,D,z,P,Q=Reals('x m k L e w D z P Q')
check('D_floor',unsat,x>=0,x<=.03,m>=0,k>=0,m+k<=1,4-x-(1-x)*m+(2+x)*k<3)
check('ratio_growth',unsat,D>=3,z>=3,L>=3,w>=0,e>=0,w*D*z==L*(D-z),D-z<=e,9*w>L*e)
check('positive_kinetic_increases_D',unsat,x>=0,x<=.03,m>=0,k>0,k<1,D>=3,L>0,4-x-(1-x)*m==D,D+(2+x)*k<=D)
# Allowed gain for the angular power at K=130, represent 10^9 P_N + gain corrections by conservative boxes.
cond=[P>=2.1019,P<=2.1021,Q>=.00464,Q<=.00467,m>=.0011,m<=.00121,z==P+m*x+Q*x*x]
check('all_gains_up_to_one_pass',unsat,*cond,x>=-1,x<=1,Or(z<2.079,z>2.121))
check('all_gains_beyond_2p3_fail',unsat,*cond,Or(x<=-2.3,x>=2.3),z<=2.121)
check('calibrated_degenerate_response',sat,P==2.102,Q==.00465,m==.00115,x>5,z==P+m*x+Q*x*x,z>2.2)
