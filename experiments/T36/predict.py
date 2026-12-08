from base import *
from model import *
out=Path(sys.argv[1]);theta,k,gains=constants();freq=2*np.pi*np.fft.fftfreq(L)
rows=[]
for case in ("home","smooth","abrupt","reverse_smooth"):
    K=drive(case);omega=np.arccos(np.cos(theta)*np.cos(K))
    v=np.cos(theta)*np.sin(K)/np.sin(omega)
    lorentz=np.mean(np.sqrt(1-v*v));band=np.mean(np.cos(K)*np.sqrt(1-v*v))
    for tag in ("visit","mass"):
        for g in (.003,.0015):
            dial=g/gains[tag]
            states=[]
            for sign in (-1,1):
                z=np.fft.fft(initial(),axis=1)
                t=theta+(sign*g/2 if tag=="mass" else 0)
                C=np.array([[np.cos(t),-1j*np.sin(t)],[-1j*np.sin(t),np.cos(t)]])
                for kk in K:
                    z=C@z
                    z*=np.stack([np.exp(-1j*(freq+kk)),np.exp(1j*(freq+kk))])
                    if tag=="visit":z*=np.exp(-sign*1j*g/2)
                states.append(np.fft.ifft(z,axis=1))
            for name,mask in (("all",np.ones(L,bool)),("home_gate",AP)):
                p,F=readout(*states,mask)
                rows.append(dict(case=case,tag=tag,g=g,dial=dial,sample=name,accept=p,re=F.real,im=F.imag,
                    rate=-np.angle(F)/(g*N),adiabatic=band,lorentz=lorentz))
save(out/"forecast.csv",rows)
