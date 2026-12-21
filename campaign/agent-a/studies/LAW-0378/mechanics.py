"""One-sided force spectra S_F=2D. Exact nominal decimal inputs, Arb enclosures."""
from flint import arb as R,ctx
ctx.prec=192
pi=R.pi()
h=R("6.62607015e-34")/(2*pi)
G=R("6.67430e-11")
k=R("1.380649e-23")
m0=R("1.66053906892e-27")
r=R("1e-7")
def out(k,*a):
    print(k,*[v.str(12) for v in a])
def kick(m):return h*h*m/(2*r*r*m0)
def box(rho,x,y,z):
    def f(t):return (-t*t).exp()+pi.sqrt()*t*t.erf()-1
    return h*h*32*r**4*rho*rho/m0**2*(1-(-(z/(2*r))**2).exp())*f(x/(2*r))*f(y/(2*r))
M=R('1.928')
b=R('.046')
rho=R('19881')
a=R('4e-10')
cube=box(rho,b,b,b)
out('cube D/lambda D/eta',cube,kick(M))
for acc in ['5.2','1.74','1.84']:
    A=R(acc)*R('1e-15')
    D=M**2*A*A/4
    out('LPF '+acc+' Dmax lambda eta R_lattice_m',D,D/cube,D/kick(M),(h*G*a**3*M*rho/(6*pi.sqrt()*D))**(R(1)/3))
R0=R('2.25e-6')
rho0=R('7430')
rho1=R('2330')
x,y,z=R('23.6e-6'),R('5e-6'),R('1e-7')
S=4*pi*R0**3*rho0/3
C=rho1*x*y*z
m=S+C
omega=2*pi*3084
Dmax=2*k*R('.0025')*m*omega/38000
F=h*h*(4*pi)**2*r*r*R0*R0*rho0*rho0/(3*m0**2)
t=r*r/(R0*R0)
Ds=F*(1-2*t+(-1/t).exp()*(1+2*t))
Dc=box(rho1,x,y,z)
low=(Ds.sqrt()-Dc.sqrt())**2
high=(Ds.sqrt()+Dc.sqrt())**2
out('cant m Dmax D/eta sphere/lambda beam/lambda',m,Dmax,kick(m),Ds,Dc)
out('cant eta lambda_at_high lambda_at_low',Dmax/kick(m),Dmax/high,Dmax/low)
# Gaussian DP force kernel. Differential LPF weights (+1,-1); scalar bending mode.
s=R('1e-10')
d=R('1e-10')
def packing(name,mass,N,maxD,mu_min):
    assert 2**N*d>R('1' if name=='LPF' else '.001')
    err=250*N*G*h*mass*250*m0/d**3
    def self(Rcut,mu):
        return h*G*mass*mu*m0/(6*pi.sqrt()*Rcut**3)
    cap=self(s,250)+err
    out(name+' DP maxD cross upper_at_100pm max_fraction',maxD,err,cap,cap/maxD)
    assert cap<maxD
    for u in (1,mu_min):
        bound=(self(R(1),u)/(maxD+err))**(R(1)/3)
        out(name+' DP min amu, necessary R_m',R(u),bound)
packing('LPF',2*M,34,2*M*M*R('1.84e-15')**2/4,180)
packing('cant',m,24,Dmax,8)
out('LPF 100nm amplitude ASD fm per sqrt Hz CSL independent',*[(4*D*R('1e-16')/M**2).sqrt()*R('1e15') for D in (cube,kick(M))])
out('cant delta T K CSL lower upper independent',*[D*R('1e-16')/Dmax*R('.0025') for D in (low,high,kick(m))])
# Transfer a given fraction of the LPF limit to the cantilever without refitting.
DL=M*M*R('1.84e-15')**2/4
el=DL/kick(M)
ll=DL/cube
out('cant delta T K if LPF allowance saturated CSL lower upper independent',*[D*R('.0025')/Dmax for D in (low*ll,high*ll,kick(m)*el)])
assert low*ll>kick(m)*el and high*ll<Dmax
assert ll<R('4e-9') and el<R('.005')
