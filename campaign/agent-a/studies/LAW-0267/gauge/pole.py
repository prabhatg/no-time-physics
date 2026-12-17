from flint import arb as A,ctx
ctx.prec=180
M=A('2.435e18')
f=(M*A('.938272')).sqrt()
E=A('2992.8911105')
R=A('19817.319')
ms=A('9059.32')
m=A('.0755')**2/f
P=ms*m*M*f*A(6).sqrt()/8
C=(9*100000**4+12*30000**4+2*1100**4)/(16*A.pi()**2)
for coeff in [C,A(0)]:
    ratio=(-coeff+2*E+A(0,R))/P
    d=m*m*ms*ms*(1-ratio**2)
    t=m*m+ms*ms
    light=(2*d/(t+(t*t-4*d).sqrt())).sqrt()
    r=A('197.32698e-12')/light
    print('C ratio m_meV range_um',*[x.str(12) for x in (coeff,ratio,light*10**12,r)])
    assert r<A('54.03390')
    if not coeff.is_zero():u=r
print('delta_um sigma_for_three_sigma', (u-r).str(12),((u-r)/3).str(12))
for a in ('1.92','1.88','1.96'):
    print('g_gamma',a,((A(8)/3-A(a))/(2*A.pi()*A('137.036')*f)).str(10))
for x in ['.075','.076']:
    print('chi fourthroot paired range',x,(A('197.32698e-12')*f/A(x)**2).str(10))
