"""Variable exotic masses, all MSSM log thresholds independent. See bridge.md."""
from contact import *
from z3 import Reals,Solver,unsat,sat
Z=A('91.19')
T=(M/Z).log()
q=-10*A('58.95')+6*A('29.62')+16*A('8.57')
assert 4*pi/(A('8.57')+7*T/(2*pi))>A('.1')
assert 4*pi/(A('29.62')+A(19)/6*T/(2*pi))>A('.1')
k=12*16*A(3)/4*A('.1')/(B*8*pi**2*R)
for bound in [M,f*pi.sqrt(),f/2,A(100000)]:
    log=((59-q)*2*pi-30*T-12*(bound/Z).log())/96
    floor=Z*Z*log.exp()
    ratio=k*floor*floor
    report('Dmax QGmin cost/R extra_projection_to_hide',bound,floor,ratio,ratio.log()*96/(4*pi))
    assert ratio>158600
for eps in [1,2,3]:
    report('per-axis-jump cost/R (fixed g2 floor)',A(eps),k*Z**4*(((59-q-32*eps)*2*pi-42*T)/48).exp())
for cap in [f/2,f*pi.sqrt()]:
    S=Z*(((59-q)*2*pi-108*(cap/Z).log())/64).exp()
    report('common Yukawa-cap minCommon',2*cap/f,S)
# Point rival to the fixed spectrum. Fix mD=mQ and tune U to meet all three.
# Solve x1-x2=x3-x2=0 for t and log U, keeping active thresholds explicit.
for threshold in [100000,1000000]:
    D=f/2;S=A(threshold)
    base=[A(59),A('29.57'),A('8.47')]
    full=[A('11.2'),A(8),A(4)]
    below=[A('8.7'),A(23)/6,A(0)]
    a=[2*pi*x+(b-c)*(S/Z).log()+A(d)*(D/Z).log()+A(l)*(A(1100)/Z).log()
       for x,b,c,d,l in zip(base,full,below,['.8','6','5'],['.6','1','0'])]
    # a1-a2-3.2t+3.2u=0 and a3-a2+4t+2u=0
    j=(a[0]-a[1])/A('3.2')
    t=(a[1]-a[2]+2*j)/6
    u=t-j
    U=Z*u.exp()
    scale=Z*t.exp()
    x=[(v-b*t+A(l)*u)/(2*pi) for v,b,l in zip(a,full,['3.2','0','2'])]
    assert all(xx>5 and xx.overlaps(x[0]) for xx in x)
    assert U>30000 and U<scale and scale>M/1000 and scale<M
    report('S D=Q U mu x cost/R',S,D,U,scale,*x,k*D**2*S**2)
p,t,d,qv,a,c,e,w,g,h,x,y,z=Reals('p t d q a c e w g h x y z')
def test(name,res,*conds):
    s=Solver();s.add(*conds);v=s.check();assert v==res
    print(name,v)
base=[-4*x+16*y==p+12*d+96*qv+24*a+6*c-6*e+8*w+32*g+z,
      y>5,4*(y-x)>-1,0<=a,a<=t,0<=c,c<=t,0<=e,d<=t,0<=w,w<=h,0<=g,g<=h]
test('variable_threshold_product',unsat,*base,96*(qv+h)<=59-p-42*t-z)
test('uncontrolled_jump',sat,*base,p==-275,t==6,d==1,qv==1,h==1,z>0)
test('soft_lower',unsat,x>0,y>0,x*y>1649677,x*x*y*y<=1649677**2)
