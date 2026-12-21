"""Agent B checks for LAW-0389 (#823). Independent code; numpy + mpmath."""
import numpy as np, mpmath as mp
mp.mp.dps=30
# 1. balanced b-ary merger tree, leaf-uniform port: equals free chain with a = 1/sqrt(b)
def tree_G(b,D,z):
    # nodes by level 0 (leaves) .. D (root); build adjacency
    levels=[]; idx=0
    for j in range(D+1):
        n=b**(D-j); levels.append(list(range(idx,idx+n))); idx+=n
    N=idx; Lap=np.zeros((N,N))
    for j in range(D):
        for k,c in enumerate(levels[j]):
            p=levels[j+1][k//b]; Lap[c,c]+=1; Lap[p,p]+=1; Lap[c,p]-=1; Lap[p,c]-=1
    M=Lap/b
    c=np.zeros(N); c[levels[0]]=1/np.sqrt(len(levels[0]))
    return c@np.linalg.solve(z*np.eye(N)+M,c), N
def chain_G(a,n,z):
    Q=np.zeros((n-1,n))
    for j in range(n-1): Q[j,j+1]=1; Q[j,j]=-a
    M=Q.T@Q; e=np.zeros(n); e[0]=1
    return e@np.linalg.solve(z*np.eye(n)+M,e)
for b,D in ((2,6),(3,4),(4,4)):
    for z in (0.3,2.0):
        tg,N=tree_G(b,D,z); cg=chain_G(1/np.sqrt(b),D+1,z)
        print('1 b=%d D=%d (N=%d) z=%.1f tree %.12f chain a=1/sqrt(b) %.12f'%(b,D,N,z,tg,cg))
print('1 continuum weight a^2/(1-a^2) = 1/(b-1): b=2 %s b=3 %s b=4 %s'%(1/(2-1),1/(3-1),1/(4-1)))
# 2. Hankel moment determinant = a^{n(n-1)}
a=0.5
for n in (3,5,7):
    N=40; Q=np.zeros((N-1,N))
    for j in range(N-1): Q[j,j+1]=1; Q[j,j]=-a
    M=Q.T@Q; e=np.zeros(N); e[0]=1
    mu=[e@np.linalg.matrix_power(M,k)@e for k in range(2*n-1)]
    H=np.array([[mu[i+j] for j in range(n)] for i in range(n)])
    print('2 n=%d det H %.6e  a^(n(n-1)) %.6e'%(n,np.linalg.det(H),a**(n*(n-1))))
# 3. emission/absorption kinematics, E=12 G=10 m=1
E,G,m=12.0,10.0,1.0
we=(E*E-G*G+m*m)/(2*E); wa=(E*E-G*G-m*m)/(2*G)
print('3 omega_e %.4f recoil %.4f omega_a %.4f detuning %.4f formula %.4f'%(we,E-we-G,wa,wa-we,(E+G)*((E-G)**2-m*m)/(2*E*G)))
# 4. force-difference maximum and the cut excess
sm,sp=mp.mpf('.25'),mp.mpf('2.25')
nu=lambda s: mp.sqrt((sp-s)*(s-sm))/(2*mp.pi*s*mp.mpf('.75'))
G1=(mp.sqrt(mp.mpf('2.25')**2-1)-mp.mpf('.25'))/(2*mp.mpf('.75'))
r1=3*(G1-1); A=r1/(4*(2*r1-1)); B=A-mp.mpf(5)/4
u,v=sorted(mp.polyroots([1,-A,B])); w=(v-1)/(v-u)
Qs=lambda R: mp.quad(lambda s: nu(s)*(1+R*mp.sqrt(s))*mp.e**(-R*mp.sqrt(s)),[sm,1,sp])
Qr=lambda R: (w*(1+R*mp.sqrt(u))*mp.e**(-R*mp.sqrt(u))+(1-w)*(1+R*mp.sqrt(v))*mp.e**(-R*mp.sqrt(v)))/3
Rmax=mp.findroot(lambda R: mp.diff(lambda x: Qs(x)-Qr(x),R),(mp.mpf(5),mp.mpf(6.5)),solver='anderson')
print('4 max force difference at R = %s: %s of Newton'%(mp.nstr(Rmax,7),mp.nstr(Qs(Rmax)-Qr(Rmax),7)))
cut=lambda S: 2*mp.quad(lambda s: (1-s/S)*nu(s),[sm,S])
print('4 cut excess I-1 at S=0.5: %s'%mp.nstr(cut(mp.mpf('.5')),6))
# onset exponent: band (S-.25)^(5/2) vs a single pole (S-s0)^1
for d in (mp.mpf('1e-2'),mp.mpf('1e-3')):
    print('4 predicted onset coefficient 8(8 sqrt2/(3 pi))/(15*.25) = %s'%mp.nstr(8*(8*mp.sqrt(2)/(3*mp.pi))/(15*mp.mpf('.25')),6)) if d==mp.mpf('1e-2') else None
    print('4 band onset: I-1 at S=.25+%s is %s; ratio to (dS)^2.5 = %s'%(d,mp.nstr(cut(sm+d),6),mp.nstr(cut(sm+d)/d**2.5,6)))
print('4 a pole of weight w0 at s0 gives I-1 = 2 w0 (1 - s0/S): linear onset')
# 5. Lee attractive crossing for +1/3 between 56 um (.350) and 63 um (.251)
x=mp.e**(mp.log(56)+(mp.log(mp.mpf(1)/3)-mp.log(.350))*(mp.log(63)-mp.log(56))/(mp.log(.251)-mp.log(.350)))
print('5 +1/3 crossing log-log %s um'%mp.nstr(x,6))
# 6. DESI: survival fraction and its weight in the verdict
surv=49348/131072
print('6 surviving histories %.4f; upper ratio .01185 -> odds >= %.1f; survival-conditioned .01185/%.4f = %.4f -> odds >= %.1f'%(surv,1/.01185,surv,.01185/surv,surv/.01185))
