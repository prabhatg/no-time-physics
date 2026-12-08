import csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

def table(n):
    with open(n+'.csv',newline='') as f:return list(csv.DictReader(f))
def main():
    r=table('readouts')
    fig,axes=plt.subplots(1,2,figsize=(9.6,3.8),sharey=True,layout='constrained')
    for ax,name,title in zip(axes,['light','matter'],['Light-labelled probe','Matter-labelled probe']):
        for case,lab,col,ls in [('L3_wait4','3 links, 4 waits','#006581','-'),('L4_wait2','4 links, 2 waits','#ab4a22','--')]:
            rows=[z for z in r if z['case']==case and z['species']==name]
            x=[int(z['clock_count']) for z in rows];p=[100*(float(z['clear'])+float(z['mark'])) for z in rows]
            ax.plot(x,p,ls,marker='o' if ls=='-' else 's',ms=4,markerfacecolor='white',label=lab,color=col)
        ax.set(title=title,xlabel='Clock count at reunion',xlim=(9,30));ax.grid(axis='y',alpha=.2)
        ax.spines[['top','right']].set_visible(False)
    axes[0].set_ylabel('Launches (%)')
    axes[1].legend(fontsize=9)
    fig.savefig('G89_operational_extent.png',dpi=180)
    plt.close(fig)
if __name__=='__main__':main()
