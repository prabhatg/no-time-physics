"""Frozen receiver-state forecast, with alternative classical paired distributions."""
from base import *
def forecasts():
    c=config();t=read('G92_standards.csv')[0];hop=(int(t['returned'])-int(t['emitted']))/2
    out=[]
    for r in read('T42_channel.csv'):
        cut=float(r['cut_pi']);src=r['source']
        if cut not in c['cuts_pi']:continue
        Q=float(r['received']);D=float(r['p0'])-float(r['p1'])
        for basis,contrast in [('Z',D),('X',2*float(r['Re01'])),('Y',-2*float(r['Im01']))]:
            w=[1-Q,(Q+contrast)/2,(Q-contrast)/2]; case=f'{cut:g}_{src}_{basis}'
            P=[v*hop for v in c['ring']];E=[2*v*hop for v in c['radial']]
            mp=sum(a*b for a,b in zip(w,P));me=sum(a*b for a,b in zip(w,E))
            cov=sum(x*(p-mp)*(e-me) for x,p,e in zip(w,P,E))
            zcontrast=D if basis=='Z' else 0
            wc=[1-Q,(Q+zcontrast)/2,(Q-zcontrast)/2]
            rival=sum(x*e for x,e in zip(wc,E))
            out+=record(case,weight_vac=w[0],weight_0=w[1],weight_1=w[2],period=mp,echo=me,period_change=mp-P[0],echo_change=me-E[0],cov=cov,independent_cov=0,independent_noise_cov=0,diagonal_source_echo=rival)
    return out
if __name__=='__main__':write(sys.argv[1],'forecast.csv',forecasts())
