# Agent B check of LAW-0483 (#1028)
import itertools, numpy as np
from collections import deque
# 1. Ball counts: Z^3 vs free step-two nilpotent group on 3 generators (word metric, gens +-e_i)
def mul(g,h):
    x,a=g; y,b=h
    c=list(a)
    for idx,(i,j) in enumerate(((0,1),(0,2),(1,2))): c[idx]+=b[idx]+x[i]*y[j]
    return (tuple(x[k]+y[k] for k in range(3)),tuple(c))
gens=[]
for i in range(3):
    for s in (1,-1):
        e=[0,0,0]; e[i]=s; gens.append((tuple(e),(0,0,0)))
def balls(R,nil):
    seen={((0,0,0),(0,0,0)):0}; q=deque([((0,0,0),(0,0,0))]); out=[]
    while q:
        g=q.popleft(); d=seen[g]
        if d==R: continue
        for s in gens:
            h=mul(g,s) if nil else (tuple(g[0][k]+s[0][k] for k in range(3)),(0,0,0))
            if h not in seen: seen[h]=d+1; q.append(h)
    cnt=[0]*(R+1)
    for v in seen.values(): cnt[v]+=1
    return list(itertools.accumulate(cnt))
print("Z^3 balls  ",balls(8,False))
print("N(3,2) balls",balls(8,True))
# growth exponent estimate
b=balls(8,True); print("log-slope 6->8:",np.log(b[8]/b[6])/np.log(8/6), "(Bass-Guivarc'h limit 3+2*3=9; slow approach)")
# 2. Which n allow all of su(n) to square to scalars? Max anticommuting Hermitian set (Clifford) vs n^2-1
for n in (2,3,4,8):
    k=int(np.log2(n)); cl=2*k+1 if 2**k==n else 2*k+1
    print(f"n={n}: dim su(n)={n*n-1}, max Clifford directions={cl}, complete mixing compatible: {n*n-1<=cl}")
rng=np.random.default_rng(1)
for n in (2,3):
    M=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); H=M+M.conj().T; H-=np.trace(H)/n*np.eye(n)
    H2=H@H; print(n,"random traceless H^2 scalar?",np.allclose(H2,H2[0,0]*np.eye(n)))
# 3. Area-enclosing interferometers: two arms AB and BA end at sites differing by the central element.
# Central offset in steps = enclosed area / l^2. Overlap needs offset < 1 step, so l^2 > enclosed area.
for name,area in (("neutron COW-type, ~10 cm^2",1e-3),("cold-atom Sagnac gyroscope, ~10 cm^2",1e-3),("ring laser 16 m^2",16.0)):
    print(f"{name}: hidden-location model keeps contrast only if step length l > {np.sqrt(area):.3g} m")
