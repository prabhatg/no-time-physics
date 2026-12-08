"""B31 observation selector and operations of the fresh two-state instrument."""
import csv,json
from pathlib import Path
import numpy as np
from scipy.linalg import block_diag,expm
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parent
CFG=json.loads((ROOT/'inputs/selector.json').read_text())
plt.rcParams.update({'svg.hashsalt':'B33','svg.fonttype':'none'})
X=np.array([[0.,1.],[1.,0.]])
MIX=np.array([[1.,1.],[1.,-1.]])/np.sqrt(2)
EIG=np.array([-.5j/CFG['tau_short_s'],CFG['omega_s']-.5j/CFG['tau_long_s']])*CFG['unit_s']
H=MIX@np.diag(EIG)@MIX.T
MARK=np.asarray(CFG['mark'])


def bins():
    with (ROOT/'transfer.csv').open() as stream:
        return [{key: float(v) for key,v in row.items()} for row in csv.DictReader(stream)]


def gate():
    return sum(b['home'] for b in bins())


def state(t):
    v=expm(-1j*t*H)[:,0]
    return np.outer(v,v.conj())


def specimen():
    return sum(row['home']*state(row['t_hi']) for row in bins())


def pointer(chi):
    rotations=[]
    for e,phase in zip(MARK,(0,chi)):
        a,b=np.sqrt(1-e),np.sqrt(e)*np.exp(1j*phase)
        rotations.append(np.array([[a,-b.conjugate()],[b,a]]))
    return block_diag(*rotations)


def memory(q):
    return np.diag([1-q,q])


def plot(x,curves,xlabel,ylabel,title):
    fig,ax=plt.subplots(figsize=(7,4.3),layout='constrained')
    for i,(label,y) in enumerate(curves.items()):
        ax.plot(x,y,label=label,marker=('o','s','+','^')[i%4],linestyle=('-','--',':','-.')[i%4])
    ax.set(xlabel=xlabel,ylabel=ylabel,title=title)
    ax.axhline(0,color='.7',lw=.6)
    ax.grid(alpha=.15)
    ax.legend(frameon=False)
    fig.savefig(ROOT/'figure.svg',metadata={'Date':None})
    plt.close(fig)


def save(rows):
    with (ROOT/'observations.csv').open('w',newline='') as stream:
        writer=csv.DictWriter(stream,fieldnames=rows[0],lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


def require(condition,message):
    if not condition:
        raise ArithmeticError('Frozen criterion failed: '+message)
