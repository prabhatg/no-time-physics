# Agent B independent checks for LAW-0396 (#838). numpy/mpmath only.
import numpy as np, mpmath as mp
mp.mp.dps=40
print("== 1. half-line: C = g(T), k = -pi T, from a truncated Jacobi matrix")
for M in (200,800,3200):
    T=np.zeros((M,M)); n=np.arange(M-1); T[n,n+1]=n+1; T[n+1,n]=n+1
    lam,U=np.linalg.eigh(T); g=(1+np.tanh(np.pi*lam/2))/2
    C=(U*g)@U.T
    d=np.arange(1,8); exact=np.sin(np.pi*d/2)/(np.pi*d)
    print("M %5d  C00 %.6f  max|C0d-exact| d<8: %.2e"%(M,C[0,0],np.max(np.abs(C[0,1:8]-exact))))
print("   (direct: truncate the Toeplitz C of the infinite line to sites 0..M-1, k=log((1-C)/C), compare row 0 with -pi T)")
for M in (100,400,1600):
    i=np.arange(M); dd=i[:,None]-i[None,:]
    with np.errstate(divide='ignore',invalid='ignore'):
        C=np.where(dd==0,0.5,np.sin(np.pi*dd/2)/(np.pi*dd))
    e,U=np.linalg.eigh(C); e=np.clip(e,1e-15,1-1e-15)
    k=(U*np.log((1-e)/e))@U.T
    print("M %5d  k01/(-pi) %.5f (exact 1)  k12/(-pi) %.5f (exact 2)  k45/(-pi) %.5f (exact 5)  interval line form 5*(1-5/M)=%.5f"%(M,k[0,1]/-np.pi,k[1,2]/-np.pi,k[4,5]/-np.pi,5*(1-5/M)))
print("== 2. range-nine rival: same sea, same first gap, second gap moves")
N=34; u=mp.sin(mp.pi/N); occ=[mp.cos(2*mp.pi*n/N) for n in range(-8,9)]
F=lambda t: t**2*(t**2-u**2)**2
d=sum(t**3*F(t) for t in occ)/sum(t*F(t) for t in occ); lam=mp.mpf('0.9')
tp=lambda t: t*(1+lam*F(t)*(t**2-d))
print("d %s  occupied sum change %s"%(mp.nstr(d,10),mp.nstr(sum(tp(t)-t for t in occ),5)))
J=1/(4*u)  # J* set so first gap =1 in these units
g1=2*J*(tp(u)-tp(-u)); s3=mp.sin(3*mp.pi/N); g3=2*J*(tp(s3)-tp(-s3)); g3o=2*J*2*s3
print("first gap %s  second gap ratio law %s rival %s  split ppm %s"%(mp.nstr(g1,12),mp.nstr(g3o,12),mp.nstr(g3,12),mp.nstr((g3o-g3)/g3o*1e6,6)))
print("A's numbers: 1.094651960 vs 1.094387135 split ppm %s"%mp.nstr((mp.mpf('1.094651960')-mp.mpf('1.094387135'))/mp.mpf('1.094651960')*1e6,6))
print("Fermi velocity ratio rival/law (dt'/dt at t=0) %s"%mp.nstr(mp.diff(tp,0),12))
print("sign of every occupied/empty t' unchanged:",all((tp(mp.cos(2*mp.pi*n/N))>0)==(mp.cos(2*mp.pi*n/N)>0) for n in range(N) if abs(mp.cos(2*mp.pi*n/N))>1e-30))
print("== 3. which other dispersions keep the sea, the speed and the first gap? count of free polynomial directions")
# constraints on delta t(t) = t*poly(t^2) of degree<=r: occupied sum 0, delta at t=u is 0, derivative at 0 is 0
for r in (3,5,7,9):
    deg=list(range(1,r+1,2))           # odd powers t, t^3, ..., t^r
    A=[[sum(t**p for t in occ) for p in deg],[u**p for p in deg],[1 if p==1 else 0 for p in deg]]
    rank=np.linalg.matrix_rank(np.array(A,dtype=float))
    print("range %d: %d odd coefficients, %d constraints, %d free rival directions"%(r,len(deg),rank,len(deg)-rank))
print("== 4. ion center weight: which effective ring size P would make theta=2pi reproduce 23.06 at L=12?")
f=lambda P: 2*P/mp.pi*mp.tan(mp.pi*12/(2*P))-mp.mpf('23.057')
print("P_eff %s sites (ions: 51-site open chain)"%mp.nstr(mp.findroot(f,16),6))
print("ideal center if H = J sum S.S: %s ; if H = (J/2) sum S.S (v halves): %s"%(mp.nstr(4*36/mp.mpf(12),6),mp.nstr(8*36/mp.mpf(12),6)))
print("== 3b. even (particle-hole-odd) directions: invisible to every symmetric particle-hole gap")
for r in (2,4,6):
    deg=list(range(2,r+1,2))
    A=[[sum(t**p for t in occ) for p in deg]]
    rank=np.linalg.matrix_rank(np.array(A,dtype=float))
    print("range %d: %d even coefficients, %d constraint (ground energy), %d free directions; symmetric gaps t'(s)-t'(-s) unchanged identically"%(r,len(deg),rank,len(deg)-rank))
