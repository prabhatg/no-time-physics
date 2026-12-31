"""Dimensionless Sun-frame c. See clocks.md for species and momentum assumptions."""
from math import sqrt,sin,cos,erfc,comb,pi
from statistics import NormalDist
from itertools import product
N=NormalDist()
EP=1.22089e19
e,n,p=.000510999,.939565,.938272
se,sn,sp=[sin(x/EP) for x in [e,n,p]]
print('rest shear e n p',*[format(t,'.8g') for t in (se,sn,sp)])
# order minus, xy, xz, yz. Single symmetric entries. Delta H = -p.c.p/m.
def check(label,x,u,scale,q,cols=4):
    x=[v*scale for v in x]
    u=[v*scale for v in u]
    z=N.inv_cdf(1-.025/(2*cols))
    # norm of (minus,2xy,2xz,2yz) >= abs(shear)/2, via |czz| <= abs(shear)/2
    mx=sqrt(sum((fac*(abs(y)+z*dy))**2 for y,dy,fac in zip(x,u,[1,2,2,2])))
    print(label,'threshold %.5f'%z)
    print('null z',*[format(a/b,'.4f') for a,b in zip(x,u)])
    print('aligned S z %.7g logL(0/S) %.7g 90pct minimum XY %.7g'%(
        (x[1]+q/2)/u[1],((x[1]+q/2)**2-x[1]**2)/(2*u[1]**2),u[1]*(z+N.inv_cdf(.9))))
    print('all orientation shear cap %.7g ratio %.7g'%(2*mx,abs(q)/(2*mx)))
    return 2*mx
check('Sanner',[9,-6.9,13,17],[16,8,13,13],1e-21,se,8)
check('Dreissen',[-5.2,4.4,-5,6.3],[7.8,3.9,9.3,8.9],1e-21,se,8)
# Original coefficients cZ, cY and cX are sums of two equal components.
x=[1.4,-.6,-1.4,2.4]
u=[1.7,.7,1.7,2.2]
cap=check('Smiciklas original',x,u,1e-29,sn)
# Map M_p c_p + M_n c_n to original scale M0=-4, from Eq. (3) and paragraph on p.3.
for mp,mn in [(0,5),(3,5),(2.7,7),(2.8,4.2),(2,3)]:
    q=(mn*sn+mp*sp)/(-4)
    print(mp,mn,'effective shear %.7g ratio %.7g'%(q,abs(q)/cap))
print('proton cancellation multiplier',-5/3)
# Symmetric conditional repair with mean of rest rotations of both signs.
for m in [e,n]:
    loss=2*sin(m/(2*EP))**2
    print('balanced direction amplitude loss %.7g predicted contrast %.7g'%(loss,loss*(2-loss)))
z=-1.5/sqrt(2.3**2+1.5**2)
print('Ti Pt z %.6g two sided tail %.6g'%(z,erfc(abs(z)/sqrt(2))))
# Independent control
def tail(p,lo,hi):
    return sum(comb(59,j)*p**j*(1-p)**(59-j) for j in range(lo,hi+1))
print('0502 exact errors %.8g %.8g'%(tail(.524990,43,59),tail(.899500,0,42)))
# Identical transfer versus oblique rival, no postselection. Require at least 2 failures.
for count in range(2,100):
    def power(f):return 1-(1-f)**count-count*f*(1-f)**(count-1)
    if power(1-.772812970)>=.9:
        print('oblique N',count,'false %.7g power %.7g'%(power(.005),power(1-.772812970)))
        break
