import numpy as np
from scipy.optimize import brentq, minimize_scalar
from scipy.integrate import quad, cumulative_trapezoid
rng=np.random.default_rng(331)
print("== 1. Stiffness difference = Grueneisen-mismatch relaxation (general spectra)")
# two sectors, levels E_n(x)=e_n*exp(g_n x) with random per-level slopes (non-uniform scaling)
def sector(n):
    e=np.sort(rng.uniform(0,3,n)); g=rng.normal(0,1,n); return e,g
s1=sector(7); s2=sector(9); beta=0.8
def lev(s,x): return s[0]*np.exp(s[1]*x)
def gibbs(E,b):
    w=np.exp(-b*(E-E.min())); return w/w.sum()
def ent(p): p=p[p>0]; return -(p*np.log(p)).sum()
p1=gibbs(lev(s1,0),beta); p2=gibbs(lev(s2,0),beta)
S1,S2=ent(p1),ent(p2)
def bS(s,S,x):  # inverse temperature giving entropy S at strain x
    return brentq(lambda b: ent(gibbs(lev(s,x),b))-S,1e-6,50)
def Esep(x):
    return sum((gibbs(lev(s,x),bS(s,S,x))*lev(s,x)).sum() for s,S in ((s1,S1),(s2,S2)))
def Eshared(x):
    E1,E2=lev(s1,x),lev(s2,x)
    def tot(b): return ent(gibbs(E1,b))+ent(gibbs(E2,b))-S1-S2
    b=brentq(tot,1e-6,50)
    return (gibbs(E1,b)*E1).sum()+(gibbs(E2,b)*E2).sum()
def Epop(x): return (p1*lev(s1,x)).sum()+(p2*lev(s2,x)).sum()
h=1e-3
K=lambda f:(f(h)+f(-h)-2*f(0))/h**2
Kp,Ks,Kj=K(Epop),K(Esep),K(Eshared)
# Grueneisen z_i = dlnT/dx at fixed S_i ; v_i = energy variance
def z(s,S): return -(np.log(bS(s,S,h))-np.log(bS(s,S,-h)))/(2*h)
def var(s): E=lev(s,0);p=gibbs(E,beta); return (p*E*E).sum()-(p*E).sum()**2
v1,v2=var(s1),var(s2); z1,z2=z(s1,S1),z(s2,S2)
pred=beta*v1*v2/(v1+v2)*(z1-z2)**2
print(f"Kpop {Kp:.6f} Ksep {Ks:.6f} Kshared {Kj:.6f}")
print(f"Ksep-Kshared {Ks-Kj:.6e}  formula beta v1v2/(v1+v2)(z1-z2)^2 {pred:.6e}  ratio {(Ks-Kj)/pred:.5f}")
print("== 2. Two-gap control")
p=np.exp(-1)/(1+np.exp(-1)); q=np.exp(-np.sqrt(2))/(1+np.exp(-np.sqrt(2)))
v=p*(1-p); w=2*q*(1-q); print(f"4vw/(v+w) {4*v*w/(v+w):.6f}  half {2*v*w/(v+w):.6f} (A: K_pop +.242003, K_shared -.242003 by designed support)")
print("== 3. Independent everpresent-count distance fit")
D=np.loadtxt('../w703/campaign/agent-a/studies/LAW-0331/bao.dat')
SN=np.loadtxt('../w703/campaign/agent-a/studies/LAW-0331/sn.dat')
SC=np.loadtxt('../w703/campaign/agent-a/studies/LAW-0331/sncov.dat').reshape(len(SN),len(SN))
zb=D[:,0]; yb=np.log(D[:,1]/D[:,3]); rM=D[:,2]/D[:,1]; rH=D[:,4]/D[:,3]
vb=rM**2+rH**2-2*D[:,5]*rM*rH
zs=SN[:,0]; ms=SN[:,1]; Cs=SC.copy()
# past-cone 4-volume for flat Om=.30 matter+Lambda, Hubble units
Omr=0.30
lna=np.linspace(np.log(1/(1+np.exp(18))),0,200001); a=np.exp(lna)
H=np.sqrt(Omr*a**-3+1-Omr)
t=cumulative_trapezoid(1/H,lna,initial=0)+ (2/3)/np.sqrt(Omr)*a[0]**1.5
eta=cumulative_trapezoid(1/(a*H),lna,initial=0)+2*np.sqrt(a[0]/Omr)
dt=1/H  # dt/dlna
def Vof(i):
    integrand=a[:i+1]**3*(eta[i]-eta[:i+1])**3*dt[:i+1]
    return 4*np.pi/3*np.trapezoid(integrand,lna[:i+1])
