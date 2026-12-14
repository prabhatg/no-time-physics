"""Numerical gates, separate data reductions and end-to-end witness checks."""
from readers import rows,table,read,encode,digest,sign,defaultdict
from math import floor,fsum,sqrt
from itertools import combinations
import z3
def get(df,k):return float(df[k])
def indexed(name):return {(r['case'],int(r['n'])):r for r in rows(name)}
def maximum(v,k):return max(abs(float(r[k])) for r in v)
def bycase(name):
    x=defaultdict(list)
    for r in rows(name):x[r['case']].append(r)
    return x
events,R=read()
S=indexed('survey')
C=indexed('near')
valid=[r for D in (R,S,C) for (name,n),r in D.items() if not name.startswith('free')]
assert [len(x) for x in (R,S,C)]==[75,80,30] and len(valid)==183
print('feedback runs',len(valid))
for k in ('errorE','errorP','waveError','portResidual','finalE','finalP'):
    print(k,maximum(valid,k))
    assert maximum(valid,k)<1e-11
assert min(get(r,'lowest') for r in valid)>0
print('min battery',min(get(r,'lowest') for r in valid),'peak speed',maximum(valid,'peakV'))
assert get(R['zero',4],'px')==0 and get(R['zero',4],'escaped')==0
for s in ['+1','-1']:
    a=R['H0'+s+'+1',16];b=R['reverse'+s,16]
    assert abs(get(a,'px')-get(b,'px'))<1e-22
    assert encode(events['H0'+s+'+1',16])==encode(events['reverse'+s,16])
    assert get(R['free'+s,16],'errorE')>1e-11
    print('fixed-angle shift',s,get(R['fixed'+s,8],'px')-get(R['H0'+s+'+1',8],'px'))
    assert abs(get(R['fixed'+s,8],'px')-get(R['H0'+s+'+1',8],'px'))<abs(get(a,'px'))/5
    print('gauge peak .45 and 2',get(a,'gaugePeak'),get(R['gauge'+s,16],'gaugePeak'))
# Read only the sky file and integrate each half with compensated summation.
sky=defaultdict(list)
for r in rows('sky'):sky[r['case'],int(r['n'])].append((get(r,'mu'),get(r,'energy')))
for key,vals in sky.items():
    assert len(vals)==2*key[1]
    assert abs(fsum(a*b for a,b in vals)-get(R[key],'px'))<1e-23
    assert abs(fsum(b for a,b in vals)-get(R[key],'escaped'))<1e-23
def margin(D,name,ns):
    m=[get(D[name,n],'px') for n in ns]
    errors=[get(D[name,n],'errorP') for n in ns]
    assert min(map(abs,m))>max(1e-13,5*max(errors),5*max(abs(a-b) for a,b in zip(m,m[1:])))
    assert len(set(map(sign,m)))==1
    return max(abs(a-b) for a,b in zip(m,m[1:]))/abs(m[-1])
for D,prefix,ns in [(R,'H',[4,8,16]),(S,'P',[8,16]),(C,'C',[8,16,32])]:
    changes=[margin(D,name,ns) for name,n in D if n==ns[-1] and name.startswith(prefix)]
    print(prefix,len(changes),'max fractional step',max(changes))
for j in range(2):
    for s in ('+1','-1'):
        A,B=['H'+str(j)+h+s for h in ('+1','-1')]
        assert get(R[A,16],'px')*get(R[B,16],'px')<0
        for n in [4,8,16]:
            for bias in [.15,.25,.35]:
                assert encode(events[A,n],bias)==encode(events[B,n],bias)
        for label in ('receiveA','receiveB','energy'):
            print(A,label,max(abs(get(x,label)-get(y,label)) for x,y in zip(events[A,16],events[B,16])))
pred=rows('predictions')
assert len(pred)==40 and all(r['eligible']==r['correct']=='1' for r in pred)
assert max(abs(get(r,'true'+s)-get(r,'inferred'+s)) for r in pred for s in ('R','L'))<.005
print('worst relative prediction',max(abs(get(r,'predicted')/get(r,'measured')-1) for r in pred))
# Re-encode the close test using the raw rows, without invoking the classifier.
def digits(name,bias=.25,scale=1):
    out=[]
    for r in raw[name]:
        s=int(get(r,'side'));j=int(get(r,'number'))
        t=[floor(get(r,k)*f*scale+bias) for k,f in zip(('launchA','launchB','receiveA','receiveB'),[40000,12000]*2)]
        if j==1 and abs(s)==1 and get(r,'launchA')>0 and bias==.25 and scale==1:t[0]=12000
        out.append((s,j,*t,1000,(-1000 if s>0 else 1000),floor(get(r,'energy')*1e11+bias)))
    return out
raw=bycase('nearRaw')
logged=defaultdict(list)
for r in rows('nearRecords'):logged[r['case'],int(r['n'])].append(tuple(int(v) for v in list(r.values())[3:]))
for name in raw:
    a=digits(name)
    assert len(a)==46
    for n in (8,16,32):
        assert a==logged[name,n] and digest(a)==C[name,n]['hash']
        for offset,field in [(.15,'low'),(.35,'high')]:assert digest(digits(name,offset))==C[name,n][field]
def different(x,y):return sum(a!=b for i,j in zip(x,y) for a,b in zip(i,j))
summary=[]
for h in range(940,949,2):
    left,right='C%d+1'%h,'C%d-1'%h
    a,b=C[left,32],C[right,32]
    assert get(a,'px')>0>get(b,'px') and abs(get(a,'start')-get(b,'start'))<1e-18
    d=[different(digits(left,bias),digits(right,bias)) for bias in (.25,.15,.35)]
    ds=[different(digits(left,scale=v),digits(right,scale=v)) for v in (2,4,8)]
    summary.append([h/1000,get(a,'px'),get(b,'px'),*d,*ds,get(a,'inferred'),get(b,'inferred')])
table('challenge','center positive negative differences low high double four eight inferredPlus inferredMinus',summary)
print('close successes',sum(get(r,'px')*get(r,'inferred')>0 for (k,n),r in C.items() if n==32))
print('close digest overlaps',sum(r[3]==0 for r in summary))
# Exact finite equality on all recorded integers with opposed labels. Use row-wise equality sets.
a,b=z3.Ints('a b')
names=sorted(raw)
for factor,expected in [(1,z3.sat),(2,z3.sat),(4,z3.unsat)]:
    choices=[]
    for i,p in enumerate(names):
        for j,q in enumerate(names):
            if get(C[p,32],'px')>0>get(C[q,32],'px'):
                choices.append(z3.And(a==i,b==j,z3.BoolVal(digits(p,scale=factor)==digits(q,scale=factor))))
    sol=z3.Solver()
    sol.add(z3.Or(choices))
    result=sol.check()
    print('Z3 close alias factor',factor,result)
    if result==z3.sat:
        p,q=names[sol.model()[a].as_long()],names[sol.model()[b].as_long()]
        assert digits(p,scale=factor)==digits(q,scale=factor)
        print('replayed',p,q)
    assert result==expected
# Independent coherent-Poisson sensitivity scenario, not a quantization of the simulation.
# Upper bound on variance for energy-weighted angular frequency <=1.
limits=[]
for key,r in C.items():
    if key[1]!=32:continue
    P=abs(get(r,'px'));E=get(r,'escaped')
    limits.append(P*P/(25*E))
print('five sigma hbar sufficient (effective frequency <=1)',min(limits))
print('photon hbar for 1/10 energy bin rms',1e-12**2/(1e-8*4e6))
print('finite replay and witness checks passed')
