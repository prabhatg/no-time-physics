import json, numpy as np
x=json.load(open('challenge.json'))
k=[np.array([complex(*q) for q in item['controls']]) for item in json.load(open('tomography.json'))]
assert len(x)==18 and all(len(a)==7 for a in x)
allrows=sum(x,[])
for key in ['error','noisy','diagonal']:
    vals=[a[key] for a in allrows]
    print(key,len(vals),min(vals),max(vals),sum(v>.01 for v in vals))
for z in [0,1,3]:assert abs(k[0][z]-k[1][z])<1e-11
print('real probe split',abs(k[0][2]-k[1][2]))
for j,p in enumerate([.3,.3,.6,.6]):
    a,b=x[0][j],x[1][j]
    delta=abs(complex(*a['B'])-complex(*b['B']))
    print('p, split, diagonal miss',p,delta,a['diagonal'])
    for key in ['cells','K']:assert np.max(abs(np.array(a[key])-b[key]))<1e-11
    for row in (a,b):
        assert abs(row['cells'][1]-(p*.8**2+(1-p)*.6**2)/2)<1e-11
        assert row['diagonal']>.1
    assert delta>.2
assert abs(k[0][2]-k[1][2])>1
assert max(a['error'] for a in allrows)<1e-11 and max(a['noisy'] for a in allrows)<.001
assert sum(a['diagonal']>.01 for a in allrows)>=80
