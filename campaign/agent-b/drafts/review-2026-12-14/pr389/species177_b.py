"""B check of LAW-0177 induced couplings and fitted thresholds (one loop, logs only)."""
import numpy as np
from fractions import Fraction as Fr
Lam=2.435e18;Z=91.1876;L=np.log(Lam/Z)/(2*np.pi)
b=[41/6,-19/6,-7.0];tgt=[98.4,29.6,8.5]
print('L',L,' SM-only induced inverse couplings',[round(x*L,4) for x in b])
print('b needed with all masses at Z',[t/L for t in tgt])
rows=[('two Dirac Y=2 singlets',Fr(2*4*4*2,6),0),('seven weak adjoint Weyl',Fr(2,3)*2*7,1),('five color adjoint Weyl',Fr(2,3)*3*5,2)]
for name,db,i in rows:
    lm=(tgt[i]-b[i]*L)*2*np.pi/float(db);m=Lam*np.exp(-lm)
    f=lambda mm:b[i]*L+float(db)*np.log(Lam/mm)/(2*np.pi)
    print(f' {name}: db={db}, fitted mass {m/1e3:.3f} TeV; half/double mass -> {f(m/2):.3f}/{f(2*m):.3f}')
# W, c, a counts: SM S=4 F=45 V=12; additions 4+21+40 Weyl charged, plus 10 neutral
for extra,lab in (((10,0),'ten neutral scalars'),((0,10),'ten neutral Weyl')):
    S=4+extra[0];F=45+65+extra[1];V=12
    print(f' {lab}: W={S+F-4*V}, c={Fr(S+3*F+12*V,120)}, a={Fr(2*S+11*F+124*V,720)}')
print(' check SM W =',4+45-48,'; target 24 pi =',24*np.pi)
