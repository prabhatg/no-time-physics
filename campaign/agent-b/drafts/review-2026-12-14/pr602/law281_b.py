import mpmath as mp, numpy as np, itertools, sympy as sp
mp.mp.dps=40
F=lambda x: mp.quad(lambda u: mp.e**(-x*u*(1-u)),[0,0.5,1])
H=lambda x: (1+x/4)*F(x)-1
print("== 1. spectral obstruction")
r=mp.findroot(H,6.7); print("H zero x=",r," q/L=",mp.sqrt(r))
print("H(8)=",H(8))
y=mp.mpf(3); dF=mp.diff(F,y); print("identity 2yF'-(1-(1+y/2)F) =",2*y*dF-(1-(1+y/2)*F(y)))
K=lambda x: -H(x)+4*H(2*x)/4
print("signed witness K(pi^2/4)=",K(mp.pi**2/4), " vol moment",-1+4/4," grav moment",-1+4/2)
a=mp.mpf(1)/12
mn=min(a*x+H(x) for x in [mp.mpf(i)/10 for i in range(1,2000)]); print("min a x+H on (0,200]:",mn)
xD=lambda x: x/(a*x+H(x)); print("xD(16),xD(64)=",xD(16),xD(64))
# P0 descent numerically for the witness
P0=lambda x: (-(1-F(x))+4*(1-F(2*x))/4)/mp.sqrt(x)
print("P0 at .01,1,10,100:",[mp.nstr(P0(x),6) for x in (0.01,1,10,100)])
print("== 2. microscopic coefficients")
print("b coefficient",sp.Rational(2**4*24**2,2*120**2))
c=[1,-4,14,-36,54]
print("r_k",[sum(sp.binomial(k,j)*c[j]*sp.Rational(sp.factorial(4-j),24)**2 for j in range(k+1)) for k in range(5)])
q=np.random.default_rng(1).normal(size=(400000,2,4)); q/=np.linalg.norm(q,axis=2,keepdims=True)
print("E[(p.q)^2] unit quaternions",np.mean(np.sum(q[:,0]*q[:,1],axis=1)**2))
print("== 3. supertrace finite G")
def J(z,u): return u**2*mp.e**(-z/u**2)-z*mp.e1(z/u**2)
A=[2,-3,1]; Z=[1,2,4]
for u in (64,4096,10**6): print(u, sum(a_*J(z,u) for a_,z in zip(A,Z))/(12*mp.pi))
print("limit ln2/(6pi)=",mp.log(2)/(6*mp.pi))
print("Weyl^2 (c-anomaly) units per block: 4 real scalars x1 + 1 Dirac x6 =",4+6," (positive for every unitary field; cannot cancel)")
print("== 4. isospectral tori")
def T(qq): return np.array([[qq,1,1,1],[-1,qq,1,-1],[-1,-1,qq,1],[-1,1,-1,qq]])
w=np.array([1,2,3,4])
for qq in (3,-3): print(qq,"T T^T=12I:",np.array_equal(T(qq)@T(qq).T,12*np.eye(4)))
R=range(-4,5)
def spec(qq,bound=150):
    from collections import Counter
    C=Counter(); vec={}
    for n in itertools.product(R,repeat=4):
        v=np.array(n)@T(qq); s=int(np.sum(w*v*v))
        if s<=bound: C[s]+=1; vec.setdefault(s,[]).append(v)
    return C,vec
Cp,vp=spec(3); Cm,vm=spec(-3)
print("theta series equal to 150:",Cp==Cm, " shells:",sorted(Cp.items())[:6])
for vv,lab in ((vp,'+3'),(vm,'-3')):
    a1=vv[18][0]; b1=vv[26][0]; print(lab,"|<18,26>|_w =",abs(int(np.sum(w*a1*b1))), "sidebands",18+26-2*abs(int(np.sum(w*a1*b1))),18+26+2*abs(int(np.sum(w*a1*b1))))
print("== 5. lattice symmetry: invariant counts")
def closure(gens):
    G=[np.eye(4)]; seen={tuple(np.round(np.eye(4),6).ravel())}; frontier=[np.eye(4)]
    while frontier:
        nf=[]
        for g in frontier:
            for s in gens:
                h=s@g; k=tuple(np.round(h,6).ravel())
                if k not in seen: seen.add(k); G.append(h); nf.append(h)
        frontier=nf
    return G
def refl(r): r=np.array(r,float); return np.eye(4)-2*np.outer(r,r)/(r@r)
B4=closure([refl(e) for e in np.eye(4)]+[refl([1,-1,0,0]),refl([0,1,-1,0]),refl([0,0,1,-1])])
F4=closure([refl([0,1,-1,0]),refl([0,0,1,-1]),refl([0,0,0,1]),refl([.5,-.5,-.5,-.5])])
# A4 x Z2 acting on sum-zero plane of R^5
Bz=np.linalg.qr(np.vstack([np.eye(5)[:4]-np.eye(5)[4]]).T)[0]  # 5x4 orthonormal basis
def perm(p): P=np.eye(5)[list(p)]; return Bz.T@P@Bz
A4=closure([perm([1,0,2,3,4]),perm([1,2,3,4,0]),-np.eye(4)])
def counts(G):
    out=[]
    for g in G:
        c1=np.trace(g); c2=np.trace(g@g); c3=np.trace(g@g@g); c4=np.trace(np.linalg.matrix_power(g,4)); c6=np.trace(np.linalg.matrix_power(g,6))
        s=lambda a,b:(a*a+b)/2           # Sym^2 char from chi(g),chi(g^2)
        S1=s(c1,c2); S2=s(c2,c4); S3=s(c3,c6)
        W=(S1*S1+S2)/2                    # S^2(Sym^2 V): rank-4 uniform-shear tensors
        out.append((W, W*S1))             # times Sym^2 V(q q): order-q^2 tensor kernel
    o=np.mean(out,axis=0); return np.round(o,6)
print("|B4|,|F4|,|A4xZ2| =",len(B4),len(F4),len(A4))
for name,G in (("hypercubic B4",B4),("Freudenthal A4xZ2",A4),("F4 (24-cell)",F4)):
    print(name,"invariants [shear rank-4, q^2 kernel rank-6] =",counts(G))
print("O(4) reference: [2, 4] (tr h^2,(tr h)^2 ; Fierz-Pauli four)")
def m4(S,q): return np.sum((S@q)**4)
D4=np.array([s for s in itertools.product([-1,0,1],repeat=4) if np.sum(np.abs(s))==2],float)
Fr=np.array([s for s in itertools.product([0,1],repeat=4) if any(s)],float); Fr=np.vstack([Fr,-Fr])
for nm,S in (("D4 roots",D4),("Freudenthal edges",Fr)):
    a1=m4(S,np.array([1,1,0,0])/2**.5); a2=m4(S,np.array([1,-1,0,0])/2**.5); a3=m4(S,np.array([1,0,0,0.]))
    print(nm,"4th moments (1,1,0,0),(1,-1,0,0),(1,0,0,0):",a1,a2,a3)
print("== 6. scales")
hb=1.054571817e-34; kB=1.380649e-23; H0=67.4e3/3.0856775814913673e22; HL=H0*np.sqrt(0.685)
print("T_GH",hb*HL/(2*np.pi*kB),"K  2pi/H",2*np.pi/HL,"s")
lP2=1.616255e-35**2; Lam=1.1056e-52; print("g^2=16pi G Lam/3 (Planck units)",16*np.pi*Lam*lP2/3)
