from math import log,pi,sqrt
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.special import logsumexp
from scipy.optimize import brentq
from numpy.polynomial.legendre import leggauss
x,p,ang,cr=np.loadtxt('spectrum.csv',delimiter=',').T
P=CubicSpline(x,np.log(p))
Q=CubicSpline(x,ang)
g0=106.75
G=1555848.307
m=9059.32064871
a=.00372875
T0=2.34865e-4
s0=2891.2
rhoc=10536.7 # eV cm^-3
latt=(.60133,.59674)
def show(label,*xs):print(label,*['%.9g'%z for z in xs])
def pivot(delay):
    t=delay-.0874414
    assert np.min(t)>x[0] and np.max(t)<x[-1]
    return 33.0203971-delay,np.exp(P(t)),1+P(t,1),P(t,2),Q(t)
def evolve(f,g,tau,e=.5,gd=None,k=.5,ma=a,early=None,thermal=1):
    if gd is None:gd=g
    if early is None:early=-log(e)/12
    # Escaping original shell and a second, equilibrated population.
    h=f*np.exp(-tau)
    F=(1-h)*g/(g+thermal)
    T=G*(30*e*F/(pi**2*g))**.25
    ge=(g+thermal)*gd/(gd+thermal)
    Tred=T0*(3.90909/ge)**(1/3)
    p0=m*k/T*Tred
    red=43/7*(10.75/g)**(1/3)*h/F*(g/ge)**(4/3)
    hot=thermal*4/7*(10.75/gd)**(4/3)
    omega=ma*s0/rhoc*(.75*T*h/(ge/g*F*m*k)+thermal*.2776566/gd)
    s=early+.25*np.log(F)-log(g/g0)/4+np.log(ge/g0)/3
    return (F,T,red,hot,red+hot,hot+red/np.sqrt(1+(ma/(1090*p0))**2),ma/p0-1,omega,s,*pivot(s))
def row(f,g,t,e,gd,thermal,k=.5):
    show('f g tau e gd th k F T freeN hotN BBN_N pressureN zNR omega s N A tilt running theta',f,g,t,e,gd,thermal,k,*evolve(f,g,t,e,gd,k,thermal=thermal))
def score(lo,hi,n=96,Gs=(106.75,187.25),gd=None,k=.5,e=.5,ma=a,sig=.012,early=None):
    # return logarithms of partial and joint evidence. Constants cancel within a ratio.
    t,w=leggauss(n)
    t=lo*(hi/lo)**((1+t)/2)
    W=np.log(w/(4*len(Gs)))
    logs=[]
    for g in Gs:
        for f in latt:
            F,T,free,hot,bn,pr,z,om,s,N,A,ns,r,th=evolve(f,g,t,e,gd,k,ma,early)
            nuc=-.5*(bn/.113)**2
            tilt=-.5*((ns-.9641)/.0044)**2
            run=-.5*((r+.0045)/.0067)**2
            amp=-.5*((np.log(A*10)-3.047)/.015)**2
            dark=np.logaddexp(*[-.5*(om+v*.12)**2/(sig**2+.0012**2) for v in [0.,.001508]])-log(2)
            assert np.max((th*1.5*.001508)**2/(A*1e-9))<.038
            cmb=-.5*((3.046+pr-2.99)/.17)**2
            base=tilt+run+dark
            logs.append(np.array([nuc,tilt,run,dark,base,nuc+base,nuc+base+amp,cmb+base])+W)
    return logsumexp(np.concatenate(logs,axis=1),axis=1)
def compare(name,vs=(3.,30.),ds=(.03,.3),**kw):
    v=score(*vs,**kw);d=score(*ds,**kw)
    show(name+'_visible_ln',*v)
    show(name+'_dark_ln',*d)
    show(name+'_log10_BF',*((v-d)/log(10)))
if __name__=='__main__':
    for g in (106.75,187.25,207.25):
        for gd in sorted(set([g,min(120,g)])):
            for t,b in [(0,0),(.3,1),(3,1),(100,1)]:
                row(latt[0],g,t,.5,gd,b)
            print('min tau BBN N < .226',g,gd,'%.8g'%brentq(lambda t:evolve(.60133,g,t,gd=gd)[4]-.226,0,6))
    for k in [.25,.5,1.]:
        row(.59674,207.25,0,1.,207.25,0,k)
        row(.59674,207.25,100,1.,120,1,k)
    print('log evidence columns BBN tilt running DM base BBN_plus_base BBN_plus_base_and_A pressureCMB_plus_base')
    compare('frozen')
    compare('fine',n=192)
    compare('less_separated',(2.,20.),(.2,2.))
    compare('overlap',(1.,10.),(.1,3.))
    compare('broader_DM',sig=.060)
    compare('high_k',k=1.)
    compare('prompt',e=1.)
    compare('hybrid',Gs=(187.25,207.25),gd=120.,ma=.003771204)
    compare('radiation_prelude',early=0)
