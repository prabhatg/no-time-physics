"""Independent checks for LAW-0479. GeV and micrometres, stdlib only."""
from math import sqrt, exp, pi, log
from statistics import NormalDist
M = 2.435e18
beta = 1/sqrt(6)
f = sqrt(M*.938272)
m0 = .13498*.0921/f
L0 = 1.973269804e-10/m0
gold = (1+sqrt(5))/2
L, H = L0*gold, L0/gold
c, s = gold/sqrt(1+gold**2), 1/sqrt(1+gold**2)
assert abs(c*s-1/sqrt(5)) < 1.e-15
print('light and heavy lengths um %.8f %.8f'%(L,H))
for q2 in [0,1,3,100]:
    low, high = 1/(q2+gold**(-2)), 1/(q2+gold**2)
    for sign in [-1,1]:
        AA = c*c*low + (sign*s)**2*high
        SS = s*s*low + c*c*high
        AS = c*s*(low+sign*high)
        assert abs(AA-(q2+2)/(q2*q2+3*q2+1)) < 1.e-14
        assert abs(SS-(q2+1)/(q2*q2+3*q2+1)) < 1.e-14
        assert abs(AA*SS-AS**2 - (c*c-sign*s*s)**2*low*high)<1.e-14
        if sign==-1:
            assert abs(AS-1/(q2*q2+3*q2+1)) < 1.e-14
        else:
            assert abs(AS-(2*q2+3)/sqrt(5)/(q2*q2+3*q2+1)) < 1.e-14
print('two diagonal responses equal for both models, mixed response changes')
print('gap um, heavy/light, sum/difference, third residual over actual, with gaps +25,+50 um')
for gap in (10,25,50,75,100,150):
    x,y = L*exp(-gap/L),H*exp(-gap/H)
    u,v=exp(-25/L),exp(-25/H)
    F=[x*u**j-y*v**j for j in range(3)]
    residual = F[1]**2/F[0]/F[2]-1
    assert abs(residual - x*y*(u-v)**2/(F[0]*F[2])) < 1.e-13
    assert F[0]>F[1]>F[2]>0
    print('%3d %.8f %.8f %.8f'%(gap,y/x,(x+y)/(x-y),residual))
    if gap==75:
        target = log(1+residual)/(2*NormalDist().inv_cdf(.99)*sqrt(6))
        print("99pct one-sided Gaussian log-SD, 75 um, flat-slope equivalent nm %.8g %.8g"%(target,1.e3*L*target))
print('single Dirac illustrative threshold scales GeV for curvature m0^2, |shift|=f')
n=4
print('%.7g %.7g'%((16*pi*pi*M*M*m0**2/(n*beta**2))**.25,
                    (16*pi*pi*M*f*m0**2/(n*beta))**.25))
for mass in (173,1000,100000):
    T = n*beta*mass**4/(16*pi*pi*M)
    print('%d GeV |shift|/f linearized %.8g, curvature/m0^2 %.8g'%(mass,T/(m0*m0*f),T*beta/(M*m0*m0)))
