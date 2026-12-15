"""B checks of LAW-0178: stability threshold as a Courant bound, induced face action,
heat Jensen bound, 2D Wilson loops, static square, selection control, hidden-singlet census."""
import numpy as np, sympy as sp, itertools, mpmath as mp
from scipy.special import j0, exp1
# 1. return map per transverse mode: P(w)=1-2cw+w^2, c=1-2Bt/I; t in [0,3/4]
for BI in (1,4/3,1.34,2,4):
    worst=max(max(abs(np.roots([1,-2*(1-2*BI*t),1]))) for t in np.linspace(0,.75,301))
    print(f'B/I={BI}: largest |root w| over band {worst:.6f}  ({"stable" if worst<=1+1e-9 else "growing"})')
print('N=2 (B=2,I=1) corner roots',np.roots([1,4,1]),' A: -2+sqrt3 =',-2+np.sqrt(3))
print('Yee/leapfrog form: sin^2(w/2) = (B/4I) sum sin^2(k/2); CFL 3*(B/4I)<=1 -> B/I<=4/3; light speed sqrt(B/I)/2 sites per return; I=B gives 1/2, bound 1/sqrt3 =',1/np.sqrt(3))
k=1e-3;w=np.arccos(1-2*(np.sin(k/2)**2)/4);print(' small-k speed at I=B:',w/k)
# 2. induced face action
r=2-np.sqrt(3);phi=np.linspace(-3,3,13)
lhs=np.log(np.abs(np.prod([1-r**.25*np.exp(1j*(phi+2*np.pi*m)/4) for m in range(4)],axis=0))**2/(1-r)**2)
print('2. max |log det ratio - log(2-cos phi)| =',np.max(abs(lhs-np.log(2-np.cos(phi)))))
x=sp.symbols('x');print('   series',sp.series(sp.log(2-sp.cos(x)),x,0,6),'; rival',sp.series(sp.log(1+(1-sp.cos(2*x))/4),x,0,6))
# 3. heat Jensen bound
f=lambda X:exp1(-np.log(X))
print('3. f(.99)=E1(-ln .99) =',f(.99),'(A: 4.0329587); convexity f\'=1/(-ln x) increasing')
c=mp.findroot(lambda D:mp.e1(-mp.log(D))-1,0.7);print('   ceiling at -2C=1:',c,'(A: about .76741)')
# 4. 2D Wilson loops by Weyl integration
n=4000;ph=(np.arange(n)+.5)*np.pi/n;wt=(2/np.pi)*np.sin(ph)**2*np.pi/n;ch=2*np.cos(ph)
print('4. SU(2) u =',np.sum(wt*ch*(1+2*ch/8))/2,'(1/8)')
G=120;tg=2*np.pi*np.arange(G)/G;t1,t2=np.meshgrid(tg,tg,indexing='ij');zz=np.exp(1j*np.stack([t1,t2,-t1-t2]))
D=(zz[0]-zz[1])*(zz[0]-zz[2])*(zz[1]-zz[2]);W=abs(D)**2/(6*G*G);chF=zz.sum(0)
print('   SU(3) u =',(np.sum(W*chF*(1+2*chF.real/8))/3).real,'(1/24); 16x16 -log =',256*np.log(24),'(A 813.5818)')
# 5. static square, single triangle control
E=lambda th,J:2*J*(1-np.cos(th/4))
print('5. square energy J=1 at pi/2:',E(np.pi/2,1),'(.152240935); J=8:',E(np.pi/2,8),'vs log 2',np.log(2))
p=.5;print('   triangle control p=1/2:',1-j0(p*p)**2,p**3*(1-j0(1/p)**2),'(A .030886, .118734)')
# 6. hidden singlet census: D(y), P(y), y=1..4, up to 8 fields; ratio 12Q/(5n) vs 98.4
fields=[('D',y) for y in range(1,5)]+[('P',y) for y in range(1,5)]
pass1=pass01=0;Wband=[]
for nf in range(1,9):
    for combo in itertools.combinations_with_replacement(fields,nf):
        Q=sum(y*y*(4 if t=='D' else 1) for t,y in combo);ratio=12*Q/(5*nf)
        if abs(ratio/98.4-1)<=.01:
            pass1+=1;pass01+=abs(ratio/98.4-1)<=.001
            Wband+=[(nf,N) for N in range(1,200) if abs(2*nf*N/(24*np.pi)-1)<=.01]
print(f'6. multisets through 8 fields passing ratio at 1%: {pass1}, at 0.1%: {pass01} (A: 45, 9); any also within 1% of Newton W=24pi: {Wband}')
print('   SM matter copies W=49N-48 near 24pi:',[(N,49*N-48) for N in (1,2,3)])
