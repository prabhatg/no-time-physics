from trials import *
a=rows('trials.csv')
assert len(a)==2624
for q in a:
    if q['time']>=0:
        d=(1-A(q['s'])/q['S'])
        v=(1-A(q['w'])/q['M'])
        assert int(d**(A(11)/10/A(2).sqrt())<v<d**(A(9)/10/A(2).sqrt()))==q['time']
    if q['arm']>=0:
        phase=(2*A(q['plus'])/q['k']-1).acos()
        assert int(phase>A('1.08') and phase<A('1.32'))==q['arm']
print('mode count mass Tflag time arm both blankT blankL attempts decays energyTicks emittedTicks')
for g in ['fixed8','fixed256','poisson8','poisson256','b1','b4','b16','b64']:
    for m,_ in cases:
        for j in range(2):
            P=[q for q in a if q['mass']==m and q['window']==j and ('b'+str(q['b']) if q['b'] else q['mode']+('256' if q['r'] else '8'))==g]
            print(g,len(P),m,j,*[sum(q[k]==1 for q in P) for k in ['time','arm','both']],
                  *[sum(q[k]<0 for q in P) for k in ['time','arm']],
                  *[sum(q[k] for q in P for k in keys) for keys in [['S','M','R'],['s','w','k'],['prepared'],['emitted']]])
