import cmath
import json
from math import sqrt
from transfer import A,K,M,R,T,acceleration_jumps,histories,response,write

def raw_telemetry(pulses,n,k,f):
    # Receiver measurement: acceleration level and its cumulative area at each clock gate.
    jumps=list(acceleration_jumps(pulses,k,f))
    h=2./n
    meters=[(0.,0.)]
    for j in range(1,n+1):
        s=j*h
        meters.append((sum(a for t,a in jumps if t/T<=s),sum(a*(s-t/T) for t,a in jumps if t/T<=s)))
    return meters

def interval(meters):
    n=len(meters)-1
    h=2./n
    lo=hi=0.
    for j in range(n):
        left,right=j*h,(j+1)*h
        (prev,cp),(curr,cc)=meters[j:j+2]
        mass=curr-prev
        if mass<1.e-16:continue
        centroid=right-(cc-cp-h*prev)/mass
        assert left-1.e-7<=centroid<=right+1.e-7
        m=min(right,max(left,centroid))
        center=response(m)
        chord=((right-m)*response(left)+(m-left)*response(right))/h
        lo+=mass*min(center,chord)
        hi+=mass*max(center,chord)
    return K*T*T*lo,K*T*T*hi

if __name__=='__main__':
    fit=json.load(open('source-tomography.json'))['fit']
    results=[]
    for (world,route),paths in sorted(histories('source-profile.csv','local_elapsed').items()):
        for n in (2,4,8):
            for band in ('ideal','conversion_box'):
                lo=hi=coherence_bound=0.
                zmid=0j
                # Ideal calibrated counts; box sensitivity remaps each pulse's q to its scale extremes.
                extremes=((.00572,.5),)*2 if band=='ideal' else ((min(fit['kappa_bounds']),max(fit['trap_bounds'])),(max(fit['kappa_bounds']),min(fit['trap_bounds'])))
                for w,p in paths:
                    a=interval(raw_telemetry(p,n,*extremes[0]))[0]
                    b=interval(raw_telemetry(p,n,*extremes[1]))[1]
                    mid=(a+b)/2
                    radius=(b-a)/2
                    lo+=w*a
                    hi+=w*b
                    zmid+=w*cmath.exp(1j*mid)
                    coherence_bound+=w*min(2.,radius)
                results.append(dict(world=world,route=route,gates=n,band=band,phase_lo=lo,phase_hi=hi,halfwidth=(hi-lo)/2,fringe_re=zmid.real,fringe_im=zmid.imag,fringe_radius=coherence_bound))
    write('gate-bounds.csv',results)
    # Independent control with equal increments of geometric mass, prepared directly as test packets.
    unit=.5*.00572*sqrt(1-2*M/A)/R**2
    early,late=(K*T*T*unit*response(s) for s in (.25,1.75))
    paired=(cmath.exp(2j*early)+cmath.exp(2j*late))/2
    split=cmath.exp(1j*(early+late))
    write('mixture-witness.csv',[dict(preparation=name,mean_phase=early+late,real=z.real,imag=z.imag,visibility=abs(z)) for name,z in [('two_early_or_two_late',paired),('one_of_each',split)]])
