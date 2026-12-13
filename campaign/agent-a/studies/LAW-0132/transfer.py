"""Mean, pairing and controlled off-guide response. Symbolic, no fitted data."""
from returns import *
import sympy as s
import numpy as np
h,S=ring(8)
n=len(h)
def mean(a):return sum(a)/len(a)
def covariate(a,j):
    return F(sum(a[i]*h[(i+j)%n] for i in range(n)),n)-mean(a)*F(5,8)
A=[F(27,8)*(1+x) for x in h]
fake=[a+F(27,8)*(x-F(5,8)) for a,x in zip(A,h)]
# lag-preserving conditional counterexample with two cancellable nuisance contacts
# r_i=H_{i+1}-H_{i-1} need not have access to actual future label;
# preparation is a preloaded cyclic hidden phase.
r=[h[(i+1)%n]-h[i-1] for i in range(n)]
second=[a+F(x,4) for a,x in zip(A,r)]
with open('transfer.csv','w') as out:
    w=writer(out,lineterminator='\n')
    w.writerow(['name','avg','low','high','zero_lag','lag_1','lag_minus_1','mse'])
    for name,a in [('determinant',A),('contact',fake),('memory',second)]:
        groups=[mean([v for v,x in zip(a,h) if x==i]) for i in [0,1]]
        assert mean(a)==F(351,64)
        if name!='contact':assert groups==[F(27,8),F(27,4)]
        w.writerow([name,mean(a),*groups,covariate(a,0),covariate(a,1),covariate(a,-1),mean([(x-y)**2 for x,y in zip(a,A)])])
assert covariate(A,1)!=covariate(second,1)
# event averages versus dwell weighting for a held bit, including independently lost labels
with open('clocks.csv','w') as out:
    w=writer(out,lineterminator='\n')
    w.writerow(['high_weight','low_weight','high_fraction','conditional_held_value'])
    for hi,lo in [(1,1),(2,1),(1,2),(3,2)]:
        r=F(5*hi,5*hi+3*lo)
        w.writerow([hi,lo,r,F(27,8)*(1+r)])
# A controlled bulk test. Kappa=2, normalizations and differentiations before restriction
a,b,m,q=s.symbols('a b m q',positive=True)
eta=s.diag(-1,1,1,1)
F0=s.zeros(4);F0[2,3]=m;F0[3,2]=-m
D0=eta+s.diag(2*a*a,2*b*b,0,0)+s.sqrt(2)*F0
rad=(1-2*a*a)*(1+2*b*b)*(1+2*m*m)
assert s.expand(D0.det()+rad)==0
L0=(1-s.sqrt(rad))/2
z=(a*b*m)**2
def response(L):
    return [L,a*L.diff(a)-L,L-b*L.diff(b),L.diff(a),-L.diff(m)]
with open('bulk.csv','w') as out:
    w=writer(out,lineterminator='\n');w.writerow(['B','law','L','energy','pressure_x','pi_a','magnetic_intensity','rho_minus_T','magnetic_slope'])
    for M in [0,s.Rational(1,4),s.Rational(1,2),s.Rational(3,4)]:
        for name,L in [('det',L0),('mixed',L0+z),('masked',L0+z*(1-64*z)**2),('weak_mask',L0+z*(1-64*z)**2/100)]:
            vals=[s.simplify(v.subs({a:s.Rational(1,2),b:s.Rational(1,2),m:M})) for v in response(L)]
            base=response(L0)
            if (M==s.Rational(1,2) and name=='masked') or M==0:
                assert all(s.simplify(x-y.subs({a:s.Rational(1,2),b:s.Rational(1,2),m:M}))==0 for x,y in zip(vals,base))
            slope=s.simplify(-L.diff(m,2).subs({a:s.Rational(1,2),b:s.Rational(1,2),m:M}))
            if name=='weak_mask':assert slope>0
            w.writerow([M,name,*vals,s.simplify(vals[1]-vals[2]),slope])
assert s.simplify(response(z)[1]-response(z)[2]-2*z)==0
# Stationary reflection: reverse word and complement stock.
assert all(15-S[i]==15-S[(i+1)%n]+5-8*h[i] for i in range(n))
print('paired channels, cycle reversal, held averages, off-guide derivatives OK')
# sharp integer-window test
with open('sharp.csv','w') as out:
    w=writer(out,lineterminator='\n');w.writerow(['N','period','zeros','variance','bound'])
    for k in [1,2,3,4,8,16,32,128,512]:
        N=8*k
        h=np.array(list(map(int,C+B*(k-1)+D+B*(k-1))))
        sums=np.r_[0,np.cumsum(np.tile(h,2))]
        err=sums[N:3*N]-sums[:2*N]-5*k
        zeros=np.where(err==0)[0].tolist()
        var=F(int(err@err),2*N)
        assert zeros==[1,N+1] and var==F(N-1,N)
        w.writerow([N,2*N,' '.join(map(str,zeros)),var,F(N-1,N)])
print('sharp bound attained in nine examples')
