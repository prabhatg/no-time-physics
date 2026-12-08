from common import load,write
from wordmath import chain
import sys
def run(out):
    rows=[]
    for label,w,d in load()['rows']:
        p=max(0.,min(1.,(1+chain(w)[0])/2))
        for state in load()['states']:
            for k in range(1,1+load()['passes']):
                rows.append(dict(case=label,state=state,k=str(k),stamp=k*d,reference_stamp=d,first=p*(1-p)**(k-1),survival=(1-p)**k))
    write(out,'forecast.csv',rows)
if __name__=='__main__':run(sys.argv[1])
