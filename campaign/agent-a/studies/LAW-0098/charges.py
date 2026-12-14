import itertools,json,numpy as np
from stress import vals,axes,L
from math import pi,exp,sqrt
from scipy.special import logsumexp
y=.5857094198516904
def stripe(s):
    a=L*np.exp(s)
    return np.sqrt(6*a)*sum(np.exp(-6*pi*a*(y-k)**2) for k in range(-5,6))
def slope():
    v=6*pi*L*(np.arange(-5,6)-y)**2
    return .5-np.dot(np.exp(-v),v)/np.exp(-v).sum()
de=np.array([.5,sqrt(2)*slope(),0.])
da=np.array([1.,0.,0.])
def sensitivity(A,Z):
    asym=(A-2*Z)/A;em=Z*(Z-1)/A**(4./3)
    return np.array([.093-.036/A**(1/3)-.020*asym**2-.00014*em,
         .0017*asym,.00055*Z/A,1.e-4*(-1.4+8.2*Z/A+7.7*em)])
Q=dict(Earth=(sensitivity(56,26)+sensitivity(16,8))/2,
 Ti=.9*sensitivity(47.9,22)+.06*sensitivity(27,13)+.04*sensitivity(50.9,23),
 Pt=.9*sensitivity(195.1,78)+.1*sensitivity(102.9,45),
 Be=sensitivity(9,4),TiPure=sensitivity(47.9,22),H=sensitivity(1,1))
def charges(G=30,n=1,f=1):
    dg=G*da
    def body(t):
        m,d,e,a=Q[t]
        return dg+n*(m+d)*(.5*da-dg)+e*(de-dg)+f*a*da
    return {k:body(k)@axes for k in Q}
def eta(u,v,w):
    return 2*(u-v)@w/(1+(u+v)@w)
def earth(ranges):
    R=6.371e6
    x=R/ranges;z=(R+710e3)/ranges
    return 1.5*((x-1)*np.exp(x-z)+(x+1)*np.exp(-x-z))*(1+z)/x**3
def ratios(p,s,mirror,G=30):
    def reflect(fn):return .5*((1+mirror)*fn(p,s)+(1-mirror)*fn(-p,-s))
    h=reflect(lambda r,t:np.exp(-r))
    electron=reflect(lambda r,t:np.exp(.5*r)*stripe(t))/stripe(0.)
    # idealized proton mass set by one-loop transmutation at fixed matching scale
    return np.array([6.95*np.log(h),.5*(np.log(electron)-G*(1-h))])
if __name__=='__main__':
    print('electron',de,'aspect derivative',slope())
    r=charges()
    print('body charges',r)
    pairs=[('Ti','Pt'),('Be','TiPure')]
    for a,b in pairs:
        ens=np.array([eta(q[a],q[b],q['Earth']) for q in
         (charges(*c) for c in itertools.product([25,30,35],[.8,1,1.2],[.8,1,1.2]))])
        print(a,b,'unscreened exact normalization',eta(r[a],r[b],r['Earth']),'bracket',ens.min(),ens.max())
        for k in [0,.01,1.e-7]:print('imbalance',k,eta(k*r[a],k*r[b],k*r['Earth']))
    eps=1.e-5
    for mode in [1.,0.,.01]:
        for p in [eps,2*eps]:
            print('clock log response',mode,p,ratios(p,p,mode))
    print('long range neutral hydrogen dominated source dln alpha/dPhi',2*r['H']@(da@axes))
    print('Earth strength by mode',2*r['Earth']**2)
    for P in range(3,8):
        S=10.**P
        mass=np.sqrt(vals)*S**2/2.435e18
        ranges=1.973269804e-16/mass
        print('S',S,'range m',ranges,'Ti Pt orbital',eta(r['Ti'],r['Pt'],r['Earth']*earth(ranges)),
            'KK/high',2*pi*S/sqrt(L)/mass[-1],'species/S',sqrt(2.435e18/S)/(491520**.25))
    for name in ['start','opposed','aligned']:
        z=np.load('history.npz')[name]
        print('clock max',name,'direct and even',*[np.max(abs(ratios(z[:,1],z[:,2],k)),1) for k in [1.,0.]])
