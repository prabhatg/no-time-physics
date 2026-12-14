import json,numpy as np
from apparatus import rows
from readout import density,negative
L=json.load(open('locked.json'))
D={row[0]:json.load(open('t_%d_320.json'%i)) for i,row in enumerate(rows)}
D['long']=json.load(open('t_1_448.json'))
json.dump(D,open('timed.json','w'))
labels='00 01 10 11 JS JR Sc Ss Rc Rs ground'.split()
print('absolute registered differences',*labels)
drift=[];E=[]
for n in L:
    if n not in D: continue
    b=D[n]['112']
    err=abs(np.subtract(b['output'],L[n]['output']))
    E.append(err)
    print(n,*np.round(err,7),[k for k,x in zip(labels,err) if x>.01], 'rho max',abs(density(b)-density(L[n])).max())
for n,d in D.items():
    drift.extend([(abs(v['N']-1),abs(v['E']-d['0']['E'])) for v in d.values()])
print('max drift',np.max(drift,0))
assert np.max(drift)<1.e-8
print('fail',np.sum(np.array(E)>.01),'of',np.size(E),'max',np.max(E,axis=0))
for n,d in D.items():
    b=d['112']
    print(n,'both ground mark neg H Hmark cut94->112', *np.round([b['flags'][3],b['output'][-1],b['tag'][1][1],b['neg'],b['H'],b['Htag'],max(abs(np.subtract(b['output'],d['94']['output'])))],8))
for n in ['sign','long','force']:
    for t,b in D[n].items():
        print(n,t,'E',b['E'],'parts',np.round(b['parts'],7),'flags',b.get('flags'),'ground',b.get('output',[0])[-1])
for t in ['94','112']:
    print('length sensitivity',t, np.max(abs(np.subtract(D['long'][t]['output'],D['sign'][t]['output']))))
for n in ['N320','N400']:
    print('taper',n,np.max(abs(np.subtract(L[n]['output'],L['sign']['output']))))
