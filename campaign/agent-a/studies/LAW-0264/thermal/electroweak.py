"""Post hoc opacity stress. Universal one-vector kinematics for a Dirac carrier."""
import heat
from opacity import gs,Q,coeff
from math import exp
ratio=(1.5*.65**2+.5*.36**2)/(4*gs)
print('real L phase coefficient per winding squared %.10g'%ratio)
for winding in (1,2):
    for stress in ([1.] if winding==1 else [.1,1.,10.]):
        def ew(z,mode,scale):
            return coeff(z,mode,scale)+stress*ratio*winding**2*Q(z*1100/45000)
        heat.coeff=ew
        print('winding stress',winding,stress)
        for fine in ([0,1] if stress==1 else [0]):
            d,s=heat.run('DDQLN',mc=45000,Nmass=10000,Zmass=10000000,h=winding,fine=fine)
            print('dilution %.9g'%exp(3*s))
            if fine:assert abs(d-d0)+abs(s-s0)<1.e-5
            d0,s0=d,s
