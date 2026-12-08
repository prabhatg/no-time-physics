import csv
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

def data(name):
    with open(name+".csv") as f:
        return list(csv.DictReader(f))

fig,(a,b)=plt.subplots(1,2,figsize=(10.8,4.2),layout="constrained")
base=float(data("writer_results")[0]["pending_F_survival"])
t=np.linspace(0,12,401)
for L,color in [(12,"#284e71"),(24,"#338378")]:
    root=np.cos(np.pi*t/12)**(2*L)
    a.plot(t,100*(1-root*(1-base)),color=color,label=f"{L} bonds")
a.axhline(100*base,color="#8c5f40",linestyle=":",label="Unprotected writer")
a.set(xlabel="Delay after downstream trigger (model units)",ylabel="Old F preserved (%)",ylim=(0,104))
a.legend(frameon=False,loc="center")
rows=[r for r in data("encounter") if r["L"]=="12"]
for j,(n,color,label) in enumerate([(1,"#a75f43","1 stage"),(16,"#284e71","16 stages")]):
    q=[100*float(r["old_F_reference"]) for r in rows if int(r["stages"])==n]
    b.bar(np.arange(2)+(j-.5)*.32,q,.32,label=label,color=color)
b.set(xticks=[0,1],xticklabels=["Mean 6","Mean 12"],ylabel="Old F preserved (%)",
      xlabel="Next-carrier trigger law",ylim=(0,110))
b.legend(frameon=False,loc="upper center",bbox_to_anchor=(.5,-.17),ncol=2)
for axis in (a,b): axis.spines[["right","top"]].set_visible(False)
fig.savefig("G85_commit_and_echo.png",dpi=180)
