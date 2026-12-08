"""Weighted walks for simultaneous bonds, then explicit scalar alternating-gate recurrences."""
from base import *
import numpy as np
def params():
    return [(float(r['upper'])-float(r['lower']))/2 for r in read('T42_calibration.csv')]
def forecast():
    c=config();g,h=params();dt=c['dt'];out=[]
    for L in c['lengths']:
        a=np.array(([g,h]*L)[:L]);n=L+1
        for model in c['protocols']:
            v=np.zeros(n,complex);v[0]=1
            for t in range(1,c['steps']+1):
                if model=='continuous':
                    term=v.copy();res=term.copy()
                    for k in range(1,49):
                        term=(-1j*dt/k)*(np.r_[a*term[1:],0]+np.r_[0,a*term[:-1]])
                        res+=term
                    v=res
                else:
                    offset=(t-1+int(model=='even_first'))%2
                    for i in range(offset,L,2):
                        u,w=v[i],v[i+1];co=math.cos(a[i]*dt);si=-1j*math.sin(a[i]*dt);v[i],v[i+1]=co*u+si*w,co*w+si*u
                hit=abs(v[-1])**2;v[-1]=0
                out+=record(f'{L}_{model}_{t}',first_hit=hit,surviving=float(np.vdot(v,v).real))
    return out
if __name__=='__main__':write(sys.argv[1],'forecast.csv',forecast())
