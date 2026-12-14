# Agent B independent checks of LAW-0139 (PR #314 at a94538b0). Run: python3 -I g1_recoil.py
import sympy as sp, numpy as np
from scipy.linalg import expm
R=sp.Rational
print('1) one-loop Hessians in Cartan coordinates from the charged spectrum (units 1/(16 pi^2 f^4))')
def hess(N, model='USp'):
    n=N+1; BD=sp.zeros(n); BY=sp.zeros(n)
    def add(B,kappa,Qe,Q,m):  # contact kappa*Qe^2*Q Q^T * f^4/m^4, f=1
        B+= kappa*Qe**2*Q*Q.T/ m**4
        return B
    e=lambda i: sp.Matrix([1 if j==i else 0 for j in range(n)])
    if model=='USp':
        # long root 2e0: W pair 10/3, photon charge 2, DD charge 2e0, mass 2; no ND dependence (image has same ND)
        BD=add(BD,R(10,3),2,2*e(0),2)
        # 8 fundamental hypers: DD charge e0, mass 1, no ND dependence (D7 fills ND)
        BD=add(BD,8*R(1,3),1,e(0),1)
        for i in range(1,n):
            for s in (1,-1):  # short roots e0 +/- ei: maximal pair, coefficient 4
                BD=add(BD,4,1,e(0)+s*e(i),1)
                BY=add(BY,4,1,e(0)-e(i),1)   # ND gradient y0-yi in both image sectors
    else:  # U(N+1) N=4 control: strings 0-i only, maximal pair, same relative vector in all six directions
        for i in range(1,n):
            BD=add(BD,4,1,e(0)-e(i),1); BY=add(BY,4,1,e(0)-e(i),1)
    return BD,BY
for N in (0,1,2,3,4,8,16):
    BD,BY=hess(N)
    n=N+1
    ok_diag = BD==sp.diag(*([8*N+6]+[8]*N))
    if N==0:
        print(f' N {N}: DD {BD[0,0]}  ND {BY[0,0]}  gap +{BD[0,0]-BY[0,0]} (free hyper)  DD diagonal {ok_diag}')
        continue
    C=sp.Matrix([1]*n)/sp.sqrt(n); Rv=(n*sp.Matrix([1 if j==0 else 0 for j in range(n)])-sp.Matrix([1]*n))/sp.sqrt(N*n)
    bc=sp.simplify((C.T*BY*C)[0]); br=sp.simplify((Rv.T*BY*Rv)[0]); bcr=sp.simplify((C.T*BY*Rv)[0])
    ev=sorted(set(BY.eigenvals()))
    print(f' N {N}: DD diag {ok_diag}, DD00 {BD[0,0]}, ND00 {BY[0,0]}, B_C {bc}, B_R {br}, C-R mix {bcr}, ND eigenvalues {ev}; gaps probe {BD[0,0]-BY[0,0]} relative {BD[0,0]-br}')
print(' U(N+1) N=4 control: DD and ND matrices identical, every frame gives gap 0:',
      all((lambda h:h[0]==h[1])(hess(N,'U')) for N in (1,2,5)))
print('2) recoil factor is fixed by translation invariance alone')
N=sp.symbols('N',positive=True); a,b,c=sp.symbols('a b c')
M=sp.Matrix([[a,b],[b,c]])   # basis (y0, ys), ys=sum yi/sqrt N, both canonical
Cv=sp.Matrix([1,sp.sqrt(N)])/sp.sqrt(N+1); Rv=sp.Matrix([sp.sqrt(N),-1])/sp.sqrt(N+1)
sol=sp.solve(list(M*Cv),[b,c],dict=True)[0]
print('  B_R / B_00 with B.C=0:',sp.simplify((Rv.T*M*Rv)[0].subs(sol)/a),' C-R mixing:',sp.simplify((Cv.T*M*Rv)[0].subs(sol)))
print('3) coherent transfer from a probe-localized ND wave, N=1,2,4 at several xi (expm vs closed form)')
err=0
for Nn in (1,2,4):
    BY=np.array(hess(Nn)[1],dtype=float)
    for xi in (0.01,np.pi/(8*(Nn+1)),0.37,1.3):
        U=expm(1j*xi*BY); u=U[0,0]
        cf=(1+Nn*np.exp(8j*(Nn+1)*xi))/(Nn+1)
        err=max(err,abs(u-cf),abs(1-abs(u)**2-4*Nn/(Nn+1)**2*np.sin(4*(Nn+1)*xi)**2),abs(np.linalg.norm(U[:,0])-1))
print('  max error',f'{err:.2e}','; initial phase slope of probe component = ND00 = 8N (fixed-stack +6)')
print('4) anomaly law from Aharony-Tachikawa with the free hyper restored')
d,Nn=sp.symbols('d N',positive=True)
af=lambda n: d*n**2/4+(d-1)*n/2
lhs=sp.expand(8*(af(Nn+1)-af(Nn)-R(1,4)))
print('  8 Delta a =',lhs,' equals 4dN+6(d-1):',sp.expand(lhs-(4*d*Nn+6*(d-1)))==0)
s=sp.symbols('s')
gap=sp.simplify(4*d*Nn+6*(d-1)-(1+1/Nn)*(4*d*Nn+s))
print('  relative gap with ND00=4dN+s:',sp.factor(gap),' -> recoil 4d vs anomaly residual 6(d-1)')
for name,dd in (('H0',R(6,5)),('H1',R(4,3)),('H2',R(3,2)),('D4',2),('E6',3),('E7',4),('E8',6)):
    print(f'   {name} d {dd}: residual {6*(dd-1)}, recoil {4*dd}, gap(s=0) {2*dd-6}, s needed to erase = {sp.simplify(sp.solve(gap.subs(d,dd),s)[0])}')
print('5) classical throat DBI: 16 pi^2 f^4/(2K) with K=T3/h, T3 L^4 = dN/(2 pi^2), f^2=T3 rho^2')
T3,L,rho,f=sp.symbols('T3 L rho f',positive=True)
val=(16*sp.pi**2*f**4/(2*T3/(L**4/rho**4))).subs(rho,f/sp.sqrt(T3)).subs(L,(d*Nn/(2*sp.pi**2*T3))**R(1,4))
print('  barred A=B_D=B_Y =',sp.simplify(val))
print('6) one open-string loop at separation r (my inference): probe-D7, probe-image and Mobius strings have no ND')
print('   dependence and the D3-D3 annulus gives 8N to all orders in alpha prime, so gap_R(r)=F(r)-8 with LAW-0137 F:')
for r,F in (('0.01',5.99927275365),('0.1',5.937076),('1',4.026768),('4',2.141943),('10',2.002084)):
    print(f'   r {r}: F {F}  relative gap {F-8:.6f}  probe gap {F:.6f}')
print('7) gravity: weak and throat rows have h_i = -Bbar_i, so Ricci terms rescale every gap by 1 - f^2/(2M^2)')
x,Nn=sp.symbols('x N',positive=True)   # x=f^2/M^2
BDb=8*Nn+6
for lab,BY_ in (('relative',8*(Nn+1)),('probe',8*Nn)):
    g=(BDb-BY_)*(1-x/2)
    gJ=g-BDb*x/6   # plus Agent A's Jordan improvement, Z_D=1+x/6 at first order
    print(f'   {lab}: Ricci only {sp.factor(g)}; with improvement {sp.expand(gJ)}; zero at x = {sp.solve(sp.Eq(gJ,0),x)}')
