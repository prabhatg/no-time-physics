"""B check of LAW-0177 fan loops for SU(2), SU(3) by Weyl integration and characters.
psi = e^{-i th C} exp(i k Re tr U) on one fresh leg; c I = <psi|U_F|psi>; loop = |c|^2.
c = (1/d) sum_R sum_{R' in R x F} conj(b_R') b_R, b_R = a_R e^{-i th C_R}."""
import numpy as np
k=.5;th=np.pi/4
# SU(2): eigenvalues e^{+-i phi}, density (2/pi) sin^2 phi on [0,pi], chi_j = sin((2j+1)phi)/sin phi, n=2j
n_=4000;phi=(np.arange(n_)+.5)*np.pi/n_;wt=(2/np.pi)*np.sin(phi)**2*np.pi/n_
f=np.exp(1j*k*2*np.cos(phi))
chi=lambda n:np.sin((n+1)*phi)/np.sin(phi)
J=40;a={n:np.sum(wt*f*chi(n)) for n in range(J)}
b={n:a[n]*np.exp(-1j*th*(n/2)*(n/2+1)) for n in range(J)}
c=sum(np.conj(b[m])*b[n] for n in range(J-1) for m in (n-1,n+1) if 0<=m<J)/2
print('SU(2) loop',abs(c)**2,' A: .073940138311; norm check',sum(abs(v)**2 for v in a.values()))
# SU(3): torus angles, density |Delta|^2/(6 (2pi)^2)
G=96;t=2*np.pi*np.arange(G)/G;t1,t2=np.meshgrid(t,t,indexing='ij');t3=-t1-t2
z=np.exp(1j*np.stack([t1,t2,t3]))
Dl=(z[0]-z[1])*(z[0]-z[2])*(z[1]-z[2]);w=abs(Dl)**2/(6*G*G)
def chi3(p,q):
    l=[p+q+2,q+1,0]
    M=np.array([[z[j]**l[i] for j in range(3)] for i in range(3)])
    num=(M[0,0]*(M[1,1]*M[2,2]-M[1,2]*M[2,1])-M[0,1]*(M[1,0]*M[2,2]-M[1,2]*M[2,0])+M[0,2]*(M[1,0]*M[2,1]-M[1,1]*M[2,0]))
    return num/Dl
mask=abs(Dl)>1e-9
trF=z.sum(0);f3=np.exp(1j*k*trF.real)
P=14;A={};Cas=lambda p,q:(p*p+q*q+p*q+3*p+3*q)/3
for p in range(P):
    for q in range(P):
        ch=np.where(mask,chi3(p,q),0)
        A[(p,q)]=np.sum(w*f3*np.conj(ch))
B={R:A[R]*np.exp(-1j*th*Cas(*R)) for R in A}
c3=0
for (p,q),bR in B.items():
    for Rp in [(p+1,q),(p-1,q+1),(p,q-1)]:
        if Rp in B and min(Rp)>=0:c3+=np.conj(B[Rp])*bR
c3/=3
print('SU(3) loop',abs(c3)**2,' A: .023073250713; norm check',sum(abs(v)**2 for v in A.values()),'; Casimir F',Cas(1,0))
print('color proxy -log W/sqrt m at m=2, 2048:',-np.log(abs(c3)**2)/np.sqrt(2),-np.log(abs(c3)**2)/np.sqrt(2048),'(W itself is m-independent)')
