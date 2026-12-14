"""Agent B independent checks of LAW-0166 (PR #363). Own code: numpy floats/SVD, scipy-free RK4, mpmath-free."""
import csv, numpy as np, itertools, math
D='/home/claude/scratch/c363/repo/campaign/agent-a/studies/LAW-0166/'
from fractions import Fraction as F
z3=np.exp(2j*np.pi/3)
def val(a,b): return float(F(a))+float(F(b))*z3
rows=lambda s:list(csv.DictReader(open(D+s+'.csv')))
Y={};dY={}
for r in rows('dirac'): Y.setdefault(r['tensor'],np.zeros((3,3),complex))[int(r['row']),int(r['col'])]=val(r['a'],r['b'])
names=[t['motion'] for t in rows('threshold') if t['dDelta']=='0'][10:]
for r in rows('jets'):
    if r['direction'] in names:
        dY[r['block'],r['direction']]=np.array([[val(r[f'dY{i}{j}_a'],r[f'dY{i}{j}_b']) for j in range(3)] for i in range(3)])
print("== 1. Flavor tangent ranks (own SVD) ==")
def ahgens():
    g=[]
    for i in range(3):
        m=np.zeros((3,3),complex); m[i,i]=1j; g.append(m)
    for i,j in itertools.combinations(range(3),2):
        m=np.zeros((3,3),complex); m[i,j]=1; m[j,i]=-1; g.append(m)
        m=np.zeros((3,3),complex); m[i,j]=1j; m[j,i]=1j; g.append(m)
    return g
G=ahgens(); Z=np.zeros((3,3),complex)
def rvec(m): return np.concatenate([m.real.ravel(),m.imag.ravel()])
def system(blocks):
    species=sorted({b[0] for b in blocks}|{b[1] for b in blocks})
    Bc=[]
    for s in species:
        for g in G:
            Bc.append(np.concatenate([rvec((g@Y[k] if k[0]==s else Z)+(Y[k]@g if k[1]==s else Z)) for k in blocks]))
    Tc=[]
    for d in names:
        for fac in (1,1j*np.sqrt(3)):
            Tc.append(np.concatenate([rvec(fac*dY[k,d]) for k in blocks]))
    return np.array(Bc).T,np.array(Tc).T
def rk(A,tol=1e-9):
    s=np.linalg.svd(A,compute_uv=False); return int((s>tol*s[0]).sum()), s
for lab,bl in (('quark',['Qu','Qd']),('lepton',['Le','LN']),('both',['Qu','Qd','Le','LN'])):
    B,T=system(bl); rb,_=rk(B); rt,_=rk(T); rj,sj=rk(np.hstack([B,T]))
    print(f"{lab}: rank B {rb}, rank T {rt}, joined {rj}, surviving {T.shape[1]+rb-rj}; smallest kept / largest dropped sv of joined: {sorted(sj)[::-1][rj-1]:.3e} / {(sorted(sj)[::-1][rj] if rj<len(sj) else 0):.3e}")
print("== 2. Two-axion construction (27,1),(29,1) ==")
A=math.log((2e25)**4/2.5e-11); print("A =",A)
def F2(u): return (29+u)**2/(8*A*A)*(1+729/u**2+676/(1+u)**2)
lo,hi=1.0,2.0
assert F2(lo)>1>F2(hi)
for _ in range(200):
    m=(lo+hi)/2; (lo,hi)=(m,hi) if F2(m)>1 else (lo,m)
