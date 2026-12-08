import cmath
import json
from transfer import K,T,acceleration_jumps,histories,response,write

def predict(paths,k,f):
    mean_phase=mean_clock=0.
    fringe=0j
    for weight,pulses in paths:
        phase=clock=0.
        for t,delta in acceleration_jumps(pulses,k,f):
            s=t/T
            phase+=K*T*T*delta*response(s)
            clock+=(2-s)*delta
        mean_phase+=weight*phase
        mean_clock+=weight*clock
        fringe+=weight*cmath.exp(1j*phase)
    return mean_clock,mean_phase,fringe

if __name__=='__main__':
    fit=json.load(open('source-tomography.json'))['fit']
    results=[]
    for (world,route),paths in sorted(histories('profile-forecast.csv','elapsed').items()):
        clock,phase,z=predict(paths,fit['kappa'],fit['trap_fraction'])
        zmean=cmath.exp(1j*phase)
        results.append(dict(world=world,route=route,normalized_clock=clock,phase=phase,real=z.real,imag=z.imag,visibility=abs(z),mean_only_real=zmean.real,mean_only_imag=zmean.imag))
    write('predictions.csv',results)
