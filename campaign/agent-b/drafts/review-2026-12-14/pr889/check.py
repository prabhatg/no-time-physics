"""Agent B replay of LAW-0418 (#889). Own code; reads only the Holometer public file A archived (holo.csv)."""
import sys, math, numpy as np, mpmath as mp
from scipy.integrate import quad
rng=np.random.default_rng(418)
print("== 1. One-layer covariances from a random signed rank-one tensor M = s n n^T")
N=400000; n=rng.normal(size=(N,3)); n/=np.linalg.norm(n,axis=1)[:,None]; s=rng.choice([-1,1],N)
C=s*1/3; Dx=s*n[:,0]**2; Dy=s*n[:,1]**2; Dz=s*n[:,2]**2
print(" var(link) %.4f (1/5)  var(clock) %.4f (1/9)  cov %.4f (1/9)"%(Dx.var(),C.var(),np.cov(Dx,C)[0,1]))
print(" single-link correlation %.5f vs sqrt5/3 = %.5f"%(np.corrcoef(Dx,C)[0,1],math.sqrt(5)/3))
print(" max |Dx+Dy+Dz-3C| = %.1e ; var(Dx-Dy) %.4f (4/15) ; cov(Dx-Dy, C) %.1e (0)"%(abs(Dx+Dy+Dz-3*C).max(),(Dx-Dy).var(),np.cov(Dx-Dy,C)[0,1]))
print("== 2. Restart contrast V_p = p[log^2 p + 2 Li2(1-p)] for the running-mean weight w(u) = -log u")
V=lambda p: p*(math.log(p)**2+2*float(mp.polylog(2,1-p)))
def Vnum(p):  # direct: || w - R_p w ||^2 with w=-log u
    f1=lambda u:(-math.log(u)+math.log(u/p))**2
    f2=lambda u:(-math.log(u)+math.log((u-p)/(1-p)))**2
    return quad(f1,0,p,limit=200)[0]+quad(f2,p,1,limit=200,points=[p])[0]
for p in (.25,.5,.75): print(" p=%.2f closed %.6f direct %.6f"%(p,V(p),Vnum(p)))
print(" V(.25)/V(.75) = %.4f (A: factor 2.09)"%(V(.25)/V(.75)))
ps=np.linspace(.001,.999,9981); vs=[V(p) for p in ps]; i=int(np.argmax(vs))
print(" max %.6f at p=%.4f (A: .9715946 at .2714031); mean over uniform p %.6f vs pi^2/6-1 = %.6f"%(vs[i],ps[i],quad(V,0,1,limit=200)[0],math.pi**2/6-1))
print("== 3. Randomized-split constant c = inf E[V]/var w (A: .596 <= c < .600)")
for n in (400,800,1600):
    e=np.linspace(0,1,n+1)
    # exact cell integrals of K(u,t): t>u part u/t^2, t<u part (1-u)/(1-t)^2
    K=np.zeros((n,n))
    for i in range(n):
        a,b=e[i],e[i+1]
        K[i,i+1:]=(b*b-a*a)/2*(1/e[i+1:-1]-1/e[i+2:])
        K[i,:i]=((1-a)**2-(1-b)**2)/2*(1/(1-e[1:i+1])-1/(1-e[:i]))
    h=1/n
    for i in range(n):
        K[i,i]=h-K[i].sum()           # rows of the cell operator sum to the cell measure (Markov)
    S=(K+K.T)/2/h                     # operator on cell averages, uniform measure
    P=np.eye(n)-1/n                    # centre
    lam=np.linalg.eigvalsh(P@S@P)
    print(" n=%d  top centred eigenvalue %.5f  -> c ~ %.5f"%(n,lam[-1],2*(1-lam[-1])))
print("== 4. Holometer 2016 public cross-spectrum, independent fit of A's template")
f,_,_,y,im,v=np.loadtxt(sys.argv[1],delimiter=',',comments='#').T
L=39.06; c=299792458.; tp=5.391247e-44
def Fabs2(x):
    re=quad(lambda u:-math.log(u)*math.cos(x*u),0,1,limit=400)[0]
    imv=quad(lambda u:-math.log(u)*math.sin(x*u),0,1,limit=400)[0]
    return re*re+imv*imv
X=np.array([8/15*tp*L**2*Fabs2(2*math.pi*1e6*fi*2*L/c) for fi in f])
w=1/v
A=(X*w*y).sum()/(X*w*X).sum(); sdA=1/math.sqrt((X*w*X).sum())
print(" diagonal-only weights: A = %.4f +- %.4f  (A's banded fit .1118 +- .1152); A=1 sits %.1f SD above"%(A,sdA,(1-A)/sdA))
print(" LIGO O4a bound A < 2.32e-7 means |g| < %.3e"%math.sqrt(2.3176e-7))
