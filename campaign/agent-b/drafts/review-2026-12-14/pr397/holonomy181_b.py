# Agent B independent checks for LAW-0181 (requests in review.md "For B")
import numpy as np, itertools
rng=np.random.default_rng(181)
m=.1; b=2*np.arcsinh(m/2); a=4*b
print("a = 8 asinh(m/2) =",a, " 4b =",4*b)
# 1. one charged square: 4-site ring, complex scalar vs Grassmann, plaquette holonomy theta
def ring(theta):
    M=np.zeros((4,4),complex)
    for i in range(4):
        M[i,i]=2*np.cosh(b); M[i,(i+1)%4]-=np.exp(1j*theta/4); M[(i+1)%4,i]-=np.exp(-1j*theta/4)
    return M
for th in [0,.7,2.1,np.pi]:
    d=np.linalg.det(ring(th)).real
    print("theta %.2f det %.12f  2cosh a-2cos th %.12f"%(th,d,2*np.cosh(a)-2*np.cos(th)))
th=np.linspace(0,2*np.pi,4096,endpoint=False)  # grid from 0 so FFT phases are not shifted
for name,w in [("boson 1/det",1/(2*np.cosh(a)-2*np.cos(th))),("fermion det",2*np.cosh(a)-2*np.cos(th))]:
    c=np.fft.fft(w).real/len(th)
    print(name,"Fourier n=0..3:",np.round(c[:4]/c[0],9),"min coeff",c.min()/c[0])
print("boson ratio c1/c0 =",np.exp(-a))
# 2. linear electric transfer and a loop shift: T_E U_p T_E^-1 = exp(-a*D) U_p, D=sum_l |E_l+s_l|-|E_l|
s=[1,1,-1,-1]
cnt={}
R=range(-3,4)
for E in itertools.product(R,repeat=4):
    D=sum(abs(e+si)-abs(e) for e,si in zip(E,s))
    cnt[D]=cnt.get(D,0)+1
tot=sum(cnt.values())
print("plaquette shift exponents D over |E|<=3:",{k:cnt[k] for k in sorted(cnt)},"commuting fraction",cnt[0]/tot)
# all links nonzero and sgn curl-free => D=0 exactly
ok=all(sum(abs(e+si)-abs(e) for e,si in zip(E,s))==sum(si*np.sign(e) for e,si in zip(E,s)) for E in itertools.product([-3,-2,-1,1,2,3],repeat=4) if all(e+si!=0 or True for e,si in zip(E,s)))
print("identity D = sum s_l sgn(E_l) when no link at E=0:",ok)
# uniform background along the two links with opposite orientation (field direction), transverse links at 0
for F in [1,2,5]:
    E=[F,0,F,0]; s2=[1,1,-1,-1]  # links: x(+), y(+), x(-), y(-)
    D=sum(abs(e+si)-abs(e) for e,si in zip(E,s2))
    print("background F=%d in loop plane: D=%d (only transverse zero links resist)"%(F,D))
    E=[F,F,F,F]
    print("  all four links F=%d (curl-free sgn): D=%d -> loop commutes with electric transfer"%(F,sum(abs(e+si)-abs(e) for e,si in zip(E,s))))
# Electric stiffness = second difference of a|E|: zero for E0 != 0
for E0 in [0,1,3]:
    print("E0=%d second difference of a|E| = %.6f"%(E0,a*(abs(E0+1)-2*abs(E0)+abs(E0-1))))
print("variance-matched beta_face = 1/(cosh a -1) =",1/(np.cosh(a)-1))
# 3. Wilson determinant at nontrivial temporal holonomy, 4^4 lattice, m=.1, r=1
L=4; V=L**4
def idx(x): return ((x[0]%L)*L+(x[1]%L))*L*L+(x[2]%L)*L+(x[3]%L)
g=[np.array([[0,0,1,0],[0,0,0,1],[1,0,0,0],[0,1,0,0]],complex),
   np.array([[0,0,0,-1j],[0,0,-1j,0],[0,1j,0,0],[1j,0,0,0]]),
   np.array([[0,0,0,-1],[0,0,1,0],[0,1,0,0],[-1,0,0,0]],complex),
   np.array([[0,0,-1j,0],[0,0,0,1j],[1j,0,0,0],[0,-1j,0,0]])]
I4=np.eye(4)
def dirac(U,phi):
    D=np.zeros((4*V,4*V),complex)
    for x in itertools.product(range(L),repeat=4):
        i=idx(x); D[4*i:4*i+4,4*i:4*i+4]+=(m+4)*I4
        for mu in range(4):
            y=list(x); y[mu]+=1; j=idx(y)
            ph=U[mu][i]*(np.exp(1j*phi/L) if mu==0 else 1)
            if mu==0 and x[0]==L-1: ph=-ph   # antiperiodic in time
            D[4*i:4*i+4,4*j:4*j+4]+=-.5*(I4-g[mu])*ph
            D[4*j:4*j+4,4*i:4*i+4]+=-.5*(I4+g[mu])*np.conj(ph)
    return D
g5=g[0]@g[1]@g[2]@g[3]
for label,sig in [("smooth",.3),("rough",1.5),("random",None)]:
    signs=[];imag=[]
    for trial in range(4):
        if sig is None: U=[np.exp(2j*np.pi*rng.random(V)) for _ in range(4)]
        else: U=[np.exp(1j*sig*rng.standard_normal(V)) for _ in range(4)]
        for phi in [0,np.pi/2,np.pi]:
            sg,ld=np.linalg.slogdet(dirac(U,phi))
            signs.append(sg.real); imag.append(abs(sg.imag))
    print(label,"det phases real-part signs:",sorted(set(np.round(signs,6))),"max |imag phase|",max(imag))
