from flint import arb as A,ctx
ctx.prec=200
pi=A.pi()
c=4/A(6).sqrt()
def i0(u):return u.bessel_i(0)
def i1(u):return u.bessel_i(1)
slope=(1-c.cos())/(2*pi)
print("angular flux slope, visibility loss slope, response ratio")
print((1/(2*pi)).str(14),slope.str(14),(c.sin()/c).str(14))
print("mean phase slope at b=.5, averaged phase slope")
print((-c*i1(A(1)/2)/4).str(14),(-c.sin()*i1(A(1)/2)/4).str(14))
for i in range(13):
    e=1/A(2)**i
    a=e/2
    flip=i0(a)*a.tanh().asin()/pi
    loss=flip*(1-c.cos())
    print(i,flip.str(11),loss.str(11),(loss/e).str(11))
    assert flip>0 and loss<1
assert abs(loss/e-slope)<A('1e-8')
# Independent direct integration of azimuthal radial difference.
import mpmath as m
m.mp.dps=45
for i in [0,5,12]:
    e=m.mpf(2)**(-i)
    x=e/2
    def rad(t,b):
        Ix=m.quad(lambda u:m.exp(-2*b*m.sin(m.pi*u)**2),[0,1])
        Iy=m.exp(2*b)*Ix
        return 1/(m.cos(t)**2/Ix+m.sin(t)**2/Iy)
    a,b=rad(0,x),rad(0,-x)
    def r(t,A,B): return 1/(m.cos(t)**2/A+m.sin(t)**2/B)
    q=m.quad(lambda t:r(t,b,a)-r(t,a,b),[0,m.pi/4])/m.pi
    assert abs(q-m.besseli(0,x)*m.asin(m.tanh(x))/m.pi)<m.mpf('1e-37')
    print('quadrature',i,m.nstr(q,14))
