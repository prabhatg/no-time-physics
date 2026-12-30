"""Gupta et al PRL 89 140401 Fig. 5 and accompanying text. Exploratory."""
from math import exp,erfc,sqrt
from statistics import NormalDist
N=NormalDist()
s,se=3.06,.10
for d in [0,.5,1]:
    def E(x):
        y=x*x
        return y+d*y*(y-1)**2*exp((11/12)*(4-y))/36
    for x in 1,2:
        for h in 1e-5,5e-6:
            assert abs((E(x+h)-E(x-h))/(2*h)-2*x)<1e-8
    pred=(2*E(1)+E(2))/(2*E(1))
    z=(s-pred)/se
    a=.05
    k=N.inv_cdf(1-a/2)
    delta=(pred-3)/se
    print("d slope z p logLR_vs_free power_vs_3",*('%.8g'%x for x in (d,pred,z,erfc(abs(z)/sqrt(2)),-.5*z*z,N.cdf(delta-k)+N.cdf(-delta-k))))
for u in s-k*se,s,s+k*se:
    r=(u-1)/2
    print('relative gap %.8g relative Fisher %.8g'%(r,r*r))
