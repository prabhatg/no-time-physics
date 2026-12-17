from windows import *
import itertools
def I(n,E,C,u):
    return abs(E-C)*h(n,u)/(A('137.036')*2*A.pi())*1000 # micrometers, photon in 10^-12 GeV^-1
u=A('75.5')
X=[(n,A(p)/3) for n in [1,2] for p in [2,8]]
boxes=[]
for n,E in X:
    q=I(n,E,A('1.92'),u)
    K=I(n,E,A('1.92')+A(0,'.04'),A('75.5')+A(0,'.5'))
    boxes.append(K)
    fmt('n E I low high',n,E,q,K.lower(),K.upper())
for i,j in itertools.combinations(range(4),2):
    a,b=sorted([boxes[i],boxes[j]],key=float)
    assert a.upper()<b.lower()
    fmt('indices relative precision',i,j,(b.lower()-a.upper())/(b.lower()+a.upper()))
    assert a.upper()*A('1.029')<b.lower()*A('.971')
# n=1, canonical f. Coherence for 20 m magnet, vacuum, monochromatic 1 and 4 keV.
def sinc2(l,E):
    x=hc*20/(4*l*l*E)
    return (x.sin()/x)**2
for s,l in [(40,63),(18,56)]:
    c=(h(1,u)*f0)**2
    w=(c-s*s)/(l*l-s*s)
    geom=(w*w+(1-w)**2)**A('.25')
    # accumulated relative phase spread across a 1% bin starting at 4 keV, astronomical unit
    phase=hc*A('149597870700')/2*(1/A(s*s)-1/A(l*l))*(1/A(4)-1/A('4.04'))
    assert phase>10**6
    fmt('s l geom relative phase',s,l,geom,phase)
    for e in (1,4):
        P=sinc2(s,e);Q=sinc2(l,e)
        rel=((w*w*Q+(1-w)**2*P))**A('.25')
        fmt('keV short_prob long_prob g_eff/g',e,P,Q,rel)
    # Independent phi photon amplitude t times original. Project onto eigenvectors.
    def mimic(t):
        return (((1-w).sqrt()+t*w.sqrt())**4+(w.sqrt()-t*(1-w).sqrt())**4)**A('.25')
    fmt('relative g t=0,t=1',mimic(0),mimic(1))
    assert mimic(0)<1<mimic(1)
higher=I(2,A(2)/3,A('1.88'),A(76))
lower=I(1,A(8)/3,A('1.88'),A(75))
fmt('witness high min, low max, allowed precision, 4 percent overlap',higher,lower,(higher-lower)/(higher+lower),lower*A('1.04')-higher*A('.96'))
assert lower*A('1.04')>higher*A('.96')
