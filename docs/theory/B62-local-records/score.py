from itertools import groupby
from run import read,write
def key(r):
    return r['layout'],r['world'],r['material'],r['link'],r['instrument']
def z(r):return complex(float(r['real']),float(r['imag']))
held={key(r):z(r) for r in read('observations.csv')}
scores=[]
for dataset in ('forecasts.csv','conditional.csv'):
    for r in read(dataset):
        obs=held[key(r)]
        err=abs(z(r)-obs)
        scores.append(dict(**r,forecast_set=dataset,observed_real=obs.real,observed_imag=obs.imag,absolute_error=err,passed=int(err<.01)))
write('scores.csv',scores)
floors=[]
for (layout,world,material,link,field),va in held.items():
    if link!='A':continue
    vb=held[layout,world,material,'B',field]
    floors.append(dict(layout=layout,world=world,material=material,reading=field,distance=abs(va-vb),worst_case_floor=abs(va-vb)/2,excludes_common=int(abs(va-vb)/2>.01)))
write('floors.csv',floors)
s=sorted(scores,key=lambda r:(r['forecast_set'],r['method'],r['link'],r['world'],r['material']=='ALL',r['instrument']))
stats=[]
for names,rr in groupby(s,lambda r:(r['forecast_set'],r['method'],r['link'],r['world'],r['material']=='ALL',r['instrument'])):
    data=list(rr)
    stats.append(dict(zip(('dataset','rule','link','world','pooled','instrument'),names),passed_n=sum(r['passed'] for r in data),total=len(data),max_error=max(r['absolute_error'] for r in data)))
write('summary.csv',stats)
