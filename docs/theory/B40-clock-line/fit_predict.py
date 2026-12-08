import csv,json
from pathlib import Path
import numpy as np
from bench import a,b,word_law,spin_vector,line_kernel
from reunion import predict_route
from common import write_csv

def run():
    c=json.loads(Path('short-records.json').read_text())
    command=json.loads(Path('plan.json').read_text())['blind_launch_commands']
    q=c['home_returns']['2'][0]['frequency']/c['home_returns']['1'][0]['frequency']
    fits=[];aux=[];clock=[]
    for row in csv.DictReader(open('short-electrical.csv')):
        route=row['route'];n=command[route]
        m=int(row['trials']);nlo=int(row['low_count']);p=nlo/m
        e=(nlo*float(row['low_energy'])+(m-nlo)*float(row['high_energy']))/m
        c2=(a*a+b*b-e)/(2*a*b);ref=(2*q-1)**2
        lam=(c2-ref)/(1-ref)
        se=2*np.sqrt(p*(1-p)/m)/(1-ref)
        fits.append(dict(route=route,q=q,power=e,lag2=c2,raw_lambda=lam,lambda_se=se,used_lambda=np.clip(lam,0,1)))
        for model,w in [('pair',0.),('electrical',np.clip(lam,0,1))]:
            out=np.zeros(6)
            for word,prob in word_law(n,q,w):out+=prob*np.r_[line_kernel(word),spin_vector(word)]
            aux.append(dict(route=route,model=model,**dict(zip(('far','near','stored','spin_x','spin_y','spin_z'),out))))
            for det in ('encounter','independent'):
                for rr in predict_route(route,n,det,c,80,'markov',w):
                    clock.append(dict(**rr,model=model))
    write_csv('fits.csv',fits);write_csv('bench-forecast.csv',aux);write_csv('clock-forecast.csv.gz',clock)
if __name__=='__main__':run()
