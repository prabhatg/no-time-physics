"""Higgs portal response, A. All energies in eV except displayed GeV and meV."""
import json
from pathlib import Path
from math import sqrt, pi, exp, floor
import numpy as np
import scipy.integrate as si
from scipy.optimize import brentq
from flint import arb,ctx

ctx.prec=192
cfg=Path("point.json").read_text()
p=json.loads(cfg)
def report(*vals):
    print(*(v if isinstance(v,str) else f"{v:.9g}" for v in vals))

def scales(d,P,q,am=1,bm=1):
    a,B,T=d["alpha"]*am,d["B"]*bm,d["T_GeV"]*10**9
    r=d["g"]*P**2*T**4/30
    M=d["M_eV"]
    H=((1+a)*r/(3*M**2))**q("0.5")
    H100=q("1e5")/q("3.0856775814913673e22")*q("6.582119569e-16")
    target=d["omega_c_h2"]*3*M**2*H100**2/(2*P**2/45*q("3.91")*d["T0_eV"]**3)
    s=4*r/(3*T)*(1+a)**q("0.75")
    return target,H,B*H,(4*a*r)**2/(12*M**2*s*target)

target,H,beta,K=scales(p,pi,float)
m0=p['m0_meV']
hc=p['hc']
report("target_eV H_eV beta_eV ref_um",target,H,beta,hc/m0)
def fraction(mev,kind=1,am=1,bm=1):
    _,_,b,k=scales(p,pi,float,am,bm)
    m=mev/1000
    x=pi*m/b
    y=2*x*exp(-x)/(1-exp(-2*x))
    return k/m**2*y**kind

def root(*args): return brentq(lambda m:fraction(m,*args)-1,.001,1e6)
fit=root()
for kind,am,bm in ((1,1,1),(2,1,1),(0,1,1),(1,.5,1),(1,2,1),(1,1,.5),(1,1,2)):
    r=root(kind,am,bm)
    report("profile alpha_scale beta_scale meV um fraction_at_ref",kind,am,bm,r,hc/r,fraction(m0,kind,am,bm))
assert fraction(fit,1,0)==0
report("m_over_H m_over_beta coherent_power_ratio",fit/1000/H,fit/1000/beta,1/fraction(fit,0))
# Independent numerical transform of the true volume conversion rate.
def basic(x):
    u=exp(x)
    return exp(x-u)
z=sum((1j**i)*si.quad(basic,-40,5,epsabs=2e-14,weight=w,wvar=fit/1000/beta,
                        limit=400,epsrel=2e-13)[0] for i,w in enumerate(("cos","sin")))
report("complex_ft real imag norm_sq",z.real,z.imag,abs(z)**2)
assert abs(abs(z)**2*fraction(fit,0)-1)<1e-6

# Strict signs at rational meV endpoints using only decimal inputs.
d=json.loads(cfg,parse_float=arb,parse_int=arb)
_,_,ab,ak=scales(d,arb.pi(),arb)
for i in (0,1):
    m=arb(floor(fit*10**5)+i)/10**8
    x=arb.pi()*m/ab
    ratio=ak/m**2*x/x.sinh()
    assert ratio>1 if i==0 else ratio<1
    print("Arb meV, um, fraction",*((t.str(12,radius=True)) for t in (m*1000,d['hc']/(1000*m),ratio)))

# FRW bag transfer. Normalize radiation to 1 at x=0 without heat injection.
# Solve the no-release radiation + constant vacuum background analytically back
# from x=0, then turn on the release kernel at x=-17.
a,B=p['alpha'],p['B']
def frw(mev,tol=2e-10,start=-17,end=5):
    nu=mev/1000/beta
    q=sqrt(a)
    arg=np.arcsinh(q)+2*q*start/B/sqrt(1+a)
    b2=np.sinh(arg)/q
    assert b2>0
    def dyn(x,state):
        R,y,v=state
        U=exp(-exp(x))
        E=sqrt((R+a*U)/(1+a))/B
        return (-4*E*R+a*exp(x)*U,v,nu**2*(U-y)-3*E*v)
    ans=si.solve_ivp(dyn,(start,end),(1/b2**2,1,0),method='DOP853',
                     rtol=tol,atol=tol*1e-4)
    assert ans.success
    R,y,v=ans.y[:,-1]
    # leading late-time comoving projection + Hubble damping correction
    h=sqrt(R/(1+a))/B
    return fraction(mev,0)*((1+a)/R)**.75*(y*y+((v+1.5*h*y)/nu)**2)
fm=brentq(lambda m:frw(m)-1,.85*fit,1.15*fit)
report("expanding_meV um",fm,hc/fm)
for tol,start,end in ((2e-10,-17,5),(2e-12,-17,5),(2e-12,-19,7)):
    val=frw(fm,tol,start,end)
    report("FRW tol start end fraction",tol,start,end,val)
    assert abs(val-1)<.001

dK=p["a2"]**3*p["v_GeV"]**4/(96*pi**2*p["mS_GeV"]**2*p["mh_GeV"]**2)
report("kappa_lambda factor",1+dK,(p["upper_kappa"]-1)/dK)
# Exploratory after screening. Duration required to reach a given force threshold.
for L in (57,54,hc/m0):
    ratio=brentq(lambda bm:fraction(hc/L,1,1,bm)-1,1,20)
    f=1.9e-5*B*ratio*p['T_GeV']/100*(p['g']/100)**(1/6)
    report("required_um beta_over_H sound_Hz",L,B*ratio,f)
