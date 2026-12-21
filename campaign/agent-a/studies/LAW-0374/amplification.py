import runpy,io
from contextlib import redirect_stdout
from flint import arb as R,ctx
with redirect_stdout(io.StringIO()):
    f=runpy.run_path('force.py')
ctx.prec=180
R6=2*R.pi()/(7*R('.02'))
I=R(16)/3+4*R(3).log()
x=R('.6')
excess=3*(1-x/x.tan())/x**2-1
assert 44<R6<46
print('R6',R6.str(12),'I',I.str(12),'F-1',excess.str(12))
for j,H in enumerate([R(0),R6]):
    L=(2+7*H)/9
    if j: assert 34<L<36
    S=abs(1-L)
    q={k:L+(1-L)*(f['slope'](f['t0'],k)*9-2)/7 for k in f['t0']}
    print('model',j,'L S qEarth',*(z.str(11) for z in [L,S,q['Earth']]))
    for a,b,endpoint in [('TiAlloy','PtAlloy',['7.508e-15','4.508e-15']),('Be','Ti',['3.228e-13','3.828e-13'])]:
        e=R(endpoint[j])
        A=2*q['Earth']*(q[a]-q[b])
        B=q['Earth']*(q[a]+q[b])
        D=e/(abs(A)-e*B)
        assert D>0 and (-1)**j*A<0
        print(a,b,'A B eta_1ppm dmax Cmax@F(.6) Cmax@1ppmExcess',*(z.str(11) for z in
              [A,B,A/(10**12+B),D.sqrt(),S*(I*D*excess).sqrt(),S*(I*D*R('1e-6')).sqrt()]))
        if a=='TiAlloy':assert (D<R('1e-12'))==bool(j)
