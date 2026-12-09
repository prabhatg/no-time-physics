"""Plot signed cycle residuals with *marginal* errors; the joint fit uses their covariance."""
import csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'svg.fonttype':'none','svg.hashsalt':'clock-network','font.size':10})
with open("cycles.csv") as f: rows=list(csv.DictReader(f))
labels=[int(r['heldout']) for r in rows]
pulls=[float(r['signed_z_observed_minus_candidate']) for r in rows]
fig,ax=plt.subplots(figsize=(8,3.6),layout='constrained')
ax.axhspan(-2,2,color='#e5eedf')
ax.axhline(0,color='#555',lw=.8)
ax.scatter(labels,pulls,color='#194e80',s=28)
ax.set(xlabel='Held-out ratio (published measurement number)',ylabel='Closure residual / standard uncertainty',title='Optical-clock network: 29 held-out ratios across 10 clocks')
ax.text(.99,.07,'Shaded band: ±2 marginal standard uncertainties',ha='right',transform=ax.transAxes,fontsize=9)
fig.savefig('closure.svg',metadata={'Date':None})
