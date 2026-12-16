from echo import *
rows=read('echo.csv');old=read('panel.csv')
assert len(rows)==len(old)==2624
for q,o in zip(rows,old):
    assert all(q[k]==o[k] for k in 'key mode b r mass window'.split())
    assert all(q[k]<=o[k] for k in 'S M R s w'.split())
    assert q['positive']+q['negative']<=o['k']
    if q['down']:assert q['S']+q['M']+q['R']==0
    if q['time']!=-1:
        prop=A(q['S']-q['s'])/q['S']
        mov=A(q['M']-q['w'])/q['M']
        assert q['time']==int(prop**(A('1.1')/A(2).sqrt())<mov<prop**(A('.9')/A(2).sqrt()))
    if q['arm']!=-1:
        x=2*A(q['plusA'])/q['positive']-1
        y=2*A(q['plusB'])/q['negative']-1
        # cosine of half-sum by half angle, principal interval
        r=(((1+x)*(1+y)).sqrt()-((1-x)*(1-y)).sqrt())/2
        assert q['arm']==int(A('1.32').cos()<r<A('1.08').cos())
print('group mass n hits T L naive joint blanks T L down resets slots bits sourceUpperTicks')
for g in ['fixed8','fixed256','poisson8','poisson256','b1','b4','b16','b64']:
    for m in (199,150):
        P=[q for q in rows if q['mass']==m and q['window']==1 and ('b'+str(q['b']) if q['b'] else q['mode']+('256' if q['r'] else '8'))==g]
        print(g,m,len(P),*[sum(x[k]==1 for x in P) for k in ['time','arm','naive','joint']],
          *[sum(x[k]<0 for x in P) for k in ['time','arm']],*[sum(x[k] for x in P) for k in ['down','N','slots','bits','energyTicks']])
print('totals long',*[sum(q[k]==1 for q in rows if q['window']) for k in ['time','arm','naive','joint']])
print('totals short blanks',*[sum(q[k]<0 for q in rows if not q['window']) for k in ['time','arm']])
