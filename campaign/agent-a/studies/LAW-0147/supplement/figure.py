"""Render the two conditional forecasts and tight detector bounds from observer.log."""
from pathlib import Path
from fractions import Fraction as Q
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import re
log=Path('observer.log').read_text()
P=[Q(s) for s in re.findall(r'^(?:pure a16|joint) pairs .* P\(C\) (\S+)',log,re.M)]
assert len(P)==2
ranges=[Q(s) for s in re.findall('sharp range 0 (\\S+)',log)]
assert ranges==[2*p for p in P]
fig,axes=plt.subplots(1,2,figsize=(11,4.25),layout=None)
fig.subplots_adjust(top=.71,bottom=.27,left=.09,right=.96,wspace=.31)
ink='#182e46'
fig.text(.035,.904,'Can an internal record distinguish two spectra?',fontsize=18,weight='bold',color=ink)
fig.text(.035,.818,'LAW-0147    /    First retained color mark    /    Conditional model, no observations',color='#455871',fontsize=11)
for ax,title in zip(axes,['Independent gain uncertainty','Hidden detector state']):
    ax.set_title(title,loc='left',weight='bold',color=ink,fontsize=12,pad=14)
    ax.spines[['left','right','top']].set_visible(False)
    ax.spines['bottom'].set_color('#bacad4')
    ax.set_ylim(-.57,1.57)
    ax.tick_params(axis='both',length=0,pad=7,labelcolor=ink,labelsize=10)
    ax.set_yticks([1,0],['Pure 16','Joint'])
    ax.grid(axis='x',color='#dce4eb')
    ax.set_axisbelow(True)
    ax.set_xlabel('P(color | retained)',color=ink,fontsize=10,labelpad=7)
axes[0].set_xlim(.23,.35)
axes[0].set_xticks([.24,.26,.28,.30,.32,.34])
axes[1].set_xlim(-.02,.67)
axes[1].set_xticks([0,.15,.3,.45,.6])
for i,(p,c) in enumerate(zip(P,['#166f78','#914b9f'])):
    gain=lambda g:float(g*p/(1-p+g*p))
    for ax,a,b in [(axes[0],gain(Q(10,11)),gain(Q(12,11))),(axes[1],0,float(2*p))]:
        ax.plot([a,b],[1-i]*2,lw=7,color=c,alpha=.5,solid_capstyle='round')
        ax.scatter([float(p)],[1-i],s=100,facecolor=c,edgecolor='white',zorder=3)
        ax.text(float(p),1-i+.2,str(p),ha='center',fontsize=10,weight='bold',color=c)
axes[0].axvline(9/31,ls='--',lw=1.4,color=ink)
fig.text(.09,.055,'At ±1/11 relative gain the ranges first touch.',color=ink,fontsize=10)
fig.text(.58,.055,'Mixed calibration permits the entire bar.',color=ink,fontsize=10)
fig.savefig('forecast.png',dpi=145,facecolor='white')
