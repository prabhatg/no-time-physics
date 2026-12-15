"""Exact fixed-background, face-averaged scalar spectrum in coarse units."""
import numpy as np
from fractions import Fraction as F
from math import acosh,sinh,sqrt
m=.1;h=.25;K=6*h
Lambda=81*(1+F(1,150))
c=F(1,3)
# r_k = spatial k-subset coefficient. s_k includes temporal axis as well.
models={
 'flat':((1,1,1,1),(1,1,1,1)),
 'tetra':((1,1,c*c,c**4),(1,c*c,c**4,c**4)),
 'pi':((1,1,0,0),(1,0,0,0)),
 'plus':((1,1,c*c,c*c*(1+2*c)/3),)*2,
 'minus':((1,1,c*c,c*c*(1-2*c)/3),)*2}
def poly(r,x,y,z):
    return 1+2*(x+y+z)*float(r[1])+4*(x*y+y*z+z*x)*float(r[2])+8*x*y*z*float(r[3])
def values(r):
    return F(1)+6*r[1]+12*r[2]+8*r[3],2*r[1]+8*r[2]+8*r[3]
def exact(tag):
    B,Bx=values(models[tag][0]);C,Cx=values(models[tag][1])
    u=(Lambda-B)/C
    return B,Bx,C,Cx,u-1,(Bx+u*Cx)/(2*C)
def mode(tag,p):
    y=np.cos(p/2)**2
    r,s=models[tag]
    B=poly(r,*y);C=poly(s,*y)
    E=np.arccosh((float(Lambda)-B)/C-1)
    Z=81/(K*C*np.sinh(E))
    return E,Z
if __name__=='__main__':
    from flint import arb,ctx
    ctx.prec=180
    def q(x):return arb(x.numerator)/x.denominator
    for tag in models:
        B,Bx,C,Cx,t,D=exact(tag)
        M=q(t).acosh()
        speed=(M/M.sinh()*q(D)).sqrt()
        print(tag,'B Bx C Cx coshE D gradient2',B,Bx,C,Cx,t,D,(Bx+2*Cx)/(2*C))
        print('M',M,'speed',speed,'inertial mass',M/speed**2)
        if tag=='flat':assert speed>1 and speed<q(F(10001,10000))
        if tag=='tetra':assert q(F(758,1000))<speed<q(F(759,1000))
        if tag=='pi':assert q(F(26,100))<speed<q(F(27,100))
        if tag=='plus':high=speed
        if tag=='minus':assert high>q(F(101,100))*speed
