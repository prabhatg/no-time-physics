from csv import DictReader
from collections import Counter
from flint import arb,ctx
from fractions import Fraction as F
from shell import controls
ctx.prec=160
controls()
seq=[{k:(v if k=='mode' else int(v)) for k,v in row.items()} for row in DictReader(open('panel.csv'))]
assert len(seq)==528
for q in seq:
    assert q['N']==sum(q['h'+k] for k in 'ASMCEH')
    for c in ('','rev'):
        for prefix,t in [('',q['t']),('true',q['d'])]:
            a,b=q[c+'M'],q[c+'C']
            hs,hm,hc,he=[q['h'+i] for i in 'SMCE']
            for key,x,y,i,j,k in [('countT',q['S'],a,hs,hm,False),('chainT',q['HS'],q[c+'HM'],hs,hm,True),('radar',b,q['E'],hc,he,False),('chainRadar',q[c+'HC'],q['HE'],hc,he,True)]:
                read=q[c+prefix+key]
                if not x*y:assert read==-1
                else:
                    ratio=(arb(j)/i).root(t)*(arb(x)/y if k else (arb(x)/y).root(t))
                    err=abs(ratio/arb(2).sqrt()-1)
                    assert err<arb(1)/10 if read==1 else err>arb(1)/10
            # standard power exact count inequalities checked independently above via real roots
    if q['mode']=='fixed':
        assert q['chainT']==-1 or q['HM']!=1 or q['chainT']==0
print('rows D countT countRadar chainT chainRadar spatial stricterL both all lapse agree false falseWithChain falseWithSpatial falseWithBoth')
def hits(rows,*keys):
    return sum(all(q[k]==1 for k in keys) for q in rows)
for mode in ['fixed','poisson']:
    for label in ('8','256','held2','held4'):
        subset=[q for q in seq if q['mode']==mode and (q['r']==0)==(label=='8') and (not label.startswith('held') or q['d']==int(label[-1]))]
        bad=[q for q in subset if q['agree']==1 and q['lapse']==0]
        keys=['dim','countT','radar','chainT','chainRadar','spatial','strictL','both','all','lapse','agree']
        print(mode,label,len(subset),*[hits(subset,k) for k in keys],len(bad),*[hits(bad,k) for k in ['chainT','spatial','both']])
        print('blanks',*[sum(q[k]<0 for q in subset) for k in keys])
        if label=='256':
            for t in ('true','rev','revtrue'):
                print('control',t,*[hits(subset,t+k) for k in keys[1:9]])
            print('misties at 0,1,2,3',*[sum(q['mis'+str(v)] for q in subset) for v in range(4)])
            print('N min max mean',min(q['N'] for q in subset),max(q['N'] for q in subset),F(sum(q['N'] for q in subset),len(subset)))
assert sum(q['mis'+str(v)] for q in seq for v in range(4))==0
print('paired: hits both / lost / gained')
for a,b in [('fixed','poisson'),('fixed','fixed'),('poisson','poisson')]:
   for u,v in ([('chainT','chainT'),('countT','countT'),('radar','radar'),('spatial','spatial'),('agree','agree')] if a!=b else [('countT','chainT'),('radar','chainRadar'),('radar','spatial')]):
       def cases(m,k):return {(q['d'],q['n'],q['r']) for q in seq if q['mode']==m and q['r'] and q[k]==1}
       A,B=cases(a,u),cases(b,v)
       print(a,u,b,v,len(A&B),len(A-B),len(B-A))
print('outer d p ceil at h=256 (upper ticks 1e-6) role sample required 90%, and ideal Poisson ceiling')
for d in [2,4]:
    p=2*((1-F(49,50)**2)/4)**(d//2)
    # ideal independent role opportunity at least one outer record
    h=int((arb(1)/10).log().__truediv__((1-arb(p.numerator)/p.denominator).log()).ceil().unique_fmpz())
    bound=1-(1-p)**256
    poisson=1-(-256*arb(p.numerator)/p.denominator).exp()
    print(d,p,1+int(bound*10**6),h,(poisson*10**6).ceil().unique_fmpz())
a=[[q[k] for k in 'd n r near far temp1 temp2 temp3 wrongBose lapse agree'.split()] for q in seq if q['mode']=='fixed']
assert a==[list(map(int,line.split())) for line in open('thermal203.log')]
