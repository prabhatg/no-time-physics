"""Signed one-loop images, local curved coefficients and a finite two-loop test."""
import json
import numpy as np
from scipy.special import kv
from scipy.integrate import quad
from math import pi,hypot
B=json.load(open('benchmark.json'))
gaps=np.sqrt(json.load(open('candidate64.json'))['eig'])*1e12/B['GeV']['Mp']/1000
def characters(t):
    c=np.cos(t)
    vector4=2+2*c;spin=2*np.cos(t/2)
    symmetric=(vector4**2+2+2*np.cos(2*t))/2
    reps=np.array([np.ones_like(t),spin,vector4-2,(vector4-2)*spin,symmetric-2*vector4])
    target=np.array([np.ones_like(t),spin,2*c,2*np.cos(1.5*t)+spin,2*np.cos(2*t)])
    assert abs(target-reps).max()<1e-9
    return reps
def blocks(full):
    # j = 0,1/2,1,3/2,2. Entries already signed.
    yield 0.,np.array([80,-52,12,0,0])*full+[0,-1,0,0,1]
    yield 1.,np.array([104,-52,0,0,0])*full+[4,0,0,-1,0]
    for m in gaps:yield m,np.array([4,-2,0,0,0])
def images(ml,frac,full,nmax):
    n=np.arange(1.,nmax+1)
    a=characters(np.remainder(n*frac,4)*pi)
    v=0.
    for r,w in blocks(full):
        x=r*ml
        W=1/(pi*pi*n**4) if x==0 else x*x*kv(2,x*n)/(2*pi*pi*n**2)
        v-=(w@a)@W
    return v
def therm(x):
    return quad(lambda p:p*p*np.log(np.tanh(hypot(p,x)/2)),0,60,epsabs=1.e-12,epsrel=1.e-12)[0]/(2*pi*pi)
def thermal_diff(ml,full):
    return sum((-2*w[1]-4*w[3])*therm(ml*r) for r,w in blocks(full))
def sphere(t,xi,N):
    # Traces per real component with universal leading volume term divided out.
    n=np.arange(N,dtype=float)
    s4=(2*n+3)*(n+2)*(n+1)/6@np.exp(-t*(n*(n+3)+12*xi))
    d4=((n+1)*(n+2)*(n+3)/3)@np.exp(-t*(n+2)**2)
    s22=((2*n+1)@np.exp(-3*t*n*(n+1)))**2*np.exp(-12*xi*t)
    d22=(2*(n+1)@np.exp(-3*t*(n+1)**2))**2
    return t*t*np.array([6*(s4-d4),9*(s22-d22)])
def tadpole(x):
    n=np.arange(1,5000.)
    a=x/(2*pi*pi)*(kv(1,x*n)/n).sum()
    b=quad(lambda p:p*p/hypot(p,x)/np.expm1(hypot(p,x)),0,80,epsabs=1e-16,epsrel=1e-12)[0]/(2*pi*pi)
    assert abs(a/b-1)<1.e-8
    return a,b,a*a/8
if __name__=='__main__':
    rows=[]
    for full in [0,1]:
        for ml in B['screw_mL']:
            ref=thermal_diff(ml,full)
            for frac in B['twist_pi']:
                a,b=[images(ml,frac,full,n) for n in (4096,16384)]
                rows.append([full,ml,frac,b,a-b])
                if frac in (0,4):assert abs(b)<1.e-10
                if frac==2:
                    print('full mL images thermal difference',full,ml,b,ref,b-ref)
                    assert b<0 and abs(b-ref)<1.e-8
    print('max image refinement',max(abs(r[-1]) for r in rows))
    np.savetxt('images.csv',rows,delimiter=',',fmt='%.13g',comments='',header='visible,mL,theta_over_pi,L4_density,coarse_minus_fine')
    # r=1 chiral multiplet with rotation compensated by internal holonomy.
    t=np.linspace(0,4*pi,1001)
    err=max(abs(2*np.cos(t/2)-characters(t)[1]))
    print('compensated r=1 null',err)
    rows=[]
    for xi in (0,1/6,.25):
        for t in B['heat']:
            v=sphere(t,xi,256)
            rows.append([xi,t,*v,max(abs(v-sphere(t,xi,128)))])
        a,b=[sphere(t,xi,256) for t in (.005,.01)]
        print('xi and leading linear coefficients',xi,2*a/.005-b/.01)
    a,b=[sphere(t,.25,256)/t**2 for t in (.005,.01)]
    y=2*a-b
    print('quadratic',y,'ratio',y[1]/y[0],'max refinement',max(r[-1] for r in rows))
    assert abs(y[1]/y[0]/3-1)<.01 and max(r[-1] for r in rows)<1.e-9
    np.savetxt('curved.csv',rows,delimiter=',',fmt='%.13g',comments='',header='xi,t,S4,S2xS2,max_error')
    for x in B['screw_mL']:print('mL tadpoles and delta_V_L4_per_lambda',x,*tadpole(x))
