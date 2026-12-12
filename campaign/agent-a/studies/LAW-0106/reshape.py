"""Exploratory follow-up. Rescue the original duration with a smooth flat-topped rate."""
from limits import capacity
from shells import *
from scipy.integrate import cumulative_simpson
from scipy.optimize import brentq
def run(n):
    x=np.linspace(0,1,n+1)
    length=quad(lambda m:1/capacity(m),.5,.95,epsabs=1e-12)[0]
    def speed(x):return primitive(x/.2)*primitive((1-x)/.2)/.8
    z=solve_ivp(lambda x,m:-length*speed(x)*capacity(m),(0,1),[.95],
                method='DOP853',max_step=.01,rtol=1e-12,atol=1e-14,t_eval=x)
    m=z.y[0];dm=-length*speed(x)*capacity(m)/6
    A,P=shell(a,0,m,0,dm);B,Q=shell(b,m,M,dm,0)
    def integral(y):return simpson(y,x=6*x)
    assert max(abs(P/A))<1 and max(abs(Q/B))<1
    return np.array([m[-1],max(abs(P/A)),max(abs(Q/B)),max(-dm/capacity(m)),integral(-dm),
                     integral(-dm/S(a,m)),integral(-dm/S(b,m)),integral((rate(a,m)-rate(a,.95))*S(b,m)*S(D,M)/S(b,M))])
lo=run(2048);hi=run(4096)
print('final m, ratios, use, emitted mass, local loss, local gain, phase',hi,'refinement',abs(lo-hi).max())
