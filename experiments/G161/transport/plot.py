"""Make the transport and local readout comparison from exported measurements."""
import csv
from pathlib import Path
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

root = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent
modes = [r for r in csv.DictReader((root/"modes.csv").open()) if r["mode"]=="1"]
sites = np.array([int(r["sites"]) for r in modes])
tau = np.array([float(r["tau_sweeps"]) for r in modes])
error = [float(r["tau_sweeps"])*float(r["standard_error"])/
         abs(float(r["ratio"])*np.log(float(r["ratio"]))) for r in modes]
clocks = list(csv.DictReader((root/"clock.csv").open()))
particles = np.array([int(r["particles"]) for r in clocks])
reading = [float(r["relative_reading_after_half_fill_calibration"]) for r in clocks]
matplotlib.rcParams.update({"svg.hashsalt":"G161-transport","font.size":10})
fig,(left,right) = plt.subplots(1,2,figsize=(8.2,3.5),layout="constrained")
left.plot(sites, sites**2/(4*np.pi**2),color="#375d82",label="Diffusion benchmark")
left.plot(sites, tau[0]*sites/sites[0],":",color="#b85b32",label="Ballistic scaling at N=16")
left.errorbar(sites,tau,yerr=error,fmt="o",color="#101820",label="Ring simulations")
left.set(xscale="log",yscale="log",xlabel="Ring sites",ylabel="Mode relaxation (proposal sweeps)",title="Collective density relaxation")
left.set_xticks(sites,[str(x) for x in sites])
left.minorticks_off()
left.legend(frameon=False,fontsize=8)
grid=np.linspace(0,1,150)
right.plot(grid,4*grid*(1-grid),color="#375d82",label="Equilibrium prediction")
right.scatter(particles/32,reading,color="#101820",s=26,zorder=4,label="Local event records")
right.set(xlabel="Occupied fraction",ylabel="Activity relative to half filling",title="Clock calibrated at half filling")
right.legend(frameon=False,fontsize=8)
for axis in (left,right):
    axis.spines[["top","right"]].set_visible(False)
fig.savefig(root/"figure.svg",metadata={"Date":None})
