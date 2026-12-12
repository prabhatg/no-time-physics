import json,numpy as np,math
from cases import cases,N
locked=json.load(open('locked.json'))
observed=json.load(open('observed.json'))
def delta(a,b,keys):
    return max(np.max(abs(np.subtract(a[k],b[k]))) for k in keys)
def mermin(q):return q[0]-sum(q[1:4])
e=math.sqrt(2*math.log(400/.01)/N)
print('simultaneous individual bound',e,'M bound',4*e)
base=observed[0]['mean']
sign=[(-1)**i.bit_count() for i in range(16)]+[0]
for i,(row,(rule,flat)) in enumerate(zip(observed,locked)):
    r=row['mean']
    hits=['first','pair','marginal','none','ordered','triple']
    print(cases[i][0],row['states'],row['edges'],'gap',row['gap'],'pump',row['pump'])
    print('max err full, uniform counts',delta(r,rule,r.keys()),delta(r,flat,hits))
    print('first',r['first'],'triple',r['triple'],'none',r['none'])
    print('shifts first, impulse, reservoir',np.subtract(r['first'],base['first']),r['impulse']-base['impulse'],r['reservoir']-base['reservoir'])
    print('mean impulse, storage, reservoir, bond',*[r[k] for k in ['impulse','store','reservoir','bond']])
    for k in ['windows','snapshot']:
        print(k,'(triple,max count error)',[(round(z['triple'],5),round(delta(z,r,hits),5)) for z in row[k].values()])
    estimates=np.array(row['counts'])@np.array(sign)/N
    print('worst sampling error',np.max(abs(estimates-r['phase'])))
    for j in [0,4]:
        print('M theoretical coherent/partial/hidden/rival',np.round([mermin(z) for z in r['phase'][j:j+4]],7),
              'sample',round(mermin(estimates[j]),7),'flag bound',2*r['triple']*(.85 if j else 1)**3)
