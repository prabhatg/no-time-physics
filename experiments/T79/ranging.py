"""Physical flight times of free reflectors and a finite inventory of drive cells."""
import numpy as np
from scipy.optimize import brentq
from actuator import trial,kick,kinetic

def intersection(L,v,u,forecast):
    if forecast:return L/(v-u)
    return brentq(lambda t:v*t-(L+u*t),0,10*L/(v-u))
def visit(v,M,P,L,w,forecast):
    u=P/np.hypot(M,P);tf=intersection(L,v,u,forecast)
    x=v*tf
    # Waiting is a local pre-contact actuator dwell: the carrier is stored then
    # released by the moving mount. Its clock is paused by supplied storage gates.
    lab_wait=w/np.sqrt(1-u*u)
    send=x+u*lab_wait
    return tf,lab_wait,send/v
def experiment(i,c,forecast):
    if i=='T77':
        v=c['v'];M=c['M'];P=c['P']
        t,_,_=visit(v,M,P,10*v,0.,forecast)
        d=trial(v=v,M=M,P=P,flight=t/10,forecast=forecast)
        proper=2*t*np.sqrt(1-v*v)
        d.update(hit_time=t,return_time=2*t,worldline_proper=proper,
                 nominal_x=np.cos(9*np.sqrt(1-v*v)),nominal_y=np.sin(9*np.sqrt(1-v*v)))
        # The raw bank of X/Y detectors reports the actual joint phase.
        return d['joint_bright'],trial(v=v,M=M,P=P,flight=1,forecast=forecast)['joint_bright'],d
    if i=='G141':
        v=.6;M=8.;P=c['P'];L=6.
        t,_,back=visit(v,M,P,L,0.,forecast);d=trial(v=v,M=M,P=P,flight=t/10,forecast=forecast)
        stamp=t+back;accepted=abs(stamp-20)<=c['window']+1e-12
        d.update(arrival=stamp,window_accepted=int(accepted),gate_miss=d['return_yield']*int(not accepted),
                 total_missed=1-d['return_yield']*int(accepted))
        return d['total_missed'],d['miss'],d
    if i=='G142':
        # Two fresh copies of the same moving target are interrogated from opposite ends.
        S=12.;x=c['position'];u=c['u'];wait=c['wait'];M=8.;P=M*u/np.sqrt(1-u*u)
        def echo(l,speed):
            t=intersection(l,1.,speed,forecast);w=wait/np.sqrt(1-speed*speed)
            return t+w+l+speed*(t+w)
        left,right=echo(x,u),echo(S-x,-u)
        # Direction is independently calibrated; inversion fits common wait and position.
        coef=np.array([[2/(1-u),(1+u)/np.sqrt(1-u*u)],[-2/(1+u),(1-u)/np.sqrt(1-u*u)]])
        xx,ww=np.linalg.solve(coef,[left,right-2*S/(1+u)])
        d=trial(M=M,P=P,forecast=forecast)
        d.update(left_echo=left,right_echo=right,fitted_wait=ww,naive_position=(left-right+2*S)/4)
        return xx,(left-right+2*S)/4,d
    if i=='T79':
        # Proper delay between pairs of emitted, infinitesimal marker pulses.
        v=c['v'];M=c['M'];P=0.;q=kick(v);u=q/np.hypot(M,q)
        d=trial(v=v,M=M,forecast=forecast)
        if forecast:stretch=(np.hypot(M,q)+q)/M
        else:
            dt=1/np.sqrt(1-u*u); t0=2.;x0=1.
            stretch=(t0+dt+x0+u*dt)-(t0+x0)
        d.update(post_recoil_speed=u,marker_proper_gap=1.,home_gap=stretch)
        return stretch,1.,d
    # Sequence of independently aimed carriers on the same nonreset mirror.
    # Paths are re-aimed to equal flight duration. Each visit brings a fresh
    # spin reference, whereas the mount momentum and finite battery persist.
    N,C,M=c['launches'],c['cells'],c['M'];v=.6;q=kick(v)
    def branch(h):
        return trial(M=M,P=h*q,ready=h<C,forecast=forecast)
    bs=[branch(h) for h in range(C+1)]
    if forecast:
        T=np.zeros((C+1,C+1))
        for h,b in enumerate(bs):
            T[h,h]+=b['miss']
            if h<C:T[h+1,h]+=b['return_yield']
        start=np.eye(C+1)[:,0];visits=sum(np.linalg.matrix_power(T,k)@start for k in range(N))
        end=np.linalg.matrix_power(T,N)@start
    else:
        end=np.zeros(C+1);end[0]=1;visits=np.zeros_like(end)
        for _ in range(N):
            visits+=end; nxt=np.zeros_like(end)
            for h,weight in enumerate(end):
                nxt[h]+=weight*bs[h]['miss']
                if h<C:nxt[h+1]+=weight*bs[h]['return_yield']
            end=nxt
    from optics import readout_mixture
    d=readout_mixture(bs,visits/N)
    # The ensemble has different spin responses by momentum. Recompute the
    # complex distance from averaged quadratures, not an average of distances.
    from actuator import spins
    target=np.exp(1j*9*np.sqrt(1-v*v));y=d['return_yield']
    d['reunion_error']=abs(complex(d['x'],d['y_quadrature'])-target) if y>1e-14 else -1.
    for key,amp,m0 in [('error_A','refA',.2),('error_B','refB',.65)]:
        coh=sum(w*b['return_yield']*spins(v,8,32,h*q/np.hypot(M,h*q),'finite',1.,forecast)[amp] for h,(w,b) in enumerate(zip(visits/N,bs)))
        d[key]=abs(coh/y-np.exp(-1j*20*m0*np.sqrt(1-v*v))) if y>1e-14 else -1.
    count=float(end@np.arange(C+1));energy=sum(end[h]*kinetic(M,h*q) for h in range(C+1))
    d.update(expected_returns=count,missed_launches=N-count,final_kinetic=energy,empty_probability=end[-1])
    assert abs(count-N*d['return_yield'])<2e-10 and abs(energy-N*d['recoil_work'])<2e-10
    return count,N*bs[0]['return_yield'],d
