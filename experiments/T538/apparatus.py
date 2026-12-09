"""Standing phase grating. p_l = l hbar k, E_l = p_l^2/(2M)."""
import math
import numpy as np
from scipy.special import jv


def forecast(study,x):
    z,h,k,M,t,sig=[x[k] for k in ("z","hbar","k","mass","t","noise")]
    if study=="T538":
        # Interfere two samples with integrated potentials hbar*z.
        C=np.array([jv(0,z),-jv(1,z)])
        return list(C),list(C)
    if study=="T539":
        beta=h*k*k*t/(2*M)
        m=np.arange(-35,36)
        prob=abs(np.sum(((-1.)**m)*jv(m,z)**2*np.exp(-1j*beta*m*m)))**2
        # Dephase momentum orders during a nonzero wait; exactly zero wait
        # uses the same coherent, calibrated splitter pair in both laws.
        incoherent=(np.sum(jv(m,z)**4) if t else jv(0,2*z)**2)
        return [prob],[incoherent]
    scale=h*k
    m2=scale**2*z*z/2
    classical4=3*scale**4*z**4/8
    if study=="G600":
        return [m2],[m2]
    if study=="G601":
        return [classical4+m2*scale**2],[classical4]
    if study=="G602":
        # Ratio in (momentum / wave number)^2 after independent blur calibration.
        return [h*h],[0.]


def detector(x, grid):
    z,h,k,M,t,sig=[x[k] for k in ("z","hbar","k","mass","t","noise")]
    angle=2*np.pi*np.arange(grid)/grid
    ket=np.exp(-1j*z*np.cos(angle))
    diffract=np.fft.fft(ket)/grid
    order=np.rint(np.fft.fftfreq(grid)*grid).astype(int)
    # Suppress FFT roundoff beyond retained physical orders when forming moments.
    band=abs(order)<=30
    m=order[band]
    p=abs(diffract[band])**2
    free=np.exp(-1j*t*h*k*k*order**2/(2*M))
    second=np.exp(-1j*z*np.cos(angle))*np.fft.ifft(diffract*grid*free)
    # Symmetric three-mark response has the same first four moments as a
    # Gaussian of calibrated width sig.
    marks=(m*h*k)[:,None]+np.array([-np.sqrt(3)*sig,0,np.sqrt(3)*sig])
    weights=p[:,None]*np.array([1/6,2/3,1/6])
    return diffract, m,p,abs(np.mean(second))**2, np.sum(weights*marks**2), np.sum(weights*marks**4)


def observe(study,x):
    outputs=[];raw={}
    for grid in (128,256):
        amp,m,p,surv,m2,m4=detector(x,grid)
        bias=x["noise"]**2
        if study=="T538": y=[amp[0].real,amp[1].imag]
        if study=="T539": y=[surv]
        if study=="G600": y=[m2]
        if study=="G601": y=[m4]
        if study=="G602":
            c2=m2-bias
            c4=m4-6*bias*c2-3*bias**2
            y=[(c4-1.5*c2*c2)/(c2*x["k"]**2)]
        outputs.append(y)
    raw={"order_weight_bins":[[int(i),v] for i,v in zip(m,p) if v>1e-22],
         "omitted_order_mass_bound":max(0.,1-float(sum(p)))+1e-14,
         "reader_second_moment":m2,"reader_fourth_moment":m4,"grid128_observations":outputs[0]}
    return outputs[1],raw
