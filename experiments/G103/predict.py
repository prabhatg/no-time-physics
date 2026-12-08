"""Closed-form star elimination, branch probabilities and path delays."""
from common import inputs,table
from fractions import Fraction as F
import sys

def predictions():
    cfg=inputs(); names=cfg['names']; r=cfg['resistance']; delay=cfg['delay']
    g=[1/F(x) for x in r]; total=sum(g); rows=[]
    for mode in cfg['modes']:
        for n,volts in enumerate(cfg['voltages']):
            center=sum(vi*gi for vi,gi in zip(volts,g))/total
            for i,name in enumerate(names):
                rows.append(dict(mode=mode,test=f'volts{n}',source='all',port=name,observable='out_current',value=str(g[i]*(volts[i]-center))))
        for i,name in enumerate(names):
            for j,target in enumerate(names):
                if mode=='star': prob=g[j]/total
                elif i==j: prob=F(0)
                else: prob=g[j]/(total-g[i])
                rows.append(dict(mode=mode,test='pulse',source=name,port=target,observable='first_mass',value=str(prob)))
                if prob:
                    delay_ij=1 if mode=='triangle_fast' else delay[i]+delay[j]
                    rows.append(dict(mode=mode,test='pulse',source=name,port=target,observable='earliest',value=str(delay_ij)))
    return rows
if __name__=='__main__': table(sys.argv[1],'forecast.csv',predictions())
