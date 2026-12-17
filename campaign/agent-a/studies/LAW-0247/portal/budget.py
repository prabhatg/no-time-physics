"""Portal A local formula in normalized cold amplitude. Natural eV units."""
from pathlib import Path
from flint import arb, ctx
from scipy.optimize import brentq
import json

ctx.prec=192
p=json.loads(Path('point.json').read_text(),parse_float=arb,parse_int=arb)
alpha,B,g,T,M,m0,hc=(p[k] for k in ('alpha','B','g','T_GeV','M_eV','m0_meV','hc'))
pi=arb.pi()
T*=10**9
rho=g*pi**2*T**4/30
H=((1+alpha)*rho/(3*M**2)).sqrt()
hcold=(arb(10)**5/arb('3.0856775814913673e22')*arb('6.582119569e-16'))
target=p['omega_c_h2']*3*M**2*hcold**2/(2*pi**2/45*arb('3.91')*p["T0_eV"]**3)
dil=(1+alpha)**arb('.75')
s=4*rho/(3*T)*dil
mSudden=4*alpha*rho*1000/(12*M**2*s*target).sqrt()
def amp(m,b=B):
    x=pi*m/(1000*H*b)
    return mSudden/m*(x/x.sinh()).sqrt()
def cert(*values):
    for x in values:
        assert x.rel_accuracy_bits()>100
    print(' '.join(x.str(11,radius=False) for x in values))

A=amp(m0)
F=amp(m0,10*B)
share=1/F  # use the dominant independent pulse, no phase tuning
D=(1-share)*A
lo=(1-D)**2
hi=(1+D)**2
f=arb('.000019')*B*T/10**11*(g/100)**(arb(1)/6)
if __name__=='__main__':
    print('Arb target_eV H_eV sudden_meV primary_Hz dilution')
    cert(target,H,mSudden,f,dil)
    print('Arb um meV A min_incoming min_share_free_shape min_share_fast')
    for L in (arb(57),arb(54),hc/m0):
        m=hc/L
        a=amp(m)
        assert a<arb('.0002')
        cert(L,m,a,1-a,(1-a)/(mSudden/m-a),(1-a)/(amp(m,10*B)-a))
        for incoming in (0,.5):
            def test(b):return amp(m,arb(b))+incoming-1
            b=brentq(lambda b:float(test(b)),20,300)
            assert test(b-.00001)<0 and test(b+.00001)>0
            print('incoming B_required f_Hz',incoming,f'{b:.8f}',f'{float(f/B)*b:.9g}')
    assert lo>arb('.9999999') and hi<arb('1.0000001')
    assert A<arb(".000000016") and F<arb("20.882") and amp(hc/57)<arb(".000147")
    print('Arb F share yield_min yield_max')
    cert(F,share,lo,hi)
    print('Arb worst_case_share_window_1pct')
    cert((arb('.99').sqrt()+A)/(F+A),(arb('1.01').sqrt()-A)/(F-A))
    print('Arb half_amplitude_seed_max_yield_at_57um')
    cert((amp(hc/57)+arb('.5'))**2)
    print('Arb baryon_seed_ratio_min_no_wash W_max_double_seed')
    cert(dil,(2/dil).log())
    assert 1<dil<2
