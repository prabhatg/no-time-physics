from common import *
from scipy.linalg import expm
RULES=[('coherent_recoil','incoherent_kicks')]*5
def run(i,rule):
    for c,kick,sign in product(list(schedules()),(.0,.65),(1,-1)):
        t=flight(c,rule=='observe')[0];w=.82
        alpha=1j*kick;beta=sign*alpha;rot=alpha*np.exp(-1j*w*t)
        if rule=='observe':
            N=22;a=np.diag(np.sqrt(np.arange(1,N)),1);ad=a.T
            vacuum=np.eye(N,dtype=complex)[:,0]
            state=expm(alpha*ad-alpha.conjugate()*a)@vacuum
            state*=np.exp(-1j*w*t*np.arange(N))
            state=expm(beta*ad-beta.conjugate()*a)@state
            amp=state[0];p1=abs(state[1])**2;n=np.vdot(state,np.arange(N)*state).real
            x=np.vdot(state,(a+ad)@state).real/math.sqrt(2)
            echo_amp=np.exp(1j*.37*t)*amp
        else:
            end=rot+beta;n=abs(end)**2;phase=(beta*rot.conjugate()).imag
            if rule=='incoherent_kicks':n=abs(rot)**2+abs(beta)**2;phase=0.
            amp=np.exp(-n/2+1j*phase);p1=math.exp(-n)*n
            x=0. if rule=='incoherent_kicks' else math.sqrt(2)*end.real
            echo_amp=np.exp(1j*.37*t)*amp
        vals=[{'Ramsey_in_phase':echo_amp.real,'Ramsey_quadrature':echo_amp.imag},
              {'ground_return':abs(amp)**2},{'one_phonon':p1},{'recoil_energy':w*n/CHI},{'position':x}][i]
        for k,v in vals.items():yield name(*c,kick,sign),k,v,.01
