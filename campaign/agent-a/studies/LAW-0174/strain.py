from math import pi,exp
from scipy.special import roots_legendre,iv
from scipy.optimize import brentq
import numpy as np
def fraction(a,k,fixed,n):
    X,W=roots_legendre(n)
    # Integral of exp(±a cos(ku)) over the interval [u,v].
    def I(u,v,sign):
        r=iv(0,a)
        for j in range(1,9):
            r=r+2*iv(j,a)*sign**j*np.cos(j*k*(v+u)/2)*np.sinc(j*k*(v-u)/(2*pi))
        return (v-u)*r
    def K(u,s):
        return 1/I(-1,u,s)+1/I(u,1,s)
    V=pi*(W@(1/np.sqrt(K(X,-1)*K(X,1))))
    b=.4*exp(-a/2) if fixed else .4
    start=brentq(lambda t:I(0,t,-1)-b*b,0,1)
    u=start+(1+X)*(1-start)/2
    A=I(0,u,-1)
    C=I(u,1,-1)
    L=1/A+1/C
    Y=1/I(0,u,1)+1/I(u,1,1)
    # complete square g=H-L(x+shift)^2, nonnegative x
    H=1-b*b/(A+C)
    shift=b/(A*L)
    # integral from arcsin(shift sqrt(L/H)) to pi/2 of cos^4(t)
    y=np.arccos(np.clip(shift*np.sqrt(L/H),0,1))
    J=(3*y/8-np.sin(2*y)/4+np.sin(4*y)/32)
    F=8/3*(1-start)/2*(W@(H**2*J/np.sqrt(L*Y)))/V
    return F,V
def flat(d): return (1-d)**4*(1+2*d)/8
def decode(a,k,fixed,n):
    f,V=fraction(a,k,fixed,n)
    return np.log(brentq(lambda t:flat(t)-f,0,1,xtol=1e-14))
print("F0 and V0")
f,V=fraction(0,pi,False,128)
print('%.11f %.11f'%(f,V))
assert abs(f-flat(.4))<1e-10 and abs(V-2*pi/3)<1e-10
print("k/pi, comoving gain, fixed length gain, ln ratio for .01 comoving, fixed, max resolution delta")
for k in (0,pi/8,pi/2,pi,2*pi,4*pi):
    def ratio(a,fixed,n):
        return decode(a,k,fixed,n)-decode(-a,k,fixed,n)
    def results(n):
        return np.array([ratio(a,fixed,n)/(a if a<.001 else 1) for a in (1.e-5,.01) for fixed in (False,True)])
    u,v=results(64),results(128)
    e=max(abs(u-v))
    print('%.3f'%(k/pi),*('%.10f'%z for z in v),'%.2g'%e)
    assert e<1.e-5 and abs(v[0]-v[1]-1)<1e-5
    if not k: assert abs(v[0]-1)<1.e-5 and abs(v[1])<1.e-5
gain=2*np.sqrt(2*f*(1-f))/(.4*(1-.4)**3*(1+5*.4)/2)
# f' magnitude=(1-d)^3(1+5d)/4
print('independent counts SD coefficient, at N=1309, N per arm for .01 at 3 SD at DC')
print('%.9g %.9g %.9g'%(gain,gain/np.sqrt(1309),(3*gain/.01)**2))
# Post-score: correlated counts use the same events. Flat common overlap by octants.
def overlap(n):
    z,w=roots_legendre(n)
    b=.4
    u=(b*b+(1-b*b)*(z+1)/2)[:,None]
    t=(z+1)*pi/8
    D=1-b*b/u
    L=1/u+1/(1-u)
    a=b*np.cos(t)/u
    R=D/(np.sqrt(a*a+L*D)+a)
    return 8*(1-b*b)/2*pi/8*(w@(D*R**2/2-2*a*R**3/3-L*R**4/4)@w)/V
f12=overlap(192)
assert abs(overlap(96)-f12)<1.e-9 and f*f<f12<f
shared=gain*np.sqrt((f-f12)/(f*(1-f)))
print("shared overlap, SD coefficient, SD at 1309, common N 3SD at .01 DC")
print('%.11f %.10f %.10f %.9f'%(f12,shared,shared/np.sqrt(1309),(3*shared/.01)**2))
def response(k,n):
    return (decode(1e-5,k,False,n)-decode(-1e-5,k,False,n))*1e5
print("one response zero k/pi at two resolutions")
for n in [64,128]:
    print('%.9f'%(brentq(lambda k:response(k,n),pi,2*pi)/pi))
