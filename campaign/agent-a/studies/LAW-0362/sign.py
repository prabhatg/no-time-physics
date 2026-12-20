"""Field count, signed moments, and local-curvature continuation audit."""
from flint import arb as R,ctx
import numpy as np
from scipy.special import roots_legendre,kv
ctx.prec=144
ml,mh=R('6.830807869'),R('6.831372182')
def interval(l,h):
    k=10**7
    a=int((k*l).lower().floor().unique_fmpz()); b=int((k*h).upper().ceil().unique_fmpz())
    return f'[{a/k:.7f},{b/k:.7f}]'
pl=(R('.561276235')/R('.088574823')).log()**2/9+(R('1.436724736')/R('.561280024')).log()**2/R('.9')
assert pl>R('1.35')
print('P2 lower',interval(pl,pl))
a=4/R(6).sqrt()
m2=4*a*R(2).log()
for name,S,W,B in [('SM',4,45,12),('SM+3',4,48,12),('MSSM',98,61,12)]:
    C=-2*S+W-4*B
    assert C<0
    print(name,'C',C,'g_BD',interval(12*R.pi()/(ml*C),12*R.pi()/(mh*C)),'g_R2',interval(12*R.pi()/(m2*C),12*R.pi()/(m2*C)))
    upper=-S*3*pl/4+(W-4*B)*(mh if W>=4*B else ml)
    assert upper<0
    print('alternative upper net heat weight',interval(upper,upper))
for P in (52,40):
    lam=R(P)/48
    M=P*lam.log()
    print('P, b_v/b_s, signed moment at unit b_s',P,interval(lam,lam),interval(M,M))
# Compare a direct curvature vertex integration against its by-parts reduction.
for n in [280,560]:
    u,w=roots_legendre(n)
    z=np.exp(21*u)
    y=np.exp(-10+16*u)
    h=np.pi/12*y*y*np.exp(-np.pi*y*y/24)*16*w
    t=z[:,None]*y; x=np.sqrt(t)
    k=t/2*kv(2,x)
    g=(1-k)@h
    d=(t*x/4*kv(1,x))@h
    dd=-(t*t/8*kv(0,x))@h
    ddd=(t*t*x/16*kv(1,x))@h
    p=d/g; W=21*w*z
    p2,p3=[W@p**i for i in (2,3)]
    direct=W@(p-6*(d/2+dd/4+ddd/36)/g)
    byparts=-.75*p2-p3/6
    assert abs(direct-byparts)<2e-6
    print('n, P2, P3, direct, reduced',n,*(f'{v:.8f}' for v in [p2,p3,direct,byparts]))
