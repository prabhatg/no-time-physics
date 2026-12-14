from apparatus import issue
from itertools import product
import numpy as np
import json
def measure(case,table,q):
    a,b=case[:2]
    total=0.
    for (i,j),p in np.ndenumerate(table):
        pair=1+0j
        big=1+0j
        for angle,index in [(a,i),(b,j)]:
            pair*=np.exp(1j*(angle+2*np.pi*index/3))
            big*=np.exp(1j*(2*angle+q*2*np.pi*index/3))
        dark=(big-1j*pair)/2
        light=(big+1j*pair)/2
        assert abs(abs(dark)**2+abs(light)**2-1)<1e-11
        total+=p*abs(dark)**2
    return float(total)
def infer(t,h,s,x,y):
    z=np.exp(1j*t)
    obs=complex(1-2*x,1-2*y)
    if abs(obs-z)<abs(obs-s/h**2):
        return z*s
    return z**3*s.conjugate()
for t,goal in [(0,.5),(np.pi/2,0)]:
    for q in (1,2):
        assert abs(measure([t,0],[[1]],q)-goal)<1e-11
rows=[]
for p in json.load(open('second.json')):
    case=p['case']
    a,b,h=case[:3]
    data=issue(case)
    s=data['S']
    B=[data['H1'],data['H2']]
    X=[f[0] for f in data['flags']]
    Y=[measure(case,data['table'],q) for q in (1,2)]
    err=max(abs(v-w) for v,w in zip(X+Y+B,p['X']+p['Y']+[complex(*b) for b in p['B']]))
    assert err<1e-11 and max(f[1] for f in data['flags'])<1e-11
    dx,dy,db=[abs(l-r) for l,r in (X,Y,B)]
    assert (dx>.04 if p['offset'] else dx<1e-11)
    assert dy>.35 and db>.15
    miss=[]
    for x,y,big in zip(X,Y,B):
        for u,v in [(0,0)]+list(product([-.002,.002],repeat=2)):
            miss.append(abs(infer(a+b,h,s,x+u,y+v)-big))
            assert miss[-1]<(.001 if u else 1e-11)
    rows.append(dict(case=case,S=s,X=X,Y=Y,B=B,offset=p['offset'],dx=dx,dy=dy,
      db=db,alwaysH2onH1=db,residual=err,maxError=max(miss),data=data))
json.dump(rows,open('directed.json','w'),indent=1,default=lambda z:[z.real,z.imag])
for group in (False,True):
    sel=[z for z in rows if bool(z['offset'])==group]
    print(len(sel), 'offset' if group else 'center')
    for key in ['dx','dy','db','residual','maxError']:
        vals=[z[key] for z in sel]
        print(key,min(vals),max(vals))
