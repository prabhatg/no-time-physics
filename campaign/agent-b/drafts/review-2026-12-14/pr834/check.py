"""Agent B checks for LAW-0394 (#834). Independent code; numpy."""
import numpy as np, itertools, math
# 1. build the six-qutrit state: central pair sum_s sqrt(p_s)|s,s>, each end V|s> = 3^-1/2 sum_r |r, r+s, r-s>
def state(p):
    psi=np.zeros((3,)*6)
    for s in range(3):
        for r1 in range(3):
            for r2 in range(3):
                psi[r1,(r1+s)%3,(r1-s)%3,r2,(r2+s)%3,(r2-s)%3]+=np.sqrt(p[s])/3
    return psi
def S(psi,keep):
    k=list(keep); o=[i for i in range(6) if i not in k]
    M=np.transpose(psi,k+o).reshape(3**len(k),-1)
    ev=np.linalg.svd(M,compute_uv=False)**2; ev=ev[ev>1e-15]
    return float(-(ev*np.log(ev)).sum())
def formula(keep,h):
    i=sum(1 for x in keep if x<3); j=len(keep)-i
    m=lambda n: 1 if n in (1,2) else 0; b=lambda n: 1 if n>=2 else 0
    return (m(i)+m(j))*math.log(3)+abs(b(i)-b(j))*h
for p,lab in (([1/3]*3,'flat'),([0.6,0.3,0.1],'tilted')):
    psi=state(p); h=-sum(x*math.log(x) for x in p)
    err=max(abs(S(psi,K)-formula(K,h)) for n in range(7) for K in itertools.combinations(range(6),n))
    print('1 %s bridge: max |S - min-cut formula| over all 64 subsets = %.2e (norm %.6f)'%(lab,err,(psi**2).sum()))
# operational distance on the flat state: d = 3 - max_C I(A:B|C)/(2 log 3)
psi=state([1/3]*3); L=math.log(3)
def I(A,B,C): return S(psi,[A,C])+S(psi,[B,C])-S(psi,[A,B,C])-S(psi,[C])
d=lambda A,B: 3-max(I(A,B,C) for C in range(6) if C not in (A,B))/(2*L)
print('1 operational distances: same branch (0,1) %.6f, cross (0,3) %.6f'%(d(0,1),d(0,3)))
# 2. C intersect D over GF(3)
C={(a,b,(a+b)%3,(a-b)%3) for a in range(3) for b in range(3)}
D={(a,b,(b-a)%3,(a+b)%3) for a in range(3) for b in range(3)}
print('2 |C|=%d |D|=%d, C and D share %s'%(len(C),len(D),sorted(C&D)))
# 3. boundary count
print('3 2 pi / ln 3 = %.6f qutrit bonds per reduced cell; 1/(4 ln 3) = %.6f; e^(2 pi) = %.5f'%(2*math.pi/math.log(3),1/(4*math.log(3)),math.exp(2*math.pi)))
# 4. flat bonds: reduced states maximally mixed, so modular Hamiltonian is a multiple of identity
rho=np.transpose(psi,[0,3,1,2,4,5]).reshape(9,-1); rho=rho@rho.T
print('4 two-port reduced state eigenvalues (flat):',np.round(np.linalg.eigvalsh(rho),6))
