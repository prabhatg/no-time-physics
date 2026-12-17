import numpy as np
from math import log,exp
import z3
# Gap x=Delta/T, pair energies Delta/2, transition strengths trace-normalized per bath
def rates(x,kind):
    if kind=='pair':
        f=1/(1+exp(x/2))
        return np.array([f*f,(1-f)**2])
    b=1/np.expm1(x)
    return np.array([b,1+b])
print('bath gap/T up down null-up null-down beta_eff/beta two-line_beta/beta')
for kind in ('photon','pair'):
    for x in [1,2,4]:
        up,dn=rates(x,kind)
        # set total exposure scale 1/4 in leading detector approximation
        g=.25
        assert max(g*up,g*dn)<1 and abs(up/dn-exp(-x))<1e-12
        w,v=(rates(x*.5,kind)+rates(x*1.5,kind))/2
        print(kind,x,'%.9g %.9g %.9g %.9g %.9g %.9g'%(g*up,g*dn,1-g*up,1-g*dn,log(dn/up)/x,log(v/w)/x))
# Exact rotating-wave short-pulse probabilities differ from linearized counts;
# for a resonant JC swap at one frequency, sum actual Gibbs number weights.
for x in (1,2,4):
    n=np.arange(128)
    p=(1-exp(-x))*np.exp(-n*x)
    for h in (0,.7,1.5):
        up=p@np.sin(h*np.sqrt(n))**2
        dn=p@np.sin(h*np.sqrt(n+1))**2
        assert abs(up-exp(-x)*dn)<1e-13
        print('exact photon',x,h,'%.10g %.10g %.10g %.10g'%(up,dn,1-up,1-dn))
# Same mean occupation and weak-response ratio as Gibbs but wrong higher moments
x=1
p=1/np.expm1(x)
assert p<1
print('matched n=0,1 rival mean %.8f weak ratio %.8f two-quantum up 0 thermal %.8f'%(p,p/(p+1),2*p*p))
a,b,r=z3.Reals('a b r')
def test(label,want,*args):
    s=z3.SolverFor('QF_NRA')
    s.add(*args)
    assert s.check()==want
    print(label,want)
test('fermion ratio',z3.unsat,a>1,(a+1)*b==1,a*a*b*b!=(1-b)**2)
test('photon ratio',z3.unsat,a>1,b*(a-1)==1,a*b!=1+b)
test('mixture',z3.unsat,a>0,b>0,r>0,r*(a+b)!=r*a+r*b)
test('matched nonGibbs',z3.sat,a>0,a<1,(1+a)*r==a,b==0,b!=2*a*a)
test('common-speed radiation weight',z3.unsat,a>0,a*a*a==1,a!=1)
