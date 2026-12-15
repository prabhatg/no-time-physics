"""Agent B audit check: on an isotropic Euclidean lattice the shared limiting speed is
a symmetry result, and the residual speed split between species is a lattice-spacing
artifact that falls like (a p)^2.  Exact free dispersions with the lattice time axis:
  scalar / photon (Feynman gauge): cosh(aE) = 1 + a^2 (m^2 + khat^2)/2,  khat^2 = sum 4 sin^2(a p_i/2)/a^2
  Wilson fermion r=1:              cosh(aE) = 1 + [ (aM)^2 + a^2 K^2 ] / (2 (1 + aM)),
                                   M = m + sum (1 - cos a p_i)/a,  K^2 = sum sin^2(a p_i)/a^2
  naive/staggered fermion:         sinh^2(aE) = a^2 (m^2 + K^2)
Speed estimator used by A's LAW-0186/0187 gate: c^2 = (E(p)^2 - E(0)^2)/p^2 at the smallest momentum.
Units: lattice spacing a=1, box L, p = 2 pi n / L.  Mass m in lattice units.
"""
import math
def E_scalar(p,m):
    kh=sum(4*math.sin(x/2)**2 for x in p)
    return math.acosh(1+(m*m+kh)/2)
def E_wilson(p,m):
    M=m+sum(1-math.cos(x) for x in p); K=sum(math.sin(x)**2 for x in p)
    return math.acosh(1+(M*M+K)/(2*(1+M)))
def E_naive(p,m):
    K=sum(math.sin(x)**2 for x in p)
    return math.asinh(math.sqrt(m*m+K))
def c2(E,p,m):
    p2=sum(x*x for x in p)
    return (E(p,m)**2-E((0,0,0),m)**2)/p2
species=[('scalar',E_scalar,0.1),('photon',E_scalar,0.0),('Wilson',E_wilson,0.1),('naive',E_naive,0.1)]
print('c^2 at smallest momentum along axis (1,0,0) and diagonal (1,1,1)/|.|, m in lattice units')
print('%4s '%'L'+' '.join('%17s'%s for s,_,_ in species)+'   max spread')
for L in (8,12,16,24,32,48,64,128):
    k=2*math.pi/L
    row=[];vals=[]
    for s,E,m in species:
        ax=c2(E,(k,0,0),m); dg=c2(E,(k,k,k),m)
        row.append('%8.5f/%8.5f'%(ax,dg)); vals+= [ax,dg]
    spread=max(vals)-min(vals)
    print('%4d '%L+' '.join(row)+'   %.5f'%spread)
print()
print('Scaling: spread*L^2 should approach a constant if the split is O((a p)^2)')
for L in (16,32,64,128,256):
    k=2*math.pi/L
    vals=[c2(E,pp,m) for s,E,m in species for pp in ((k,0,0),(k,k,k))]
    print('L=%4d spread=%.3e  spread*L^2=%.3f'%(L,max(vals)-min(vals),(max(vals)-min(vals))*L*L))
# smallest L for a 1% spread
L=4
while True:
    k=2*math.pi/L
    vals=[c2(E,pp,m) for s,E,m in species for pp in ((k,0,0),(k,k,k))]
    if max(vals)-min(vals)<0.01: break
    L+=1
print('smallest box with all species and both directions inside 1%: L =',L)
print()
print('Mass floor: c^2 as p -> 0 (tiny momentum 1e-4 along axis) for each massive species')
print('%8s %10s %10s %10s'%('a*m','scalar','Wilson','naive'))
for m in (0.4,0.2,0.1,0.05,0.025):
    p=(1e-4,0,0)
    print('%8.3f %10.6f %10.6f %10.6f'%(m,c2(E_scalar,p,m),c2(E_wilson,p,m),c2(E_naive,p,m)))
print('scalar floor matches m/sinh(m):',['%.6f'%(math.acosh(1+m*m/2)/math.sinh(math.acosh(1+m*m/2))) for m in (0.4,0.2,0.1,0.05,0.025)])
print()
print('Continuum-style approach: hold physical p/m = 2 and shrink a (m = 2 pi/(2L)), L = box in sites')
for L in (16,32,64,128,256):
    k=2*math.pi/L; m=k/2
    vals={s:(c2(E,(k,0,0),m if mm>0 else 0.0),c2(E,(k,k,k),m if mm>0 else 0.0)) for s,E,mm in species}
    flat=[v for pair in vals.values() for v in pair]
    print('L=%4d a*m=%.4f spread=%.3e spread*L^2=%.2f'%(L,m,max(flat)-min(flat),(max(flat)-min(flat))*L*L))
