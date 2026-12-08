"""Two optical modes pay for the same mechanical and clock operation."""
import math
import numpy as np
from actuator import G,trial,kick,pulse

def optical(v=.6,M=8.,P=0.,J=32,f=8,total_color=1.5,gap=.04,n=1,N=1,area=1.,scale=1.,forecast=False):
    # A left-moving high-frequency photon is converted into a right-moving low one.
    assert total_color>abs(gap) and 0<=n<=N
    g=G*scale*math.sqrt(n*(N-n+1))
    return trial(v=v,M=M,P=P,J=J,f=f,field_dp=total_color,energy=gap,g=g,area=area,forecast=forecast)

def readout_mixture(records,weights):
    d=dict(records[0]);Y=sum(w*x['return_yield'] for w,x in zip(weights,records))
    for k in d:
        if k in ('reunion_error','error_A','error_B','negative_A','negative_B','x','y_quadrature','conditional_recoil'):
            d[k]=sum(w*x['return_yield']*x[k] for w,x in zip(weights,records))/Y if Y>1e-14 else (-1. if k not in ('x','y_quadrature') else 0.)
        elif k=='conditional_valid':d[k]=int(Y>1e-14)
        else:d[k]=sum(w*x[k] for w,x in zip(weights,records))
    return d

def experiment(i,c,forecast):
    if i=='G138':
        d=optical(total_color=c['color_sum'],gap=c['gap'],M=c['M'],forecast=forecast)
        return d['impulse'],d['return_yield']*kick(.6),d
    if i=='T75':
        d=optical(N=c['N'],n=c['n'],area=c['area'],forecast=forecast)
        classical=optical(N=1,n=1,area=c['area'],forecast=forecast)
        return d['return_yield'],classical['return_yield'],d
    if i=='G139':
        M=c['M'];q=kick(.6)-c['color_sum'];e=c['probe']
        d=optical(M=M,total_color=c['color_sum'],forecast=forecast)
        E=np.hypot(M,q)
        if forecast:r=e*(E-q)/(E+q+2*e)
        else:
            from scipy.optimize import brentq
            r=brentq(lambda r:np.hypot(M,q+e+r)+r-(E+e),0.,3*e+1.,xtol=1e-14)
        d.update(probe_in=e,probe_return=r,probe_recoil_gain=e-r,
                 probe_final_momentum=q+e+r,probe_energy_residual=E+e-np.hypot(M,q+e+r)-r)
        return r,e*M/(M+2*e),d
    if i=='T76':
        N=c['N'];j=np.arange(N+1)
        amp=np.sqrt([math.comb(N,int(a))/2**N for a in j]).astype(complex)
        if c['source']=='number':
            amp[:]=0; amp[(N+1)//2]=1.
        ds=[optical(n=int(n),N=N,area=c['area'],forecast=forecast) for n in j]
        d=readout_mixture(ds,abs(amp)**2)
        transfers=np.array([pulse(-.04,G*np.sqrt(n*(N-n+1)),c['area'],forecast) for n in j])
        # Analyze a route-matched bypass against the reflected arm. The spin analyzer
        # and impulse are identical across comparison arms in this optical-only test.
        if forecast:overlap=sum(amp[n-1].conjugate()*amp[n]*transfers[n] for n in range(1,N+1))
        else:
            moved=np.zeros_like(amp);moved[:-1]=amp[1:]*transfers[1:]
            overlap=np.vdot(amp,moved);assert abs(np.linalg.norm(moved)**2-d['return_yield'])<2e-10
        visibility=2*abs(overlap)/(1+d['return_yield'])
        d.update(optical_overlap_real=overlap.real,optical_overlap_imag=overlap.imag,
                 bypass_weight=1.,fringe_visibility=visibility)
        return visibility,0.,d
    phi,chi=c['flux'],c['basis']
    if forecast:scale=abs(np.cos(phi/2))
    else:
        # Products of two directed half-link phases, with a common endpoint rephasing.
        a=np.exp(1j*(chi+.3))*np.exp(-.3j)
        b=np.exp(1j*(chi-.4))*np.exp(1j*(.4+phi))
        scale=abs((a+b)/2)
    d=optical(scale=scale,area=c['area'],forecast=forecast)
    rival=optical(scale=1.,area=c['area'],forecast=forecast)['return_yield']
    return d['return_yield'],rival,d
