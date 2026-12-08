from collections import defaultdict
from itertools import combinations_with_replacement
import json
import numpy as np
from shared import ROOT,save,read
def main():
    gain=json.loads((ROOT/'source-meter.json').read_text())['fit']
    center=gain['energy_per_quantum']/.006
    lo,hi=[x/.006 for x in gain['ci95']]
    words=np.array(list(combinations_with_replacement(range(33),4)))
    assert words.shape==(58905,4)
    t=words/16
    kernel=np.where(t<=1,1-t*t/2,(2-t)**2/2)
    response=kernel.mean(axis=1)
    data=defaultdict(list)
    for r in read('clock-records.csv'):data[r['case'],int(r['intervals'])].append(round(float(r['normalized_F'])*64))
    forecasts=[];coverage=[]
    for n in (1,2,4,8):
        # Integer phase in units of 1/64, exact for all candidate schedules.
        keys=np.maximum(0,np.arange(32//n,33,32//n)[None,:,None]-words[:,None,:]).sum(axis=2)
        unique,inverse=np.unique(keys,axis=0,return_inverse=True)
        a=np.full(len(unique),np.inf);b=np.full(len(unique),-np.inf)
        np.minimum.at(a,inverse,response);np.maximum.at(b,inverse,response)
        counts=np.bincount(inverse);inds={tuple(k):i for i,k in enumerate(unique)}
        hs=(b-a)*center/2;hc=(b*hi-a*lo)/2
        coverage.append(dict(intervals=n,distinct_clock_records=len(unique),schedules=len(words),max_profile_radius_rad=float(max(hs)),max_full_radius_rad=float(max(hc)),records_certified_profile=int(sum(hs<.01)),records_certified_gain_band=int(sum(hc<.01))))
        for (name,count),obs in data.items():
            if count!=n:continue
            i=inds[tuple(obs)]
            forecasts.append(dict(case=name,intervals=n,admissible=int(counts[i]),lower_rad=float(a[i]*center),upper_rad=float(b[i]*center),forecast_rad=float((a[i]+b[i])*center/2),profile_radius_rad=float(hs[i]),band_lo_rad=float(a[i]*lo),band_hi_rad=float(b[i]*hi),band_radius_rad=float(hc[i])))
    save('predictions.csv',forecasts);save('identification.csv',coverage)
if __name__=='__main__':main()
