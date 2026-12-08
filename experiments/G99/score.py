from fractions import Fraction as F
from base import *
from apparatus import *
out=Path(sys.argv[1]); forecast={r["event"]:r for r in load(out/"forecast.csv")}
checks=[];rows=[];labels={}
for marker,(t,x) in MARKERS.items():
    for name,rate in (("A",3),("B",2)):
        u,v=raw(name,t,x)
        du,dv=u,v
        if name=="B" and max(u,v)>26:
            if u>v:du+=1
            else:dv+=1
        labels[name,marker]=(F(u,rate),F(v,rate))
        labels[name+"delay",marker]=(F(du,rate),F(dv,rate))
        rows.append(dict(event=marker,observer=name,oriented_u=u,oriented_v=v,emitted=min(u,v),
                         returned=max(u,v),biased_u=du,biased_v=dv))
        if name=="B":
            check(checks,marker+"_U",u,"=",F(forecast[marker]["B_u"]))
            check(checks,marker+"_V",v,"=",F(forecast[marker]["B_v"]))
save(out/"stamps.csv",rows)
intervals=[]
def interval(path,p,q):
    a,b=labels[path,p];c,d=labels[path,q]
    return (c-a)*(d-b)
for p,q in PAIRS:
    t,x=MARKERS[p];s,y=MARKERS[q]
    exact=(s-t)**2-(y-x)**2
    a,b,d=(interval(m,p,q) for m in ("A","B","Bdelay"))
    intervals.append(dict(pair=p+q,A=a,B=b,flat_chart=exact,with_bias_B=d))
    check(checks,p+q+"_A",a,"=",exact);check(checks,p+q+"_B",b,"=",exact)
save(out/"intervals.csv",intervals)
# Integrate the supported duration along the fixed x=8 clock, checking observer tubes.
flat=F(0);patched=F(0); minimum=None
for j in range(128):
    width=F(1,32); mid=16+(F(j)+F(1,2))*width
    flat+=width;patched+=2*width
    for name in ("A","B"):
        beta,gamma,arm=station(name)
        for xx in (beta*mid,beta*mid+arm/gamma):
            d=abs(xx-8); minimum=d if minimum is None else min(minimum,d)
check(checks,"observer_cavities_outside_patch",minimum,">",F(1,4))
check(checks,"fixed_support_duration_ratio",patched/flat,"=",2)
check(checks,"biased_interval_change",max(abs(r["B"]-r["with_bias_B"]) for r in intervals),">",0)
save(out/"conformal.csv",[dict(case="flat",supported_duration=flat,radar_interval=interval("B","P","Q")),dict(case="patch",supported_duration=patched,radar_interval=interval("B","P","Q"))])
save(out/"checks.csv",checks)
import matplotlib
matplotlib.use("Agg");matplotlib.rcParams.update({"svg.hashsalt":"G99','v1","svg.fonttype":"none"})
import matplotlib.pyplot as plt
fig,ax=plt.subplots(figsize=(7,3.1),layout="constrained");x=list(range(len(intervals)))
for by,dx,m in (("A",-.08,"o"),("B",.08,"x"),("with_bias_B",0,"+")):
    ax.scatter([i+dx for i in x],[float(r[by]) for r in intervals],label=by,marker=m)
ax.set(xticks=x,xticklabels=PAIRS,ylabel="Radar interval (tile²)");ax.legend();fig.savefig(out/"figure.svg",metadata={"Date":None});plt.close(fig)
assert all(r["passed"] for r in checks)
