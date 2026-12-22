"""Independent path enumeration for the reviewer topology, with a bounded trial plan.
The only randomization below is in the model. All probabilities computed deterministically."""
import sympy as s
from collections import defaultdict
from scipy.stats import binom
from math import log
g=s.Symbol('g',real=True)
def coeff(cross,reverse=False):
    net=defaultdict(list)
    def add(i,j):
        net[i].append(j); net[j].append(i)
    for sheet in '+-':
        for f,t in [('A','0'),('B','1')]:
            add(f,t+sheet)
        for u,v in ['01','12','13','30']:add(u+sheet,v+sheet)
        add('2'+sheet,'0'+('+-'[sheet=='+'] if cross else sheet))
    source,sink=('B','A') if reverse else ('A','B')
    y=[0]*8
    def walk(frm,at,k,w):
        d=len(net[at])+int(at in ['A','B'])
        if at==sink:y[k]+=w*s.Rational(2,d)
        if k==7:return
        for to in net[at]:
            f=s.Rational(2,d)-int(to==frm)
            if f:walk(at,to,k+1,w*f*(g if {at,to}=={'1+','2+'} else 1))
    walk('*',source,0,s.Integer(1))
    return list(map(s.factor,y))
a,b=coeff(False),coeff(True)
assert coeff(False,True)==a and coeff(True,True)==b
assert a[:7]==b[:7]
assert (a[7].subs(g,1),b[7].subs(g,1))==(s.Rational(47,216),)*2
assert (a[7].subs(g,-1),b[7].subs(g,-1))==(-s.Rational(25,216),-s.Rational(49,216))
print('order 7 straight crossed difference',a[7],b[7],s.factor(a[7]-b[7]))
print('power ratios',s.Rational(25**2,47**2),s.Rational(49**2,47**2))
# Random independent gate setting for each fresh launch. Keep first M order-7 detections;
# if fewer than M within N trials, report unresolved. No repeat of failed runs.
M=60
r0,r1=[k*k/47**2 for k in (25,49)]
p0,p1=[r/(1+r) for r in [r0,r1]]
def tail(p,j):return binom.sf(j-1,M,p)
k=next(j for j in range(1,M+1) if tail(p0,j)<=.05)
def fmt(*x):return ' '.join('%.10g'%a for a in x)
print('m k p_straight p_cross alpha_cond power_cond',M,k,fmt(p0,p1,tail(p0,k),tail(p1,k)))
print('logLR at k',fmt(k*log(p1/p0)+(M-k)*log((1-p1)/(1-p0))))
N=6000
for eff,r in [(1,1),(.8,.95),(.8,.9)]:
    for i,(amp,p) in enumerate([(25,p0),(49,p1)]):
        pc=eff*r**14*(47**2+amp**2)/(2*216**2)
        missing=binom.cdf(M-1,N,pc)
        complete=binom.sf(M-1,N,pc)
        choose=complete*tail(p,k)
        hit=choose if i else complete-choose
        wrong=complete-hit
        print('N model eta r accept mean success wrong unresolved',N,i,fmt(eff,r,pc,N*pc,hit,wrong,missing))
        assert abs(hit+wrong+missing-1)<1e-12
# Relative attenuation, no false positives, independent trials. Robust threshold for known bounds.
for h in (1.1,1.5,1.96):
    q0=r0*h/(1+r0*h); q1=r1/(h+r1)
    j=next(j for j in range(1,M+1) if tail(q0,j)<=.05)
    print('factor cutoff worst_cond_size power',fmt(h,j,tail(q0,j),tail(q1,j)))
print('relative gain factor losing identification',fmt((r1/r0)**.5))
