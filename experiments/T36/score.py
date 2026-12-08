from base import *
from model import *
out=Path(sys.argv[1]);theta,k,_=constants();rows=[];checks=[];motion=[]
# Separate hardware values verified by the inherited isolated calibrations.
hardware={"visit":2/3,"mass":5/4}
def evolve(case,tag,g,sign,track=False):
    z=initial();t=theta+(sign*g/2 if tag=="mass" else 0);c,s=np.cos(t),np.sin(t)
    M=[]
    for n,K in enumerate(drive(case),1):
        r,l=z
        z=np.stack([np.exp(-1j*K)*np.roll(c*r-1j*s*l,1),
                    np.exp(1j*K)*np.roll(c*l-1j*s*r,-1)])
        if tag=="visit":z*=np.exp(-sign*1j*g/2)
        if track and n in (N//2,N):
            q=2*np.pi*np.fft.fftfreq(L)
            P=np.fft.fft(z,axis=1)/np.sqrt(L)
            angles=q+K
            omega=np.arccos(np.clip(c*np.cos(angles),-1,1))
            zp=np.stack([np.exp(-1j*angles)*(c*P[0]-1j*s*P[1]),np.exp(1j*angles)*(c*P[1]-1j*s*P[0])])
            negative=(zp-np.exp(-1j*omega)*P)/(2j*np.sin(omega))
            M.append(dict(case=case,front=n,centroid=np.sum(X*abs(z)**2),in_gate=np.sum(abs(z[:,AP])**2),
                          opposite_band=np.vdot(negative,negative).real))
    return z,M
for case in ("home","smooth","abrupt","reverse_smooth"):
    z,tr=evolve(case,"mass",0,1,True);motion+=tr
for p in load(out/"forecast.csv"):
    case,tag,sample=p["case"],p["tag"],p["sample"];g=float(p["dial"])*hardware[tag]
    keep=AP if sample=="home_gate" else np.ones(L,bool)
    zm=evolve(case,tag,g,-1)[0][:,keep];zp=evolve(case,tag,g,1)[0][:,keep]
    accepted=(np.sum(abs(zm)**2)+np.sum(abs(zp)**2))/2
    px=np.sum(abs(zm+zp)**2)/(4*accepted)
    py=np.sum(abs(zm+1j*zp)**2)/(4*accepted)
    ov=complex(2*px-1,-(2*py-1))
    rate=-np.angle(ov)/(g*N)
    rows.append(dict(case=case,tag=tag,sample=sample,g=g,accepted=accepted,Xplus=px,Yplus=py,
        rate=rate,visibility=abs(ov),mass_adiabatic=float(p["adiabatic"]),lorentz=float(p["lorentz"])))
    key=f"{case}/{tag}/{sample}/{g:.5f}"
    check(checks,key+"/F",abs(ov-complex(float(p["re"]),float(p["im"]))),"<",1e-9)
    check(checks,key+"/acceptance",abs(accepted-float(p["accept"])),"<",1e-9)
    check(checks,key+"/local_return",accepted,">",.05)
lookup={(r["case"],r["front"]):r for r in motion}
check(checks,"smooth_excursion",abs(lookup["smooth",96]["centroid"]),">",10)
check(checks,"smooth_reunion",abs(lookup["smooth",192]["centroid"]),"<",12)
check(checks,"abrupt_mixing",abs(lookup["abrupt",96]["opposite_band"]-lookup["smooth",96]["opposite_band"]),">",.02)
gate=[r for r in rows if r["sample"]=="home_gate" and r["case"]=="smooth"]
check(checks,"tag_separation",max(r["rate"] for r in gate)-min(r["rate"] for r in gate),">",.04)
save(out/"readings.csv",rows);save(out/"motion.csv",motion);save(out/"checks.csv",checks)
import matplotlib
matplotlib.use('Agg');matplotlib.rcParams.update({"svg.hashsalt":"T36","svg.fonttype":"none"})
import matplotlib.pyplot as plt
fig,ax=plt.subplots(figsize=(7.2,3.4),layout="constrained");labs=["home","smooth","abrupt","reverse_smooth"]
for tag in ("visit","mass"):
    rr=[r for r in rows if r["tag"]==tag and r["sample"]=="home_gate" and r["g"]<.002]
    ax.scatter(labs,[r["rate"] for r in rr],label=tag,s=45)
ax.plot(labs,[r["lorentz"] for r in rr],"--",label="Lorentz (central mode)")
ax.set_ylabel("Accepted Ramsey rate / rest rate");ax.legend();fig.savefig(out/"figure.svg",metadata={"Date":None});plt.close(fig)
