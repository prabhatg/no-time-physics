"""Additional checks of calibration and branch conditions, independent of top data."""
from math import pi,log,exp,sqrt
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
import z3 as z
from predict import ref,run
from pt import solve
# sign/order challenges in the same truncated equations
def check(name,*tests):
    s=z.Solver()
    s.add(*tests)
    assert s.check()==z.unsat
    print(name,s.check())
X,T,B,f,g,p,a,r,w,k,l,u=z.Reals("X T B f g p a r w k l u")
check('SM coefficient',6*p==19+36*(z.Q(1,9)+2*z.Q(1,36)+z.Q(4,9)),6*p!=41)
check('dressing edge',X>0,41*X==6*g,54*T+18*B-17*X==12*f,18*T+54*B-5*X==12*f,
      z.Or(z.And(B>0,82*f<=g),z.And(B<=0,82*f>g)))
check('Yukawa positive eigenvalues',T>0,B>0,r<=0,r*r-9*(T+B)*r+72*T*B==0)
check('PT tadpole sign',g>0,p>0,a>=0,r>0,w>0,f==-g*p*(3*r+2*a*w),f>=0)
check('asymptotically free color no nonzero real root',g>0,X>0,-7*X==g)
check('constant clock units',k>0,l>0,u>0,(k*u)/(l*u)!=k/l)
check('finite coordinate test',X>0,3*(T-B)==X,u!=0,3*(T+u*X-B)==X)
check('charge denominator in flavor controls',X>0,X<1,3*(1-X)*p==1,3*(1-X)*(1-r)==2,p==r)
h=1/(16*pi*pi)
# Re-evaluate the three-loop transfer with alpha/pi, d/d ln mu and adaptive integration.
def ms(scale,end,n,alpha,m):
    def rhs(_,y):
        x=y[0]
        q=11/4-n/6+(102-38*n/3)/16*x+(2857/2-5033*n/18+325*n*n/54)/64*x*x
        d=1+(101/24-5*n/36)*x+(1249-(2216/27+160*1.202056903159594/3)*n-140*n*n/81)/64*x*x
        return -2*x*x*q,-2*x*y[1]*d
    v=solve_ivp(rhs,(0,log(end/scale)),[alpha/pi,m],method='DOP853',rtol=1e-12,atol=1e-14)
    assert v.success
    return v.y[0,-1]*pi,v.y[1,-1]
a,_=ms(91.1876,4.183,5,.118,1)
a,b=ms(4.183,173,5,a,4.183)
r=run(ref)[0]
gy,gw=ref[:2]
gs=sqrt(4*pi*a)
assert abs(gs-r[7])<2e-9 and abs(b*sqrt(2)/246.22-r[4])<1e-9
print('low-end check g3=%.8f mb173=%.8f'%(gs,b))
# Integrate five-coupling system on its calibrated surface and compare all UV data.
L=log(1e19/173)
X=1/(gy**-2-2*h*41/6*L)
fg=h*41/6*X
def slope(fy,above):
    def val(_,z):
        Y,W,S,t,b=z
        f=fg if above else 0
        c=fy if above else 0
        H=2.25*W**2+8*S**2
        return [Y*(41/6*h*Y**2-f),W*(-19/6*h*W**2-f),S*(-7*h*S**2-f),
                t*(h*(4.5*t*t+1.5*b*b-H-17/12*Y*Y)-c),
                b*(h*(4.5*b*b+1.5*t*t-H-5/12*Y*Y)-c)]
    return val
def shoot(B):
    start=1200
    def init(G,c):
        E=exp(-2*fg*start)
        return sqrt(E/(G**-2+2*c*h*L+c*h*(1-E)/fg))
    vals=[sqrt(X),init(gw,19/6),init(gs,7),sqrt(B+X/3),sqrt(B)]
    for above,ts in [(True,(start,0)),(False,(0,-L))]:
        sol=solve_ivp(slope(h*(6*B+X/12),above),ts,vals,rtol=1e-12,atol=1e-15,method='DOP853',max_step=5)
        assert sol.success
        vals=sol.y[:,-1]
    return vals
B=brentq(lambda B:shoot(B)[4]-b*sqrt(2)/246.22,1e-8,.0001,xtol=1e-17)
ir=shoot(B)
assert max(abs(ir-np.r_[gy,gw,gs,r[3:5]]))<1e-7
mt=brentq(lambda x:ms(173,x,6,a,ir[3]*246.22/sqrt(2))[1]-x,100,240)
x=ms(173,mt,6,a,1)[0]/pi
pole=mt*(1+x*(4/3+x*(8.23655+x*73.63725)))
print('adaptive yt173 %.8f mtbar %.7f pole %.6f'%(ir[3],mt,pole))
assert abs(pole-r[0])<2e-5
print('PT matter-Gaussian theta_gY=g2=g3,theta_t=b, formal gY173 and strong attenuation over one decade')
for m in [3,0]:
    for alpha in [0,1]:
        _,_,F,Y,_,_,G,_,_,_ = map(float,solve(m,alpha,4))
        print(m,alpha,'%.7g %.7g %.7g %.7g'%(F,Y,(1/G**2+2*h*41/6*L)**(-.5),10**(-F)))
print('EH linear color factor per decade %.7f'%(10**(-fg)))
print('running to higher scale at one loop, gY and precision needed to halve initial uncertainty')
for q in [1e3,1e4,1e6]:
    high=(gy**-2-2*h*41/6*log(q/173))**(-.5)
    print('%.0f %.7f %.7f'%(q,high,.00025*(high/gy)**3))
# Ancillary predictions, standard Planck late flat matter and an illustration at higher H0
for H in [67.4,73]:
    acc=299792458*H*1e3/3.08567758e22*sqrt(1-.315)/(2*pi)*1e10
    print('H0, acceleration, relative shortfall, relative excess, pull','%.3f %.6f %.4f %.4f %.4f'%(H,acc,1-acc/1.2,1.2/acc-1,(1.2-acc)/.24))
for a in [1/(3*(1-.022)),1-2/(3*(1-.022))]:
    print('flavor %.7f pull %.5f'%(a,(a-.3085)/.0073))
