"""Templates at vw -> 1, Eq. (7)-(15),(20),(23)-(26) of 1512.06239."""
import numpy as np
from scipy.integrate import simpson
from math import pi,sqrt
from pathlib import Path
import json
p=json.loads(Path("point.json").read_text())
a,B,g,T=[p[k] for k in ("alpha","B","g","T_GeV")]
ainf=.0049*p["phi_T"]**2
z=T/100*(g/100)**(1/6)
fw=1.65e-5*B*.62/2.7*z
fs=1.9e-5*B*z

def noise(f):
    # Robson, Cornish and Liu Eqs. (10)-(14)
    L=2.5e9
    x=2*pi*f*L/299792458
    P=(1.5e-11)**2*(1+(.002/f)**4)
    A=(3e-15)**2*(1+(.0004/f)**2)*(1+(f/.008)**4)
    Sn=10/(3*L**2)*(P+2*(1+np.cos(x)**2)*A/(2*pi*f)**4)*(1+.6*x**2)
    Sc=9e-45*f**(-7/3)*np.exp(-f**.138-221*f*np.sin(521*f))*(1+np.tanh(1680*(.00113-f)))
    return 2*pi**2/3*f**3*(Sn+Sc)/(1e5/3.0856775814913673e22)**2

for name,c in (("runaway",ainf),("terminal",a)):
    print(name)
    K=c**2/(.73+.083*sqrt(c)+c)/(1+a)
    Kw=(a-c)/(1+a)
    assert 0<K+Kw<a/(1+a)
    tau=(8*pi)**(1/3)/B/sqrt(.75*K)
    W=1.67e-5/B**2*Kw**2*(100/g)**(1/3)*.11/1.42
    S=2.65e-6/B*K**2*(100/g)**(1/3)
    def template(f,weight):
        x,y=f/fw,f/fs
        return W*3.8*x**2.8/(1+2.8*x**3.8)+S*weight*y**3*(7/(4+3*y*y))**3.5
    print("alpha_eff Kfluid Kwall Htau",*(f"{v:.8g}" for v in (c,K,Kw,tau)))
    print("env_Hz h2Omega_env sound_Hz long_h2Omega_sound",*(f"{v:.8g}" for v in (fw,W,fs,S)))
    for weight in (1,1-1/sqrt(1+2*tau)):
        def score(n):
            f=np.geomspace(.0001,.1,n)
            sig=template(f,weight)
            return sqrt(4*31557600*simpson((sig/noise(f))**2,x=f))
        sc=score(16001)
        assert abs(score(8001)/sc-1)<1e-3
        print("weight h2Omega(fs) noise(fs) proxy factor_for_10",*(f"{v:.8g}" for v in (weight,template(fs,weight),noise(fs),sc,10/sc)))
