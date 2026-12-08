from common import ROOT, load_cases, write_rows
import numpy as np

def G120(a,w):
    t=np.linspace(-16,16,16001)
    weights=np.exp(-0.5*((t-a)/w)**2)+np.exp(-0.5*((t+a)/w)**2)
    weights/=sum(weights)
    mean=t@weights
    return (t-mean)**2@weights,dict(centroid=mean,fourth_moment=(t-mean)**4@weights)

if __name__=='__main__':
    import sys
    rows=[]
    for case in load_cases():
        value,raw=G120(**case)
        rows.append(dict(**case,measured=value,**raw))
    write_rows(sys.argv[1],rows)
