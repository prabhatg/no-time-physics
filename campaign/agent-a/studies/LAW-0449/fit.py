"""Separate likelihoods for published clock summaries. No raw trials."""
import math as m, csv
from scipy.integrate import quad
from scipy.special import ndtr, ndtri, i0e
from scipy.constants import physical_constants as constants
import numpy as np
mp,mn,me=[constants[x+' mass in u'][0] for x in ('proton','neutron','electron')]
U=constants['atomic mass constant energy equivalent in MeV'][0]*1e6
h=constants['Planck constant in eV/Hz'][0]
hb=h/(2*m.pi)
def systems():
    with open('observations.csv') as f:
        for row in list(csv.reader(f))[1:]:
            Z,N,q,M,nu,legs,y,s=map(float,row[1:])
            E=(M-q*me)*U  # omit eV ionization correction
            B=(Z*mp+N*mn+(Z-q)*me)*U-E
            r=B/hb
            u=h*nu/E
            gamma=2*r*m.sin(u/2)**2
            assert abs(gamma/(B*(h*nu)**2/(2*hb*E**2))-1)<1e-12
            yield row[0],E,B,nu,u,gamma,legs,y,s
def evidence(y,s,g,b,width):
    # log background rate. Check with independent CDF substitution below.
    L=lambda r:m.exp(-.5*((1/(r+g)-y)/s)**2)
    I=lambda v:L(m.exp(v))*m.exp(v-m.exp(v)/b)/b
    ans=quad(I,-width,10,points=[-6,-4,-3,-2,-1,0,2,4],epsabs=1e-110,epsrel=2e-10,limit=400)[0]
    alt=quad(lambda p:L(-b*m.log1p(-p)),0,1,epsabs=1e-110,epsrel=1e-9,limit=400,
             points=[1-m.exp(-1/(y*b))])[0]
    assert abs(ans/alt-1)<1e-7
    return ans
def raw(y,s,cmax,g,t):
    # gaussian and Rice noise on a fitted contrast, uniform amplitude prior
    x=cmax*m.exp(-g*t)
    G=lambda u:m.exp(-.5*((y-u)/s)**2)
    R=lambda u:G(u)*i0e(y*u/(s*s))
    return [quad(lambda a:L(a*x),0,1,epsabs=1e-14)[0] for L in (G,R)]
if __name__=='__main__':
    print('mp mn me U h',mp,mn,me,U,h)
    for name,E,B,nu,u,g,L,y,s in systems():
        rate=L*g
        print(name,'E B eV %.9g %.9g fraction %.7g phase %.7g'%(E,B,B/E,u))
        print('gamma %.9g time_per_atom_s %.9g signal_ceiling_s %.9g rms_s_at_1s %.8g'%(g,1/g,1/rate,m.sqrt(hb*B)/E))
        print('fixed_count_rate %.8g mean_shift_Hz %.8g'%(B/(2*hb)*m.log1p(((1-B/E)*nu*h/B)**2),-B/h*u**3/6))
        print('best duration z %.7f logL_ratio %.8f'%((y-1/rate)/s,-.5*((y-1/rate)/s)**2))
        low=y-ndtri(.95)*s
        if low>0:
            limit=1/(rate*low)
            print('95%% intensity upper %.8g equivalent_suppressed_share %.9f'%(limit,1-limit))
        for b in (.1,1,10):
            null,model=[evidence(y,s,k,b,50) for k in (0,rate)]
            print('b %.1f Z0 %.8g Z1 %.8g lnBF01 %.8g BF01 %.7g'%(b,null,model,m.log(null/model),null/model))
        if name=='Al27':
            for yy,ss in [(.275,.075),(.26,.09)]:
                bf=np.divide(raw(yy,ss,.5,0,8),raw(yy,ss,.5,rate,8))
                amp=yy-ndtri(.95)*ss
                print('Fig3 approximate y sd %.3f %.3f BF01_G %.7g BF01_Rice %.7g intensity95_G %.7g'%(yy,ss,*bf,-m.log(amp/.5)/(8*rate)))
        if name=='Sr87':
            print('Ramsey visibility %.7g echo rivals %.7g %.7g'%(m.exp(-1),m.exp(-1),m.exp(-(3-2*m.sqrt(2)))))
            print('max effective step length at fixed rate (m) %.7g'%(hb*299792458/E*m.sqrt(limit)))
    print('MICROSCOPE null z %.6g identical signals lnBF 0'%(1.5/m.hypot(2.3,1.5)))
