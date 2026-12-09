from common import *
from scipy.linalg import expm
RULES=[('layers','mean_density'),('layers','reverse_order'),('layers','vacuum'),('layers','mean_density'),('active_mix','no_conversion')]
def amp(energy,v,duration,obs):
    th=.58;delta=1.1/energy
    x=delta*math.sin(2*th);z=v-delta*math.cos(2*th)
    M=np.array([[z,x],[x,-z]])/2
    if obs:return expm(-1j*M*duration)
    w=math.hypot(x,z);return np.eye(2)*math.cos(w*duration/2)-2j*M*math.sin(w*duration/2)/w
def run(i,rule):
    if i==4:
        # SNO supplied a direct correlated extraction of the non-electron
        # flux. Independent model benchmark uses NC normalization and a fixed
        # 1/3 electron fraction, with a conservative calibration error.
        central=3.41;err=math.hypot(.45,.48)
        expected=(5.09*2/3 if rule=='active_mix' else 0.)
        yield 'SNO-2002','non_electron_flux',central if rule=='observe' else expected,2*(err+2/3*math.hypot(.44,.46))
        return
    for c,E,contrast in product(list(schedules()),(.72,1.4),(0.,1.3)):
        t=flight(c,rule=='observe')[0]; V=[.4,.4+contrast]
        if rule=='mean_density':V=[(V[0]*.4+V[1]*.6)]*2
        if rule=='vacuum':V=[0.,0.]
        seq=[(V[0],.4*t),(V[1],.6*t)]
        if rule=='reverse_order':seq.reverse()
        U=np.eye(2,dtype=complex)
        for v,d in seq:U=amp(E,v,d,rule=='observe')@U
        prob=abs(U[1,0])**2
        v=V[1];x=(1.1/E)*math.sin(1.16);z=v-(1.1/E)*math.cos(1.16)
        if rule=='observe':
            w=np.diff(np.linalg.eigvalsh(np.array([[z,x],[x,-z]])/2))[0]
        else:w=math.hypot(x,z)
        vals=[{'flavor_amplitude_real':U[1,0].real,'flavor_amplitude_imag':U[1,0].imag},
              {'flavor_probability':prob},{'second_layer_gap':w},{'weighted_deposited_energy':E*(.22*(1-prob)+.81*prob)}][i]
        for key,val in vals.items():yield name(*c,E,contrast),key,val,.01
