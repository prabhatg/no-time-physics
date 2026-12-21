"""Conditional recoil comparison. Inputs in CODATA 2022 Tables I and XXV."""
from fractions import Fraction as F
from flint import arb, ctx
ctx.prec=180
def A(x):
    return arb(x.numerator)/x.denominator
def show(x):
    return x.str(12)
# common 10^-9 m^2/s unit cancels
hr,hc,mr,mc=map(F,('4.59135925890','3.0023694721','86.9091805291','132.9054519585'))
dr,dc,sr,sc=map(F,('0.00000000065','0.0000000012','0.0000000065','0.0000000086'))
rho=F('0.1032')
R=hc*mc/(hr*mr)
B=10**9
print('D3-D6 Cs/Rb mass-weighted ratio exact',R)
print('ratio minus 1 ppb',show(A((R-1)*B)))
print('inverse minus 1 ppb',show(A((1/R-1)*B)))
print('independent recoil relative, masses correlated, variance exact',
      (dr/hr)**2+(dc/hc)**2+(sr/mr)**2+(sc/mc)**2-2*rho*sr*sc/(mr*mc))
var=(dr/hr)**2+(dc/hc)**2+(sr/mr)**2+(sc/mc)**2-2*rho*sr*sc/(mr*mc)
for f in (F(1),F('2.5')):
    lo=(hc-f*dc)*(mc-f*sc)/((hr+f*dr)*(mr+f*sr))
    hi=(hc+f*dc)*(mc+f*sc)/((hr-f*dr)*(mr-f*sr))
    print('scale',f,'exact box ppb',B*(lo-1),B*(hi-1))
    print('outward box ppb',show(A(B*(lo-1))),show(A(B*(hi-1))))
    sigma=A(R*f)*A(var).sqrt()
    score=A(R-1)/sigma
    print('propagated sigma ppb',show(B*sigma),'conditional z',show(score))
    print('linearized Gaussian 1.96 sigma endpoints ppb',
          show((A(R-1)-arb('1.96')*sigma)*B),show((A(R-1)+arb('1.96')*sigma)*B))
    assert lo<R<hi
    assert (score>4 if f==1 else score<3)
assert F(3,2)<B*(R-1)<3
def curvature(x):
    i,k,p=x
    return k/(p*p)
cs=(F(1),R,F(1))
rb=(F(1),F(1),F(1))
for pair in ((cs,rb),((F(2),4*R,F(2)),(F(3),F(9),F(3))),((1,1/R,1/R),rb)):
    left,right=map(curvature,pair)
    assert left/right==R
    assert (left*(1/left))/(right*(1/right))==1
    print('same comparison',left/right==R,'same-curvature trap cancellation',left/left==right/right)
print('equal matter plus differential response',R*curvature(rb)/curvature(rb)==R)
