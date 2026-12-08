from pathlib import Path
import sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from io_study import read
def main(out):
    plt.rcParams.update({'svg.hashsalt':'T33-common','font.size':9})
    m=read(out/'rivals.csv');names=[r['case'] for r in m if r['model']=='shared'];x=np.arange(len(names))
    fig,ax=plt.subplots(figsize=(7.8,3.4),constrained_layout=True)
    for j,(key,label) in enumerate([('shared','Ordered common scale'),('wrong_B','B-specific scale'),('ignore_order','Ignore order')]):
        vals=[float(next(r['max_probability_error'] for r in m if r['case']==c and r['model']==key)) for c in names]
        ax.plot(x+(j-1)*.15,vals,('o','s','x')[j],ms=6,color=('#007766','#c37845','#5875a0')[j],label=label)
    ax.set_xticks(x,['A:X','B:Z','B:X','B:ZX','B:XZ','B:loop','A:inverse','B:blank'],rotation=17)
    ax.set_ylabel('Largest analyzer probability error');ax.legend(frameon=False,fontsize=8);ax.spines[['top','right']].set_visible(False)
    fig.savefig(out/'figure.svg',metadata={'Date':None});plt.close(fig)
if __name__=='__main__':main(Path(sys.argv[1]))
