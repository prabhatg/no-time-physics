"""aCORN binned shape check, keV, c=1. Inputs are digitized, not event files."""
import numpy as np
from scipy.special import roots_legendre,ndtr
from scipy.stats import norm
from math import sqrt
centers=np.arange(100.,381,20)
# Each column order follows increasing nominal energy. See wish.md.
points=[
('up',143.5,604,
 [352.,373.5,424.,385.,395.,385.,397.,391.,376.,394.,364.,380.,416.5,412.,401.],
 [34.5,29.5,26.,23.5,21.,20.,19.,18.,17.,16.5,15.5,14.5,14.5,13.5,12.5]),
('down',609,1023.5,
 [760.5,818.5,819.,853.5,811.5,826.1,856.5,859.,822.5,832.4,820.5,824.5,826.9,826.1,844.5],
 [29.5,25.5,23.,20.,17.5,16.5,16.5,16.,15.5,14.,13.,12.5,12.,11.5,10.5]),
('ng6',150,382,
 [269.4,279.6,293.8,313.8,301.,277.3,281.7,265.,259.4,240.4,283.9,276.9,284.,274.7,272.6],
 [23.5,21.,19.,17.,16.,15.,14.,13.5,13.5,12.5,12.,11.5,11.,10.5,10.])]
low=centers<190
high=centers>280
mid=~(low|high)
t=(centers[mid].mean()-centers[low].mean())/(centers[high].mean()-centers[low].mean())
w=mid/mid.sum()-(1-t)*low/low.sum()-t*high/high.sum()
assert abs(w.sum())<1e-12 and abs(w@centers)<1.e-10
def summarize(v):
    return [v[j].mean() for j in [low,mid,high]]+[v@w]
raw=[]
for key,y0,y1,pixels,halfbar in points:
    dy=.2/(y1-y0)
    a=(y0-np.array(pixels))*dy
    s=np.array(halfbar)*dy
    raw.append((a,s,dy))
    wt=s**-2
    am=wt@a/wt.sum()
    print(key,'fit %.7f SE %.7f chi2 %.5f'%(am,wt.sum()**-.5,wt@((a-am)**2)))
    print(key,'low %.7f mid %.7f high %.7f contrast %.7f'%tuple(summarize(a)))
    print(key,'SE %.8f'%np.linalg.norm(s*w))
crit=norm.isf(.025/4)
print('critical %.7g'%crit)
runs=[]
for key,entries in [('NG-C',raw[:2]),('NG-6',raw[2:])]:
    obs=np.mean([a@w for a,s,dy in entries])
    def errors(d):
        mat=np.array([(s+d*dy)*w for a,s,dy in entries])/len(entries)
        return np.linalg.norm(mat),np.abs(mat).sum()
    se,worst=errors(0)
    digit=2*np.mean([dy for a,s,dy in entries])*np.abs(w).sum()
    print(key,'contrast %.8f SE %.8f maxSE %.8f centers2px %.8f SEplus2px %.8f maxSEplus2px %.8f'%(obs,se,worst,digit,*errors(2)))
    runs.append((key,obs,se,digit,*errors(2)))

# Independent angular quadrature. Use axial electron magnitude z>0, unsigned
# neutrino component u and analytic integration of permitted relative azimuth.
p0=7.45381952
me=510.99895
alpha=1/137.035999206
eMax,pMax=np.array([.0275,.040])*299792458*.0363/2000
a0=-.10687127
def kernel(order,step):
    Q=782.33
    T=np.arange(.5*step,Q,step)
    T=T[T<Q]
    E=me+T
    p=np.sqrt(T*(2*me+T))
    q=Q-T
    zeta=2*np.pi*alpha*E/p
    F=zeta/(-np.expm1(-zeta))
    x,g=roots_legendre(order)
    x=(x+1)/2
    g=g/2
    zlo=np.sqrt(np.maximum(0,p*p-eMax**2))
    z=zlo[:,None]+(p-zlo)[:,None]*x
    e=np.sqrt(p[:,None]**2-z*z)
    # clip envelope where the relative azimuth may or may not be accepted
    b=q[:,None]
    umin=np.sqrt(np.maximum(0,b*b-(pMax+e)**2))
    ufull=np.sqrt(np.maximum(0,b*b-(pMax-e)**2))
    # subdivide around the narrow event at u=z
    splits=np.stack([umin,ufull,np.broadcast_to(b,z.shape)]+[
        np.maximum(umin,np.minimum(z+r*p0,b)) for r in [-6,-1.5,0,1.5,6]])
    splits.sort(axis=0)
    K=np.zeros((len(T),5))
    for l,r in zip(splits[:-1],splits[1:]):
        u=l[:,:,None]+(r-l)[:,:,None]*x
        n=np.sqrt(np.maximum(0,b[:,:,None]**2-u*u))
        D=2*e[:,:,None]*n
        cos=(pMax*pMax-e[:,:,None]**2-n*n)/np.maximum(D,1.e-100)
        angle=np.arccos(np.clip(cos,-1,1))
        J=1-angle/np.pi
        L=-D/2*np.sin(angle)/np.pi
        H=((p-zlo)[:,None,None]*g[None,:,None]*(r-l)[:,:,None]*g)
        eq=(E*q)[:,None,None]
        factors=[eq*J,L,z[:,:,None]*u*J]
        for sig in (1,-1):
            c=z[:,:,None]+sig*u
            factors.append((eq*J+a0*(L+sig*z[:,:,None]*u*J))/(1+(c/p0)**2)**4)
        K+=np.stack([(H*v).sum((1,2))*F for v in factors],axis=1)
    return T,K