u=(lo+hi)/2; t1=A/(2*math.pi*(29+u)); t2=u*t1
print(f"F(u=1)={math.sqrt(F2(1)):.5f}; F=1 at u={u:.11f}; t1={t1:.5f} t2={t2:.5f}")
# direct metric check
def norm2(w,t1,t2): return 0.5*((w[0]/t1)**2+(w[1]/t2)**2+((w[0]+w[1])/(t1+t2))**2)
v=(1,-27); print("trough q_h.v =",27*1+1*(-27),"; light q_l.v =",29-27, "; f =",math.sqrt(norm2(v,t1,t2))/(2*math.pi*2))
k=next(k for k in range(1,10) if (k*v[0]-k*v[1])%3==0); print("first closed multiple",k,"-> cycles",k*2)
print("heavy/light amplitude ratio exp(2pi*(29-27)t1)... heavy action - light action =",2*math.pi*(27*t1+t2)-A,"(heavy is LOWER action, i.e. heavier coefficient) ratio e^",2*math.pi*2*t1)
print("g_s^2 with t^3 -> t1*t2*(t1+t2)/2:",t1*t2*(t1+t2)/2/75)
# charges that must be absent: nonnegative q with action < A, other than the two used and multiples
S=lambda q:2*math.pi*(q[0]*t1+q[1]*t2)
low=[(a,b) for a in range(0,60) for b in range(0,60) if (a,b)!=(0,0) and S((a,b))<A]
print("nonnegative sphere charges with action below A:",len(low),"; smallest action",min(S(q) for q in low),"at",min(low,key=S))
print("enhancement of primitive (1,0) over light term: e^(A-S) = 10^%.1f"%((A-S((1,0)))/math.log(10)))
print("== 3. Hilltop amplification ==")
y0=math.atanh(math.sqrt(0.7))
for Fv,b in ((0.005,1),(0.005,0.5),(0.00475734,1),(0.00475734,0.5)):
    kap=math.sqrt(1+4*b/(3*Fv*Fv))
    lg=(kap*y0+math.log1p(-math.exp(-2*kap*y0))-math.log(2)-math.log(kap*math.sinh(y0)))/math.log(10)
    print(f"F={Fv} b={b}: kappa={kap:.3f} log10 G={lg:.3f}")
print("== 4. Trial w0, wa (own RK4 of LAW-0165 frozen trial) ==")
Om,Or,Bh=0.3,9e-5,0.7
def run(C,N):
    x0=math.log(1/1100.); h=-x0/N
    def f(x,y):
        th,p=y; a=math.exp(x)
        rho=3*(Om*a**-3+Or*a**-4)+0.5*p*p+3*Bh*(1-math.cos(th))+C
        H=math.sqrt(rho/3); return np.array([p/H,(-3*H*p-3*Bh*math.sin(th))/H]),H
    y=np.array([math.pi/2,0.]); x=x0; tr=[]
    for i in range(N):
        k1,H=f(x,y);tr.append((x,y[0],y[1],H));k2,_=f(x+h/2,y+h/2*k1);k3,_=f(x+h/2,y+h/2*k2);k4,_=f(x+h,y+h*k3)
        y=y+h/6*(k1+2*k2+2*k3+k4); x+=h
    _,H=f(x,y); tr.append((x,y[0],y[1],H)); return np.array(tr),H
lo,hi=0.,.5
for _ in range(45):
    C=(lo+hi)/2; _,H=run(C,6000); (lo,hi)=(C,hi) if H<1 else (lo,C)
tr,H=run((lo+hi)/2,40000); C=(lo+hi)/2
x,th,p=tr[:,0],tr[:,1],tr[:,2]; a=np.exp(x)
K=0.5*p*p; V=3*Bh*(1-np.cos(th)); w=(K-V-C)/(K+V+C)
i=len(a)-1; dwda=(3*w[i]-4*w[i-1]+w[i-2])/(a[i]-a[i-2])
print(f"w0={w[-1]:.5f}, wa=-dw/da at a=1: {-dwda:.5f}; w never below -1: {bool((w>=-1-1e-12).all())}")
print("== 5. Ledger precision ==")
print("10% test on squared ratio C(n1)/C(n2) with two slopes each squared: sigma=0.1/(2*sqrt2) =",0.1/(2*math.sqrt(2)))
