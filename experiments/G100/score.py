from apparatus import *
out=Path(sys.argv[1]);pred=load(out/"forecast.csv");rows=[];checks=[];known={}
for idx,(name,rho,g0,f,z,s,T) in enumerate(cases()):
    p=pred[idx]
    for dx,h in ((.1,.01),(.05,.005)):
        xgrid,ggrid=field(rho,g0,dx);start=np.array([z-s/2,z+s/2]);x=start.copy();v=np.zeros(2)
        Xsupport=0.;vs=0.
        for _ in range(round(T/h)):
            a=np.interp(x,xgrid,ggrid);x+=h*v+.5*h*h*a;v+=.5*h*(a+np.interp(x,xgrid,ggrid))
            Xsupport+=h*vs+.5*h*h*f;vs+=h*f
        disp=x-start-Xsupport
        rod=np.rint(disp*65536).astype(int)
        d=rod/65536;delta=d[1]-d[0]
        measure_k=(np.arccos(np.clip(1+delta/s,-1.,1.))/T)**2
        rows.append(dict(case=name,center=z,span=s,ticks=p["ticks"],dx=dx,h=h,rod_left=rod[0],rod_right=rod[1],left=d[0],right=d[1],
                  differential=delta,separation=s+delta,local_curvature=measure_k))
        key=f"{name}/{z}/{s}/{T}/{dx}"
        check(checks,key+"/endpoint_error",max(abs(d-np.array([float(p["left"]),float(p["right"])]))),"<",1/65536)
        check(checks,key+"/differential_error",abs(delta-float(p["differential"])),"<",1/65536)
        if rho:check(checks,key+"/focusing",delta,"<",0.)
        else:check(checks,key+"/differential_null",delta,"=",0.)
        if dx==.05:known[name,z,s,T]=d
for name,z,s,T in list(known):
    if name=="uniform":check(checks,f"support_equivalence/{z}/{s}/{T}",max(abs(known[name,z,s,T]-known["accelerated_support",z,s,T])),"<",1/65536)
check(checks,"held_tidal_signal",abs(np.diff(known["slab_high",1.25,4,4])[0]),">",.002)
save(out/"readings.csv",rows);save(out/"checks.csv",checks)
import matplotlib
matplotlib.use('Agg');matplotlib.rcParams.update({"svg.hashsalt":"G100","svg.fonttype":"none"})
import matplotlib.pyplot as plt
fig,ax=plt.subplots(figsize=(7,3.3),layout='constrained')
for name in ("uniform","accelerated_support","slab_low","slab_high"):
    rr=[r for r in rows if r["case"]==name and r["dx"]==.05 and r["center"]==1.25 and r["span"]==4]
    ax.plot([int(r["ticks"]) for r in rr],[r["differential"] for r in rr],marker='o',label=name)
ax.set(xlabel="Local A ticks after release",ylabel="Change in separation (tiles)");ax.legend(fontsize=8);fig.savefig(out/"figure.svg",metadata={"Date":None});plt.close(fig)
