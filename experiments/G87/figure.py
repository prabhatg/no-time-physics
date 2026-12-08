"""Preregistered port populations and subsequent gate sensitivity."""
import csv
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

def read(path):
    with open(path,newline='') as f: return list(csv.DictReader(f))

def main():
    rec=read('records.csv')
    late=read('late_gates.csv')
    colors={'reference':'#166380','held':'#b35124'}
    fig,(ax,bx)=plt.subplots(1,2,figsize=(9.4,3.9),layout='constrained')
    for p,label in [('reference','Reference packet'),('held','Held-out packet')]:
        r=[z for z in rec if z['packet']==p and z['model']=='finite' and z['port']=='reflected' and
           float(z['original'])==0 and float(z['gate'])==216]
        ax.plot([float(z['mirror']) for z in r],[100*float(z['ack']) for z in r],'o-',label=label,color=colors[p])
        q=[z for z in rec if z['packet']==p and z['model']=='finite' and z['port']=='reflected' and
           float(z['mirror'])==8 and float(z['original'])==0 and float(z['gate'])<216]
        q += [z for z in late if z['packet']==p and z['port']=='reflected']
        q.sort(key=lambda z:float(z['gate']))
        bx.plot([float(z['gate']) for z in q],[100*float(z['ack']) for z in q],'o-',color=colors[p])
    ax.axhline(0,color='#303339',ls='--',lw=1.1,label='Reversible register')
    ax.set(xlabel='Downstream barrier strength',ylabel='Reflected with receipt (% of launches)',xticks=[0,2,8],title='Receipt retained at gate 216')
    bx.set(xlabel='Readout gate (model time units)',title='Strong reflector and finite receiver')
    bx.axvline(216,ls=':',color='#60646b',lw=1)
    for a in (ax,bx): a.grid(axis='y',alpha=.22);a.spines[['top','right']].set_visible(False);a.set_ylim(-.5,15)
    ax.legend(fontsize=8,loc='upper left')
    fig.savefig('G87_port_acknowledgment.png',dpi=180)
    plt.close(fig)
if __name__=='__main__':main()
