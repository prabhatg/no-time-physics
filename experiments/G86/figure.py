import csv
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

def data(name):
    with open(name+".csv") as stream:
        return list(csv.DictReader(stream))

r=data("records")
fig,(a,b)=plt.subplots(1,2,figsize=(10.4,4.4),layout="constrained")
for j,(n,color) in enumerate([(2,"#ba694a"),(14,"#2d6384")]):
    q=[next(float(x["commit"]) for x in r if x["packet"]=="reference" and
            int(x["token_sites"])==n and float(x["barrier"])==V and x["armed"]=="True" and
            x["writer"]=="True" and x["gate"]=="180.0" and x["port"]=="reflected")
       for V in (0.,2.,8.)]
    a.bar(np.arange(3)+(j-.5)*.32,100*np.array(q),.32,color=color,label=f"{n} receiver modes")
a.set(xticks=np.arange(3),xticklabels=["0","2","8"],ylim=(0,103),xlabel="Downstream barrier strength",
      ylabel="Reflected and committed (% of launches)")
a.legend(frameon=False)
s=data("separation")
for j,(V,color) in enumerate([(0.,"#61815c"),(8.,"#6b4c7d")]):
    early=[x for x in s if float(x["barrier"])==V and x["gate"]=="90.0"][0]
    late=[x for x in s if float(x["barrier"])==V and x["gate"]=="230.0"][0]
    q=[float(early["commit"]),float(late["reflected_commit"]),float(late["transmitted_commit"])]
    b.bar(np.arange(3)+(j-.5)*.31,100*np.array(q),.31,label=f"Barrier {V:g}",color=color)
b.set(xticks=np.arange(3),xticklabels=["Early commit", "Late reflected", "Late transmitted"],
      ylim=(0,105),ylabel="Probability (% of launches)")
b.legend(frameon=False,loc="upper center",ncol=2)
for ax in (a,b):ax.spines[["top","right"]].set_visible(False)
fig.savefig("G86_reflected_commit.png",dpi=180)
