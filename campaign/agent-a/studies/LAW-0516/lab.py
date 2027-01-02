"""One physical pulse, plus a separate ideal branching benchmark. No measured trials."""
from math import sqrt,sin,asin,log,pi
from scipy.stats import binom
def line(label,*xs):
    print(label,*['%.10g'%x for x in xs])
m=5000
alpha=.005
null=.0012
k=int(binom.isf(alpha,m,null))+1
tail=lambda p:binom.sf(k-1,m,p)
assert tail(null)<=alpha<binom.sf(k-2,m,null)
eta=.4
d=1.e-4
p=.06
theta=asin(sqrt(p))
def both(n):
    return 1-2*(1-d)*(1-eta/2)**n+(1-d)**2*(1-eta)**n
early=(1-p)*both(1)+p*both(2)
late=1-(1-d)*((1-p)*(1-eta)+p*(1-eta)**2)
late*=d
low=.999*.059*2*.49*.51*.40**2
line('pulse_rad and p0..p4',theta,*[sin(theta*sqrt(n))**2 for n in range(5)])
line('ordinary_pi_thinned p0..p4',*[p*sin(pi*sqrt(n+1))**2/sin(pi*sqrt(2))**2 for n in range(5)])
line('threshold alpha_actual alpha_previous',k,tail(null),binom.sf(k-2,m,null))
line('nominal_pre post rate and mean',early,late,m*early,m*late)
line('nominal_joint_power conservative_pre minimum_pre_power union_bound_joint',tail(early)*(1-tail(late)),low,tail(low),max(0,tail(low)-tail(null)))
line('minimum independent zero false trials for upper .0012 at .995',int(log(.005)/log(1-null))+1)
line('nominal actual false tail post',tail(late))
line('trial singles pre post excluding dark',(1-p)*eta/2+p*(1-(1-eta/2)**2),((1-p)*eta+p*(1-(1-eta)**2))/2)
# Exact distinguishability of identical marginals is a different question for bucket detectors.
# Number means match. For a threshold detector two photons hitting one arm yield only one click.
q=1.06
a=b=.2
def click(t):return q*t/(1+(q-1)*t)
A,B,S=click(a),click(b),click(a+b)
C=A+B-S
r=(C/(A*B))/(1+sqrt(1-S*C/(A*B)))
assert abs(1/(1-r)-q)<1e-12
line('geometric A B S C inverse_q',A,B,S,C,1/(1-r))
# Exploratory independent donor challenge: verify one separate n=3 Fock input.
# Include conservative 0.001 leakage and 0.001 readout offsets, if independently bounded.
m3=200
null3=.005
p3=sin(theta*sqrt(3))**2
k3=int(binom.isf(alpha,m3,null3))+1
line('three_input exploratory null bound target threshold alpha power',null3,p3,k3,binom.sf(k3-1,m3,null3),binom.sf(k3-1,m3,.8*p3))
