from apparatus import *
out=Path(sys.argv[1]);E=matter();g=gradient();rows=[];checks=[]
def falling(theta,grad,N):
    X=np.arange(-512,512);a=np.exp(-X*X/(4*24.**2));a=a/np.linalg.norm(a)
    r=a.astype(complex)/np.sqrt(2);l=r.copy();c,s=np.cos(theta),np.sin(theta)
    phase=np.exp(-1j*(1.3*theta)*grad*X)
    def kread(a,b):return np.angle(np.vdot(a[:-1],a[1:])+np.vdot(b[:-1],b[1:]))
    k0=kread(r,l)
    for _ in range(N):
        r,l=phase*np.roll(c*r-1j*s*l,1),phase*np.roll(c*l-1j*s*r,-1)
    return kread(r,l)-k0,np.dot(X,abs(r)**2+abs(l)**2),np.vdot(r,r).real-np.vdot(l,l).real
for p in load(out/"forecast.csv"):
    typ=p["material"];theta=E[typ];N=int(p["N"]);z=int(p["z"]);meas=p["measure"]
    if meas=="phase":
        px,py,y,vis=ramsey(theta,z*g,N);cent=rail=recoil=""
    else:
        y,cent,rail=falling(theta,z*g,N);px=py=vis="";recoil=-y
    err=y-float(p["energy_law"]);ei=y-float(p["inertial_law"]);en=y-float(p["nonuniversal_law"])
    key=f"{typ}/{meas}/{N}/{z}"
    rows.append(dict(material=typ,measure=meas,N=N,z=z,observed=y,energy_residual=err,
        inertia_residual=ei,nonuniversal_residual=en,Xplus=px,Yplus=py,contrast=vis,
        centroid=cent,rail_difference=rail,external_counter_impulse=recoil))
    check(checks,key+"/energy",abs(err),"<",1e-8)
    if z==0:check(checks,key+"/null",abs(y),"<",1e-9)
    if typ=="B" and meas=="phase" and z==8:
        check(checks,"inertial_rival_error",abs(ei),">",.004)
        check(checks,"nonuniversal_rival_error",abs(en),">",.05)
for typ in E:
    for N in (64,128):
        vals={r["z"]:r["observed"] for r in rows if r["measure"]=="impulse" and r["material"]==typ and r["N"]==N}
        check(checks,f"{typ}/{N}/reversal",abs(vals[-1]+vals[1]),"<",1e-9)
save(out/"readings.csv",rows);save(out/"checks.csv",checks)
import matplotlib
matplotlib.use("Agg");matplotlib.rcParams.update({"svg.hashsalt":"T37","svg.fonttype":"none"})
import matplotlib.pyplot as plt
fig,ax=plt.subplots(figsize=(7.1,3.25),layout="constrained")
rr=[r for r in load(out/"forecast.csv") if r["material"]=="B" and r["measure"]=="phase"]
for k,m in (("energy_law","o"),("inertial_law","x"),("nonuniversal_law","+")):
    ax.plot([float(r["z"]) for r in rr],[float(r[k]) for r in rr],marker=m,label=k)
ax.set(xlabel="Arm height difference (sites)",ylabel="B relative phase (rad)");ax.legend();fig.savefig(out/"figure.svg",metadata={"Date":None});plt.close(fig)
