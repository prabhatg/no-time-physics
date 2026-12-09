import json
import math
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

here=Path(__file__).resolve().parent
r=json.loads((here/"results.json").read_text())
f=json.loads((here/"forecasts.json").read_text())
s=json.loads((here/"design.json").read_text())
m=json.loads((here/"extraction.json").read_text())
fig,(a,b)=plt.subplots(1,2,figsize=(9.4,3.95),gridspec_kw={"width_ratios":[.86,1.35]})
a.errorbar([z["exponent"] for z in m["slope_fits"]],[1,0],
    xerr=[z["half_width"] for z in m["slope_fits"]],fmt="o",capsize=5,c="#24517a",label="Published 90% intervals")
for value,color in [(0,"#ad704b"),(.5,"#218563"),(1,"#ad704b")]:
    a.axvline(value,color=color,ls="--",lw=1.2,alpha=.8)
a.set(xlim=(-.08,1.08),ylim=(-.6,1.6),yticks=[0,1],yticklabels=["Outer","Inner"],xlabel="Temporal exponent",title="Fitted angular growth")
a.legend(loc="upper center",fontsize=7,frameon=False)
t=np.linspace(22081,79881,140)
def arc(tt,D): return s["arcsec_per_radian"]*np.sqrt(2*s["c_m_s"]*tt/(s["pc_m"]*D))
b.fill_between(t/3600,arc(t-2000,950),arc(t+2000,800),color="#9dcbc1",alpha=.45,label="Shared calibration range")
b.plot(t/3600,arc(t,870),color="#267366",label="870-pc thin sheet")
mids=[(z["start_s_from_trigger"]+z["end_s_from_trigger"])/7200 for z in f["outer_predictions"]]
b.scatter(mids,m["outer_approx_arcsec"],color="#152a3c",label="Published approximate endpoints",zorder=10)
b.set(xlabel="Hours since hard-burst trigger",ylabel="Outer-ring radius (arcsec)",title="A foreground sheet predicts the angular scale")
b.legend(frameon=False,loc="upper left",fontsize=7)
for ax in (a,b):
    ax.spines[["right","top"]].set_visible(False)
    ax.grid(axis="y",alpha=.13)
fig.tight_layout()
fig.savefig(here/"figure.png",dpi=145,metadata={"Software":"Matplotlib"})
