from mpmath import mp
import z3 as z
mp.dps=55
a,b,c,d,e,g=z.Reals("a b c d e g")
def check(tag,*p,expect=z.unsat):
    sol=z.SolverFor("QF_NRA")
    sol.add(*p)
    out=sol.check()
    assert out==expect
    print(tag,out)
check("free second difference",a==4*b,15*c==-8*b,2*a+15*c!=0)
check("universal frequency ratio",a>0,b>0,g>0,g*a*b!=g*b*a)
check("echo count gate ambiguity",a+4*b==c+4*d,a!=c,expect=z.sat)
check("same gate with matched clock",a+4*b==c+4*d,b==d,a!=c)
check("loss-induced blind slope",g==0,e!=0,g*e==0,expect=z.sat)
def report(tag,*v):
    print(tag,*[mp.nstr(y,10) for y in v])
pi=mp.pi
mass=mp.mpf('.020')
eps=mp.mpf('2.0783568276e-29')
hbar=mp.mpf('6.582119569e-16')
c0=mp.mpf('299792458')
hc=hbar*c0
wave=mp.mpf('1.064e-6')
tc=2*pi*hbar/(mass*mp.mpf('1.e-6'))
photon=mp.mpf('6.62607015e-34')*c0/wave
N=tc/photon
report('frequency_Hz coherence_s photon_count',mass/(2*pi*hbar),tc,N)
for x in [mp.mpf('.01'),mp.mpf('.1'),mp.mpf(1),mp.mpf(2),pi]:
    travel=lambda a:mp.quad(lambda v:mp.cos(x*(a+v)),[-1,1])/2
    D=travel(0)
    Y=travel(2)+travel(-2)-2*D
    n=4*(mp.quad(lambda v:4*(1-v)**3*mp.cos(x*v),[0,1])-D)
    assert abs(n-4*(12/x**2-24*(1-mp.cos(x))/x**4-mp.sin(x)/x))<mp.mpf('1e-9')
    assert abs(Y+4*mp.sin(x)**3/x)<mp.mpf('1e-9')
    if x==pi:
        assert abs(Y)<mp.mpf('1e-40') and abs(n)>1
        Y=mp.mpf(0)
    if x<mp.mpf('.02'):assert abs((Y/n)/(-7.5)-1)<mp.mpf('.01')
    if x==1:
        disp=abs(Y)*eps*x*hc/mass
        count=mp.mpf('3.332911873e-10')*2*pi/3*(x/mass)**4
        phase=4*pi*disp/wave
        # N photons total for averaging three independent phase means in proportion 1:2:1
        shot=2/mp.sqrt(N)
        report('phase_rad idealshot gap disp_m material_comparator',phase,shot,shot/phase,disp,mp.mpf('1e-16')/disp)
        report('flatcount fractional_count SNR',count,n*eps,n*eps*mp.sqrt(count))
    report('x diff count ratio relative_error',x,Y,n,Y/n,abs(Y/n/(-mp.mpf('7.5'))-1))
for target in ['1e8','1e10']:
    report('C retention',mp.mpf(target),mp.mpf(target)/mp.mpf('7.800516429e121'))
