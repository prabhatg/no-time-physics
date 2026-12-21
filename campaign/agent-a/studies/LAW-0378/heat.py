"""Cold-source transfer. SI inputs are fixed benchmark decimals, not metrological intervals."""
from flint import arb as R,ctx
from pathlib import Path
ctx.prec=192
def out(*a): print(*(v.str(11) if isinstance(v,R) else v for v in a))
pi=R.pi()
hb=R("6.62607015e-34")/(2*pi)
c=R(299792458)
G=R("6.67430e-11")
m=R("1.6605390666e-27")
H=R(70000)/R("3.0856775814913673e22")
Om,Or=R(".30"),R(".00009")
Ol=1-Om-Or
def base(x):return Om*x**3+Or*x**4+Ol
def integral(z,n=8192):
    # t=x^2/E(x) increases. Integrate on a linear partition in x.
    dx=z/n
    def f(x):return 1/(Or+Om/x+Ol/x**4).sqrt()
    total=sum(f(1+dx*i) for i in range(1,n))
    return ((total+f(R(1)))*dx).union((total+f(1+z))*dx)
out("H, reference Lambda in m^-2",H,3*H**2*Ol/c**2)
out("Planck flat estimate central, conservative input box",3*(H*R("67.4")/70)**2*R(".685")/c**2,
    3*(H*R("66.9")/70)**2*R(".678")/c**2,3*(H*R("67.9")/70)**2*R(".692")/c**2)
cs=3*hb**2/(4*m*m*R("1e-7")**2)
dp=G*hb/(4*pi.sqrt())
sources={'CSL':cs*R('1e-16'),'DP':dp/R('1e-10')**3,'kick':cs*R('1e-16'),
         'CSL_Xe95':cs*R('3.7e-17'),'DP_Xe95':dp/R('4.5e-10')**3,
         'kick_Ge_rigid76_scenario':cs*R('4e-13')}
for key,P in sources.items():
    out('specific power W/kg, xi s^-1',key,P,P/c**2)
for onset in ('1100','1e9','7e11'):
    z=R(onset)
    I=integral(z)
    assert I.overlaps(integral(z,4096))
    out('onset, integral, radiation upper',onset,I,z/Or.sqrt())
    for name,p in sources.items():
        D=-p/c**2/H*I
        out('deltaOmega: baryons, dark only same specific power, both, both/target',name,D/20,D/4,D*Om,D*Om/Ol)
        if onset!='7e11' and name in ('CSL','DP','kick'): assert abs(D*Om)<R('.001')
    for f in (R('.05'),Om):
        xi=Ol*H/(f*I)
        out('magnitude target only, fraction, xi, lambda or eta, DP R',f,xi,xi*c**2/cs,(dp/(xi*c**2)).root(3))
    if onset=='7e11':out('JPS comparison deltaOmega/Ol',-R('4.3e-31')*I/20/H/Ol)
# At most 4e-13 /s equivalent kicks over all nonrelativistic matter.
# Background closure with energy given to a radiation-like component at fixed present Or.
Kmax=cs*R('4e-13')*Om/(c**2*H)
eps=2*Kmax/(R('2.5')*Om.sqrt()*Or)
out('K ceiling, bootstrap relative E-squared error',Kmax,eps)
assert eps<R('1e-7') and Kmax<R('2.1e-13')
for l in Path('bao.dat').read_text().splitlines():
    if not l or l.startswith('#'):continue
    z,_,_,D,e,_=map(R,l.split())
    Y=base(1+z)
    dlo=R("29.5")/Y.sqrt()
    dhi=dlo/(1-eps).sqrt()
    out('offset restored: z, radial min-max, max change, pass margin left and right',
        z,dlo,dhi,dhi-dlo,dlo-D+3*e,D+3*e-dhi)
    assert D-3*e<dlo and dhi<D+3*e
# Spatially clumped source. At fixed proper heating rate per mass the current
# integrated along paths at distinct densities is incompatible with zero spatial component.
for name,p in sources.items():
    scale=R('1000')*p*R('86400')
    out('water-like density minus vacuum after day: loop magnitude J/m^3',name,scale)
