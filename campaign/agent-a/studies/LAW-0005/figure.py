import csv

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

matplotlib.rcParams['svg.hashsalt'] = 'LAW-0005'
with open('scores.csv') as f:
    rows = [r for r in csv.DictReader(f) if r['channel']=='detected_signed']
a = [r for r in rows if r['law']=='paired-record']
b = [r for r in rows if r['law']=='fresh-record']
fig, ax = plt.subplots(figsize=(7.2,3.5), layout='constrained')
ax.axhline(0,color='0.7',lw=.8)
x = list(range(len(a)))
ax.plot(x,[float(r['forecast']) for r in a],'o',ms=9, mfc='none',color='#17614d',label='Retained sign')
ax.plot(x,[float(r['forecast']) for r in b],'+',ms=10,color='#b44e14',label='Fresh-sign rival')
ax.errorbar([j+.07 for j in x],[float(r['measured']) for r in a],yerr=[float(r['predictive_se']) for r in a],
            fmt='.',color='#19252d',label='Simulation ± 1 predictive SE')
ax.set_xticks(x,[r['case'] for r in a])
ax.set_ylabel('Forward minus backward per issued stop')
ax.legend(loc='lower right',fontsize=8)
fig.savefig('figure.svg',metadata={'Date':None})
