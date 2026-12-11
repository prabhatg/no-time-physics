import cmath,csv,math,itertools
from collections import Counter
TOL=1e-11
def arc(a,b):
    return abs((a-b+.5)%1-.5)
def read(path):
    with open(path) as f:
        return list(csv.DictReader(f))
def signals(t):
    pp,pm,mp,mm,pL,mL,Lp,Lm,LL=t
    return pp+pm-mp-mm+pL-mL,pp+mp-pm-mm+Lp-Lm,pp+mm-pm-mp
def phase(z):
    return '' if abs(z)<TOL else round(cmath.phase(z)/math.tau%1,12)%1
pred=read('forecast.csv')
data=read('observations.csv')
assert len(pred)==len(data)==3600
labels=list(pred[0])[-9:]
summary=Counter()
shared={}
with open('scores.csv','w') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow('id mode N c v A B phaseA phaseB gap equality XX XY YX YY validJoint'.split())
    for i in range(0,len(data),4):
        s=[]
        for p,r in zip(pred[i:i+4],data[i:i+4],strict=True):
            assert all(r[k]==p[k] for k in list(p)[:9])
            probs=[float(r[k]) for k in labels]
            assert abs(sum(probs)-1)<TOL and min(probs)>=-TOL
            assert all(abs(float(p[k])-float(r[k]))<TOL for k in labels)
            assert abs(sum(float(r[k]) for k in ['heatA','heatB','reset'])-12)<TOL
            assert abs(sum(float(r[k]) for k in ['dumpA','dumpB','refA','refB'])-1-int(r['N']))<TOL
            for side,idx in [('A',[6,7,8]),('B',[4,5,8])]:
                assert abs(sum(probs[j] for j in idx)-float(r['edge'+side])-float(r['loss'+side]))<TOL
            s.append(signals(probs))
        mode=r['mode']
        A=phase(complex(s[0][0],s[2][0]))
        B=phase(complex(s[0][1],s[1][1]))
        gap=eq=''
        corr=[round(z[2],12) for z in s]
        avail=round(sum(probs[:4]),12)
        if mode=='private':
            assert arc(A,float(p['phaseA']))<TOL
            if float(r['v']):
                assert arc(B,float(p['phaseB']))<TOL
                gap=round(arc(A,B),10)
                eq='match' if gap<=.01 else 'different'
            else:
                assert B==''
                eq='silent'
            control=r['A'] in ('XXZZ','XZXZ') and r['B'] in ('XXXZZZ','XZXXZZ')
            summary[r['v'],eq,'all']+=1
            if not control:
                summary[r['v'],eq,'held']+=1
            if p['phaseA']==p['phaseB']=='0.0':
                assert eq!='different'
                summary[r['v'],eq,'selected']+=1
        else:
            assert A==B==''
            if mode in ['diagonal','independent'] or r['c']=='0' or r['v']=='0':
                assert max(map(abs,corr))<TOL
            key=(mode,r['N'],r['c'],r['v'],r['A'],r['B'])
            shared[key]=tuple(tuple(z[k] for k in labels) for z in data[i:i+4])
            summary['shared','ideal valid fails']+=avail<.72-TOL
            summary['shared','zero contrast fails']+=max(map(abs,corr))>TOL
        w.writerow([*[r[k] for k in list(r)[:7]],A,B,gap,eq,*corr,avail])
print('3600 settings, 32400 port masses verified at 1e-11 absolute tolerance')
for (m,n,c,v,a,b),t in shared.items():
    if m=='joint' and c!='0':
        assert t==shared['reverse',n,str(-int(c)),v,a,b]
    if m=='diagonal':
        assert t==shared['joint',n,'0',v,a,b]
print('all sign swaps and equivalent dephasing records verified')
for k,val in sorted(summary.items()):
    print(*k,val)
