"""Backward Laplace transform of the event-race stopping interval."""
import csv
import json
from pathlib import Path
P=json.loads(Path('phase/cases.json').read_text())
C=json.loads(Path('calibration.json').read_text())
SPEC=json.loads(Path('phase/spectroscopy.json').read_text())
keys=['returned','no_exchange','missed','exhausted','in_phase','quadrature','span']
def forecast(c,rival):
    w0=SPEC['gap']/SPEC['action_per_radian']
    w=w0*(c['barrier']*c['all'] if rival else c['gap'] )
    h,u,m=c['h'],c['c'],c['m'];H,U,M=c['sizes']
    k=C['single_triple_rate']*c['barrier']*c['all']
    a=k*h*(U-u)*(M-m)*.56**u;b=k*(H-h)*u*m*.56**(u-1)
    k0=1/(C['unit_load_empty']-C['unloaded_empty'])
    dk=1/(C['unit_load_one']-C['unloaded_one'])-k0
    def mark(j):
        x=m+j
        return C['unloaded_empty']+(C['unloaded_one']-C['unloaded_empty'])*x+c['load']/(k0+dk*x)
    def stop(status):return [int(status==name) for name in keys[:4]]+[0j,0.]
    def solve(t,z):
        if z==0:return stop('exhausted')
        g=c['all']*c['gamma']*z/c['fuel']; d=c['all']*c['watch']
        total=a+b+g+d; ok=c['cap']>=1 and (not c['write'] or z>1)
        following=stop('no_exchange') if t+1==c['gates'] else solve(t+1,z-1)
        us=[(a+b)*ok,0,d,(a+b)*(not ok)]
        # A reference toggle continues the material exposure unless the original
        # certificate was already filled. The monitor can resolve I and Q.
        probs=[(v+g*f)/total for v,f in zip(us,following[:4])]
        ph=((a+b)*ok+g*following[4])/(total-1j*w)
        span=((a*mark(1) if a else 0)+(b*mark(-1) if b else 0))*ok
        return probs+[ph,(span+g*following[5])/total]
    arr=solve(0,c['fuel']);return [*arr[:4],arr[4].real,arr[4].imag,arr[5]]
if __name__=='__main__':
    with open('phase/forecasts.csv','w',newline='') as f:
        wr=csv.writer(f);wr.writerow(['case','channel','candidate','rival'])
        for c in P:
            for ch,x,y in zip(keys,forecast(c,False),forecast(c,True)):wr.writerow([c['name'],ch,x,y])
