from counter import *
rows=source('readings.csv')
ids=source('original.csv')+source('ladder.csv')
assert len(rows)==1408 and {q['row'] for q in rows}==set(range(656))
def hits(P,*keys):return sum(all(q[k]==1 for k in keys) for q in P)
def missing(P,k):return sum(q[k]<0 for q in P)
def report(label,P):
    keys=['time','radar','length','lapse','agree','joint']
    print(label,len(P),*[hits(P,k) for k in keys],hits(P,'agree')-hits(P,'agree','lapse'),
          *[missing(P,k) for k in ['time','length','lapse']],
          sum(q['paid'] for q in P),sum(q['efficient']-q['occupied'] for q in P),
          sum(q['occupied']-q['paid'] for q in P))
for q in rows:
    x=ids[q['row']]
    assert q['mode']==x.get('mode','ladder')
    B=q['B']
    assert q['paid']<=q['occupied']<=q['efficient']<=q['attempts']
    assert q['paid']==sum(q[k] for k in ['S','M','C','E','union','near','far'])
    assert max(q['inner'],q['outer'])<=q['union']<=q['inner']+q['outer']
    assert q['paid']<=B*3//4*(5 if q['mode']=='ladder' else 7)
    for k in ('S','M','near','far','C','E','union'):
        assert q[k]<=3*B//4
    # Independent count ratio decision avoiding roots and inverse fractions.
    t=x.get('t',4)
    u,v=x.get('hS',1),x.get('hM',1)
    def r(k):
        n=q[k]
        if n==0 or q['cal'] and n==3*B//4:return None
        return A(n) if not q['cal'] else (A(B)/(B-n)).log()
    a=r('S');b=r('M')
    if a is None or b is None:assert q['time']==-1
    else:
        lo=9**t*2**(t//2)*u*b
        hi=11**t*2**(t//2)*u*b
        z=10**t*v*a
        assert lo<z<hi if q['time']==1 else z<lo or z>hi
    if q['step']>0:
        a,b=r('near'),r('far')
        j=q['step']
        assert (2*j-1)*a<=200*b<(2*j+1)*a
print('group rows time radar length lapse agree joint falseAgreement blankT blankL blankThermal paid collisions overflow')
for mode in ['fixed','poisson']:
    for old in [True,False]:
        for cal in [0,1]:
            P=[q for q in rows if q['mode']==mode and (q['r']==0)==old and q['cal']==cal]
            report(mode+('-8' if old else '-256')+('-inverse' if cal else '-linear'),P)
for b in [1,4,16,64]:
    for B,cal,tag in [(128,0,'linear'),(128,1,'inverse'),(b*128,1,'scaled')]:
        P=[q for q in rows if q['mode']=='ladder' and q['B']==B and q['b']==b and q['cal']==cal]
        assert len(P)==32
        report(str(b)+'-'+tag,P)
print('phase b gapTimes100 path raw corrected blankRaw blankCorrected')
a=source('phase.csv')
for b in [1,4,16,64]:
    for g in [50,1]:
        for path in [0,1]:
            P=[q for q in a if q['b']==b and q['gapTimes100']==g and q['moving']==path]
            assert len(P)==32
            print(b,g,path,hits(P,'raw'),hits(P,'inverse'),missing(P,'raw'),missing(P,'inverse'))
