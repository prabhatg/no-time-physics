"""Exploratory lower threshold if three extra tastes are lifted together."""
from scipy.integrate import quad
from scipy.optimize import brentq
from math import pi, log1p, hypot, sqrt
from statistics import NormalDist
alpha=1/137.0360037
me=.000510999
def delta(M):
    def f(x):
        v=x*(1-x)
        return v*log1p((6.07-1.81)*v/(M*M+1.81*v))
    return 6*alpha/pi*quad(f,0,1,epsabs=1e-13)[0]
for s in [.00008,.00023]:
    up=.0044+NormalDist().inv_cdf(.975)*hypot(.00058,.00043,.00030,s)
    M=brentq(lambda t:delta(t)+.0046-up,me,50)
    print("theory_sd %.7g min_mass_GeV %.9g ratio %.9g VP_moment_est %.8g"%(s,M,M/me,3*(alpha/pi)**2*(me/M)**2/45))
for mass in [me,.1,1,2,5,10,100]:
    print("M %.8g OPAL_SM_plus_three %.8g"%(mass,.0046+delta(mass)))
assert delta(1)>delta(2)>delta(5)
# Group slope fit from response coefficient. Two-sided comparison, known fixed errors.
size=.025
z=NormalDist().inv_cdf(1-size/2)+NormalDist().inv_cdf(.90)
d=abs(-.1871377829+1/12)
print("axis gamma difference %.9g sufficient standard error %.9g"%(d,d/z))
