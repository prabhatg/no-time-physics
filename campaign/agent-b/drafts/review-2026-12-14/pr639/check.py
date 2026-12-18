# Agent B independent checks of LAW-0300
from fractions import Fraction as F
import itertools, math
# 1. Spin(11) -> Spin(10) Casimir differences, doubled weights, 4*diff = w1(w1+18) - 2*sum_{j>=2} w_j - r^2
best={}
for w1 in range(0,17):
    for rest in itertools.product(range(0,w1+1),repeat=4):
        w=(w1,)+rest
        if list(w)!=sorted(w,reverse=True): continue
        par=w1%2
        if any(x%2!=par for x in w): continue
        r=par
        d=F(w1*(w1+18)-2*sum(rest)-r*r,4)
        best[w]=d
top=best[(16,0,0,0,0)]
others=max(v for k,v in best.items() if k!=(16,0,0,0,0) and k[0]<16)
print("top irrep C11-C10 max:",top," energies -136+j(j+8):",[-136+j*(j+8) for j in range(4)])
print("largest other (w1<16) difference:",others,"-> gap to ground",top-others)
print("stability: 9-4K with K<27/80 ->",9-4*F(27,80),"=",float(9-4*F(27,80)))
print("K bound value 6*(32/1024)*e^0.4*1.2 =",6*32/1024*math.exp(0.4)*1.2)
# 2. D4 flat cone: layer-phase variance vs Poisson
for L in (10,100,1000):
    import numpy as np
    u=np.linspace(0,1,20001)[:-1]
    m=np.array([math.pi/6*sum((j+x)**3 for j in range(L)) for x in u[::200]]) if L<=100 else None
    mu=math.pi*L**4/24
    var_lead=math.pi**2*L**6/432
    print(f"L={L}: Poisson var {mu:.3e}, layer-phase var {var_lead:.3e}, ratio {var_lead/mu:.3e} (pi L^2/18={math.pi*L*L/18:.3e})")
L=50
xs=[k/4000 for k in range(4000)]
ms=[math.pi/6*sum((j+x)**3 for j in range(L)) for x in xs]
mean=sum(ms)/len(ms); var=sum((m-mean)**2 for m in ms)/len(ms)
print("L=50 numeric layer-phase variance",var," leading",math.pi**2*L**6/432)
# 3. D4 Lorentz-violation coefficient with a = Planck length
lP=1/1.22089e19
print("max (1-sum n^6)/240 =",F(8,9)/240,"= 1/270; C <=",lP**4/270,"GeV^-4")
# 4. thinning: amplitude scales as sqrt(f)
for ub in (0.14162,0.00803):
    print("alpha bound",ub,"-> f <",(ub/(8*math.pi/3))**2)