zz=1/a-1
nodes=np.concatenate([np.linspace(0,2.4,121)[1:],[2.5,3,4,6,10]])
idx=[np.argmin(abs(zz-zn)) for zn in nodes]
V0=Vof(len(a)-1); qn=np.array([V0/Vof(i)-1 for i in idx])
print("q at DESI z:",np.round(np.interp(zb,nodes,qn),3), "(A: 5.217 10.544 21.440 60.398 89.125 490.10)")
def model(Om):
    zg=np.linspace(0,2.4,2401); E=np.sqrt(Om*(1+zg)**3+1-Om)
    chi=cumulative_trapezoid(1/E,zg,initial=0)
    yB=np.log(np.interp(zb,zg,E*chi)); mS=5*np.log10((1+zs)*np.interp(zs,zg,chi))
    # linear response to delta at nodes (piecewise-linear hat basis)
    nb=len(nodes); RB=np.zeros((len(zb),nb)); RS=np.zeros((len(zs),nb))
    for k in range(nb):
        hat=np.interp(zg,nodes,np.eye(nb)[k],left=0,right=0)
        if k==0: hat=np.interp(zg,np.r_[0,nodes],np.r_[1,np.eye(nb)[k]])*0+np.interp(zg,nodes,np.eye(nb)[k])
        dchi=cumulative_trapezoid(-hat/(2*E**3),zg,initial=0)
        RB[:,k]=np.interp(zb,zg,hat/(2*E**2))+np.interp(zb,zg,dchi)/np.interp(zb,zg,chi)
        RS[:,k]=5/np.log(10)*np.interp(zs,zg,dchi)/np.interp(zs,zg,chi)
    return yB,mS,RB,RS
G=np.minimum.outer(qn,qn)
def dev(Om,A):
    yB,mS,RB,RS=model(Om)
    R=np.vstack([RB,RS]); Cobs=np.zeros((46,46)); Cobs[:6,:6]=np.diag(vb); Cobs[6:,6:]=Cs
    C=Cobs+A*A*R@G@R.T
    r=np.r_[yb-yB,ms-mS]; u=np.r_[np.zeros(6),np.ones(40)]
    Ci=np.linalg.inv(C); off=(u@Ci@r)/(u@Ci@u); r=r-off*u
    return r@Ci@r+np.linalg.slogdet(C)[1]-np.linalg.slogdet(Cobs)[1]
res=minimize_scalar(lambda O:dev(O,0),bounds=(.2,.4),method='bounded')
print(f"flat LCDM Om {res.x:.6f} deviance {res.fun:.4f} (A: .298139, 45.467)")
for A in (0.02,0.05,0.0703,0.11,0.2,0.4,0.7):
    r=minimize_scalar(lambda O:dev(O,A),bounds=(.15,.45),method='bounded')
    print(f"A {A:.4f} profiled Om {r.x:.4f} deviance {r.fun:.3f} delta {r.fun-res.fun:+.3f}  at Om=.298139: {dev(.298139,A):.3f}")
# endpoint: conditioned process; required present dark energy 1-Om relative to unconditioned sd A*sqrt(qmax)?
