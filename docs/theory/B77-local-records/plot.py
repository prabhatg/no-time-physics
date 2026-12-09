import csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from collections import Counter
with open('clock-scores.csv') as f:rows=list(csv.DictReader(f))
with open('circuit-scores.csv') as f:camp=list(csv.DictReader(f))
rules=['fast','slow','dual'];kinds=['rotor','doublet','ground_return']
matplotlib.rcParams['svg.hashsalt']='physics-B77'
fig,(a,b)=plt.subplots(1,2,figsize=(10.6,3.8),layout='constrained')
for i,rule in enumerate(rules):
    h=[sum(int(r['certified']) for r in rows if r['rule']==rule and r['reading']==k) for k in kinds]
    a.bar([j+(i-1)*.24 for j in range(3)],h,.23,label=rule,color=['#8799aa','#cc803b','#126e70'][i])
a.set_xticks(range(3),['Rotor','Doublet','Ground return']);a.set_ylim(0,36);a.set_ylabel('Certified settings out of 36');a.legend(frameon=False,fontsize=8);a.set_title('Precision from paid local meters',loc='left')
for i,rule in enumerate(['causal','swap_local']):
    h=[sum(int(r['pass']) for r in camp if r['rule']==rule and r['reading']==str(k)) for k in [0,2,5,6]]
    b.bar([j+(i-.5)*.36 for j in range(4)],h,.34,label=['Allowed order','Local gates swapped'][i],color=['#126e70','#cc803b'][i])
b.set_xticks(range(4),['Output','Store','Guide\ncoherence','Store–guide\ncoherence']);b.set_ylabel('Readings within 0.01 out of 144');b.set_ylim(0,168);b.legend(frameon=False,fontsize=8,loc='lower left');b.set_title('Which readout sees the order?',loc='left')
for ax in (a,b):ax.spines[['right','top']].set_visible(False)
fig.savefig('record-and-order.svg',metadata={'Date':None})
