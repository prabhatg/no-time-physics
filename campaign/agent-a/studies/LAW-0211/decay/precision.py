from flint import arb as A,ctx
ctx.prec=256
def log(tag,*v):
    print(tag,*[a.str(12) for a in v])
pi=A.pi()
alpha=1/A('137.036')
a=alpha/pi
m=A('510998.95069')
h=A('6.582119569e-16')
base=m*alpha**5/(2*h*10**6)
ortho=2*m*(pi**2-9)*alpha**6/(9*pi*h*10**6)
meas=A('7990.9')
sigma=A('1.7')
resp=A('.447461218788420 +/- 1e-15')
first=A('.447359402035010 +/- 1e-15')
electron=A('.44734402655 +/- 4e-12')
log('para base, error ppm',base,sigma/meas*10**6)
for name,x in [('full',resp),('electron',electron),('other-first',first-electron),('resum',resp-first)]:
    z=x*a*a
    log(name+' ppm rate fraction-of-error',z*10**6,base*z,base*z/sigma)
assert resp*a*a*base<sigma/87
Ao=A('-10.2866148086282622401 +/- 1e-19')
for c in [0,1,10]:
    d=c/(10*(pi*pi-9))
    W=1+a*(Ao+d)
    log('c='+str(c)+' dA delta dEqual dNormalizedEqual width residual',d,a*d,
          a*2*c*(A(2)/3)**6,a*c*(2*(A(2)/3)**6-1/(10*(pi*pi-9))),W*ortho,W*ortho/A('7.0401')-1)
    assert abs(W*ortho/A('7.0401')-1)<A('.01')
