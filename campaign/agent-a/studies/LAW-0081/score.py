import numpy as np,json
from itertools import combinations,product
from corrected import run,ports
from infer import infer,lookup,decode
from collections import defaultdict
src=json.load(open('predicted.json'))
tol=1e-11
metrics=defaultdict(list)
fail=[]
def test(name,value,ok):
    metrics[name].append(float(value))
    if not ok:fail.append([name,float(value),case])
def close(name,x,limit=tol):
    test(name,abs(x),abs(x)<limit)
def above(name,x,limit):
    test(name,abs(x),abs(x)>limit)
def clean(data):
    return {k:(complex(*v) if isinstance(v,list) else v) for k,v in data.items()}
cal=defaultdict(dict)
data={}
rows=[]
for item in src:
    case=item['case']
    a,b,d,h,L,law,o,i,j,p,chi=case
    group=tuple(case[:7])
    m=run(case)
    data[tuple(case)]=m
    forecast=clean(item['predicted'])
    for name,q,lim in [('double',m,tol),('single',run(case,np.complex64),3e-6)]:
        close(name,max(q['residual'],*(abs(q[key]-v) for key,v in forecast.items())),lim)
    close('decode',lookup(m,L)-m['K'])
    close('messenger',m['returnFidelity']-1)
    if i>=0 and i*j==0:
        cal[group][i,j]={k:m[k] for k in ['A','C','realPort','imagPort']}
    rows.append(dict(case=case,read=m))
# No B, orientation sign, trit phase or exchange sign inside either predictor.
for row in rows:
    case=row['case']
    a,b,d,h,L,law,o,i,j,p,chi=case
    group=tuple(case[:7])
    m=row['read']
    pred=infer(cal.get(group),i,j,p,m['J'],h,L)
    assert (pred is None)==(d==0)
    if pred:
        B,K,energy=pred
        row.update(axisB=B,axisK=K,energyB=energy)
        if law=='G' and (i<0 or i*j):
            above('tagK',K-m['K'],.1)
            if i>=0:above('tagB',B-m['B'],.1)
        else:
            close('axisK',K-m['K'])
            if law in '+-' and chi:above('axisMiss',B-m['B'],.1)
            elif i>=0:close('basisB',B-m['B'])
            else:close('mixtureOrLocal',B-m['B'])
        if energy and law in '+-':
            close('energyB',energy[0]-m['B'])
            for v in energy[1:]:close('noisyEnergy',v-m['B'],.001)
        if energy and law=='L' and p!=.5:
            above('wrongClass',energy[0]-m['B'],.01)
    if law=='+' and chi:
        def other(law2,order):
            return data[tuple([a,b,d,h,L,law2,order,i,j,p,chi])]
        rival=other('-',o)
        for key in ['A','C','S','Dopp','K','flag','divert','inputEnergy','realPort','imagPort']:
            close('matched',m[key]-rival[key])
        above('singularSplit' if not d else 'split',m['B']-rival['B'],.2)
        if d:
            above('currentSplit',m['J']-rival['J'],.2)
            close('reverse',m['J']+other('+',-o)['J']-2*(1-d*d)*(2*p-1))
        else:close('blindCurrent',m['J']-rival['J'])
for group in cal:
    case=list(group)
    L=group[4]
    table=np.array([[lookup(data[group+(i,j,0,0)],L) for j in range(3)] for i in range(3)])
    minors=[abs(np.linalg.det(table[np.ix_(x,y)])) for x,y in product(combinations(range(3),2),repeat=2)]
    if group[5]=='G':above('jointMinor',max(minors),.3)
    else:close('rankOne',max(minors))
    for ij,v in cal[group].items():
        close('axesEqual',lookup(v,L)-lookup(cal[group[:5]+('L',1)][ij],L))
for L in [1,3,4,7]:
    case=['sham',L]
    for bias in [0,.17]:
        x,y,f=ports(np.ones(1),np.ones(1),L,bias)
        q=decode(x,y,L)
        if L==1:assert q is None
        elif bias:above('drift',q-1,.01)
        else:close('sham',q-1)
    close('reference',f-((L-1)/L)**2)
# The signed forward traversal is recovered by reversing each returned mark.
space=[]
for route in ['EEN','EWN','NNEW']:
    for _ in range(2):
        pos=np.zeros(2,int)
        marks=[]
        for r in route:
            pos+=dict(E=(1,0),W=(-1,0),N=(0,1),S=(0,-1))[r]
            marks.insert(0,dict(E='W',W='E',N='S',S='N')[r])
        measure=(marks.count('W')-marks.count('E'))**2+(marks.count('S')-marks.count('N'))**2
        assert measure==pos@pos
        space.append([route,marks,measure])
        route=route.translate(str.maketrans('ENWS','NWSE'))
assert len(space[0][1])==len(space[2][1]) and space[0][2]!=space[2][2]
out=dict(rows=len(rows),metrics={k:[len(v),min(v),max(v)] for k,v in metrics.items()},space=space,fail=fail)
json.dump(rows,open('records.json','w'),default=lambda x:[x.real,x.imag],separators=(',',':'))
print(json.dumps(out,indent=1))
