from pathlib import Path
import sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from io_study import read
def main(out):
    plt.rcParams.update({'svg.hashsalt':'G96-ledger','font.size':9})
    m=read(out/'measurements.csv')
    fig,(a,b)=plt.subplots(1,2,figsize=(8.6,3.4),constrained_layout=True)
    for case,color,mark in [('normal','#007766','o'),('reverse','#ad673d','s'),('cut','#777777','x')]:
        r=[q for q in m if q['case']==case];x=[int(q['receiver']) for q in r]
        a.plot(x,[float(q['B_frequency_change'])*100 for q in r],'-'+mark,color=color,label=case)
        b.plot(x,[float(q['radar_change']) for q in r],'-'+mark,color=color)
    for ax in (a,b):
        ax.set_xlabel('Receiver site');ax.axhline(0,color='#aaaaaa',lw=.7);ax.spines[['top','right']].set_visible(False)
    a.set_ylabel('B frequency change (%)');b.set_ylabel('Radar change (A ticks per echo)');a.legend(frameon=False)
    fig.savefig(out/'figure.svg',metadata={'Date':None});plt.close(fig)
if __name__=='__main__':main(Path(sys.argv[1]))
