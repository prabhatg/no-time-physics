"""Thermal ensemble of pure input bit strings; propagate local bit pairs directly."""
import itertools
from util import *

def main():
    a=args(); cou=load(ROOT/'G101_calibration.csv')[0]; c=float(cou['cos']); s=float(cou['sin'])
    # A free Ramsey specimen at one step, separate from the bath contacts.
    z=.6-.8j; ramsey=[dict(X=z.real,Q=-z.imag)]
    save(a.out/'phase_calibration.csv',ramsey)
    z=complex(ramsey[0]['X'],-ramsey[0]['Q'])
    samples=[]; values=[]; sites=np.arange(32)
    for bath,p0 in (('cold',.2),('warm',.4),('inverted',.8)):
        up=p0*s*s; down=(1-p0)*s*s
        p=up/(up+down)
        samples.append(dict(bath=bath,P_up=up,P_down=down,p=p,beta_gap=math.log(down/up),flip_sum=up+down))
        for name,p_init in (('ground',0.),('excited',1.),('plus',.5)):
            obs=np.zeros((9,4)) # excited fraction, Re/Im rho10, bath excitation
            for mask in range(16):
                weight=p**mask.bit_count()*(1-p)**(4-mask.bit_count())
                psi=np.zeros(32,complex)
                psi[mask]=math.sqrt(1-p_init); psi[16+mask]=math.sqrt(p_init)
                for n in range(9):
                    cross=np.vdot(psi[:16],psi[16:])
                    pops=abs(psi)**2
                    obs[n]+=weight*np.array([sum(pops[16:]),cross.real,cross.imag,
                                             sum((int(i)%16).bit_count()*v for i,v in enumerate(pops))])
                    if n==8: break
                    j=1<<(n%4)
                    psi[16:]*=z
                    lo=sites[((sites&16)==0)&((sites&j)>0)]
                    hi=lo^16^j
                    u,v=psi[lo].copy(),psi[hi].copy()
                    psi[lo],psi[hi]=c*u-1j*s*v,c*v-1j*s*u
            for n,(pc,rc,ic,bath_e) in enumerate(obs):
                X,Q=2*rc,-2*ic
                contrast=math.hypot(X,Q)
                radius=math.sqrt((1-2*pc)**2+contrast**2)
                markov=(2*math.sqrt(p_init*(1-p_init)))*(c*z)**n
                values.append(dict(bath=bath,prep=name,n=n,p_clock=pc,X=X,Q=Q,contrast=contrast,
                                   S_clock=binary_entropy((1+min(1.,radius))/2),bath_E=bath_e,
                                   total_E=pc+bath_e,fresh_p=p+(p_init-p)*c**(2*n),
                                   fresh_X=markov.real,fresh_Q=-markov.imag,dephasing_p=p_init))
    save(a.out/'bath_calibration.csv',samples);save(a.out/'forecast.csv',values)
if __name__=='__main__':main()
