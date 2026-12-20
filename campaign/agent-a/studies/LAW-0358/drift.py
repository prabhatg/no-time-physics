"""Exploratory common-setting robustness. Uniform adversarial intervals, no random errors."""
from predict import calibration,I,fmt,odds
import numpy as np
def bracket(B,F,r,eps):
    # x = m^2/(m^2+4 chi) and f(x)=chi*x/((1+chi)x-1)
    z=1+r
    G=(1+z)*F-B;R=np.linalg.solve(G,B)
    # f = z/(1+z) * (1 + 1/((1+z)x-1))
    L=z/(1+z)*(B+B@R-eps*((I+R).T@(I+R)+(1+z)*R.T@R))
    z=1-r
    a=4/(4+z);b=16/(16+z)
    slope=(16/15-4/3)/(b-a)
    intercept=16/15-b*slope
    U=intercept*B+slope*F+(intercept-slope)*eps*I
    return L,U
for name,B,F,t in calibration():
    for r in [0,.015,.05,.1,.2]:
        L,U=bracket(B,F,r,.0001)
        o,_=odds(L,U,t)
        print(name,r,fmt(*o),fmt(o[1]-o[0]))
        for x in np.linspace(-r,r,41):
            z=1+x;G=(1+z)*F-B;assert np.linalg.eigvalsh(G)[0]>0
            l=z/(1+z)*(B+B@np.linalg.solve(G,B))
            a=4/(4+z);b=16/(16+z)
            u=(4/3*(b*B-F)+16/15*(F-a*B))/(b-a)
            assert min(np.linalg.eigvalsh(q)[0] for q in (l-L,U-u))>-1e-9
