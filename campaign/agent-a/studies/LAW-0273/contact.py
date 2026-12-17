"""One-loop leading-log sensitivity. No claim of an RG invariant observable."""
from flint import arb as A,ctx
ctx.prec=180
M=A('2.435e18');p=A('.938272');f=(M*p).sqrt();pi=A.pi()
F=A('1555848.307')**2
H=F/(M*A(3).sqrt())
R=A('19817.32');n=A('9059.320649');B=16*pi**2
def report(tag,*args):print(tag,*(x.str(11) for x in args))
def calc():
    color=A(9)*100000**2+12*30000**2
    report('H_GeV f_GeV color_S2',H,f,color)
    for S in (color,color+2*1100**2+n**2/2):
        k=3*S/(8*pi**2)
        wmax=(R/k).sqrt()
        report('minimal k cap_GeV B_only_cap H_cost cost1100/R cost_saxion_close/R',
            k,wmax,A(3).sqrt()*wmax,k*H**2,k*1100**2/R,k*(n/4)**2/R)
        assert wmax<A('.0023')
        report('max 1-3c, max abs(r-1) at w=3000',R*8*pi*pi/(2*S*3000**2),(R*8*pi*pi/(S*3000**2)).sqrt())
    # local running projection at matching. beta_gauge = -8 C g² M_g² /16pi² per scalar.
    for group,S,C in [('SU2',A(12)*30000**2,A(3)/4),('SU3',color,A(4)/3)]:
        for g2 in [A('.1'),A('.4')]:
            cost=S*16*C*g2*280000**2/(B*8*pi**2)
            report(group+' g2 gauge_sensitivity_per_log_squared ratio_to_R',g2,cost,cost/R)
            assert cost>10**12*R
    report('eta_canonical eta_shift eta_canonical_plus_contact_cX1',A(3),A(0),A(0))
    for w in [H,A(1100),A(3000)]:
        report('w Fhidden_sqrt saxion_mass hidden_cancel_to_J w_over_H',w,(A(3).sqrt()*w*M).sqrt(),2*w,A('3.21e-6')/(3*w*w*M*M),w/H)
    # m0^2=3H² from the inflating sector alone. potential density log derivative at z=0.
    report('pure_inflation_cost_origin',2*color*3*H**2/(8*pi*pi))
if __name__=='__main__':calc()
