import csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

def table(name):
    with open(name+'.csv',newline='') as f:return list(csv.DictReader(f))

def main():
    r=table('angle_prediction');f,axs=plt.subplots(1,2,figsize=(9.4,3.8),layout='constrained')
    ax,bx=axs
    n=np.linspace(0,7,350);theta=float(table('calibration')[0]['angle'])
    ax.plot(n,100*np.sin(theta*n)**2,color='#126585',label='Coherent count law')
    ax.scatter([float(v['hits']) for v in r],[100*float(v['mark']) for v in r],s=25,
               facecolor='white',edgecolor='#126585',zorder=3,label='Event calculation')
    ax.plot([float(v['hits']) for v in r],[100*float(v['dephased']) for v in r],'s--',ms=3,color='#a84a25',label='Dephased comparator')
    ax.set(xlabel='Accepted exchanges before reunion',ylabel='Retained receipt (%)',xticks=[0,1,2,3,4,5,6,7],title='One calibration predicts held-out counts')
    ax.legend(fontsize=8)
    cases=[('pure_2','Two hits'),('blind_half','Unseen third hit\nwith probability ½'),('pure_3','Three hits')]
    rows={v['case']:v for v in table('observations')}
    bars=bx.bar(range(3),[100*float(rows[q]['retained']) for q,_ in cases],color=['#126585','#be7336','#126585'],width=.55)
    bx.bar_label(bars,fmt='%.1f%%',fontsize=9,padding=2)
    bx.set(xticks=range(3),xticklabels=[s for _,s in cases],title='A shared missed encounter',ylabel='Retained receipt (%)')
    for a in axs:a.spines[['top','right']].set_visible(False);a.set_ylim(0,112);a.grid(axis='y',alpha=.2)
    f.savefig('G88_reunion_counts.png',dpi=180)
    plt.close(f)
if __name__=='__main__':main()
