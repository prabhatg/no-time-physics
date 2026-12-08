import csv
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

r=[v for v in csv.DictReader(open('summary.csv')) if v['density']=='2048']
col=lambda key:np.array([float(a[key]) for a in r]);x=col('theta_truth')
fig,axes=plt.subplots(1,2,figsize=(8.,3.15),layout='constrained')
axes[0].plot(x,col('held_field_forecast'),'o-',label='Prediction',color='#1f607c')
axes[0].errorbar(x+.018,col('held_field_observed'),yerr=2*col('held_field_se'),fmt='s',capsize=4,label='Chain ensemble ±2 SE',color='#a84c23')
axes[0].axhline(0,lw=.8,color='#777');axes[0].set(ylabel='Signed second-field response',title='Held-out mass and interval')
axes[1].plot(x,col('radar_length_forecast'),'o-',label='Prediction',color='#1f607c');axes[1].scatter(x+.018,col('radar_length_truth'),marker='s',label='Two-way ray oracle',color='#a84c23');axes[1].set(ylabel='Radar distance / reference interval',title='Held-out spatial pair')
for a in axes:
    a.set(xlabel='Hidden deformation θ',xticks=x);a.grid(axis='y',alpha=.15);a.legend(frameon=False,fontsize=8);a.spines[['top','right']].set_visible(False)
fig.savefig('D02_matter_and_radar.png',dpi=180)