def projected(T,K,sig,mode='all',offset=0):
    # migration of both groups separately, true electron energy in keV
    s=sig*np.sqrt(T/230)
    delta=centers[:,None]-T-offset
    M=ndtr((delta+10)/s)-ndtr((delta-10)/s)
    if mode=='cut':M[:,(T<90)|(T>390)]=0
    if mode=='upper':M[:,T>=400]=0
    base,b,c,Ip,Im=(M@K).T
    X=base+a0*b
    plus=X+a0*c
    minus=X-a0*c
    asym=(plus-Ip-minus+Im)/(plus-Ip+minus-Im)
    v=asym*base/(c-b*asym)-a0
    return v,Im/minus,Ip/plus
for order,step in [(10,1.0),(16,.5),(22,.5)]:
    T,K=kernel(order,step)
    v,frac,fp=projected(T,K,30)
    print('convergence',order,step,'%.8f %.8f'%(w@v,frac.max()))
for sigma,cut,offset in [(30,'all',0),(15,'all',0),(50,'all',0),(20.6,'all',0),(30,'cut',0),(30,'upper',0),(30,'all',-5),(30,'all',5)]:
    v,frac,fp=projected(T,K,sigma,cut,offset)
    pred=v@w
    print('prediction',sigma,cut,offset,'low %.8f mid %.8f high %.8f contrast %.8f'%tuple(summarize(v)),'peak %.8f parallel %.7g'%(frac.max(),fp.max()))
    if (sigma,cut,offset)==(30,'all',0):
        for x,a,m in zip(centers,v,frac):
            print('keV %d delta %.8f groupII %.8f'%(x,a,m))
        print('SE90 %.8g'%(pred/(crit+norm.ppf(.9))))
        for threshold in (0,pred):
            for key,obs,se,digit,sem,sw in runs:
                z=(obs-threshold)/se
                print(key,'model %.7f z %.6f logL %.7g p2 %.7g softened %.6f arbitrary %.6f'%(threshold,z,-z*z/2,min(1,4*norm.sf(abs(z))),max(0,abs(obs-threshold)-digit)/sem,max(0,abs(obs-threshold)-digit)/sw))
    print('residual_SE %.5f %.5f'%tuple((obs-pred)/se for key,obs,se,*rest in runs))
# Additional diagnostic after inspecting scored contrasts.
ref=projected(T,K,30)[0]@w
obs=np.array([x[1] for x in runs])
se=np.array([x[2] for x in runs])
print('run mismatch z %.7f'%((obs[1]-obs[0])/np.linalg.norm(se)))
print('min coherent nonglobal bin error NG-C %.8f'%(abs(obs[0]-ref)/np.abs(w).sum()))
for b in [-.02,.02]:
    v=a0/(1+b*me/(centers+me))
    print('Fierz only',b,'contrast %.8g'%(v@w))
# Bin-specific gains mimic the two normalized group yields exactly.
M=ndtr((centers[:,None]+10-T)/(30*np.sqrt(T/230)))-ndtr((centers[:,None]-10-T)/(30*np.sqrt(T/230)))
base,b,c,Ip,Im=(M@K).T
plus=base+a0*(b+c)
minus=base+a0*(b-c)
u=1-Ip/plus
v=1-Im/minus
assert np.all((u<=1)&(v>0))
print('minimum slow gain to mimic veto %.8f maximum slow loss %.8f'%(v.min(),1-v.min()))
