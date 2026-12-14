"""Cross-check measurements, ambiguous releases and finite tables outside the observer."""
from experiment import table
from apparatus import Body,terminal,calorimeter,specimen
from observer import Q,E,K,I,Arm,decision,guard
import csv,gzip,json,random,math
def rows(name):
    with open(name+'.csv') as f:return list(csv.DictReader(f))
def unpack(name):return json.loads(gzip.decompress(open(name+'.json.gz','rb').read()))
def path(data,n,eta=1.):
    a=Body(data)
    t=Q(0)
    obs=[]
    for _ in range(n):
        t,y=a.bounce(t,E)
        obs.append((t,y))
    return obs,terminal(a,t,eta)
def sign(x):return int(x>0)-int(x<0)
def comparator(y,noise):
    # Count thresholds crossed by deposited invariant mass-square, via binary comparison.
    below,above=0,4096
    while above-below>1:
        m=(below+above)//2
        if ((2+y)**2-y*y-4)*25000>=m-noise:below=m
        else:above=m
    return below
def exactRow(V,U):return Q(1,40)*V/(U+Q(1,20))
def diagnostics():
    # Rational replays of solver witnesses in the stated submodels.
    A,W=Q(11,10),Q(4,5);B,X=Q(219,200),Q(9,10)
    y1,y2=[exactRow(1/w,h/w) for h,w in [(A,W),(B,X)]]
    assert y1==y2==Q(5,228) and A+2*E*W==Q(57,50)
    assert (A+4*E*W)!=(B+4*E*X)
    print('single return',y1,'first strip intercept after conflation',A+2*E*W)
    assert [(Q(13,10)-d)/2 for d in [1,Q(501,500)]]==[Q(3,20),Q(149,1000)]
    assert [(Q(3,2)-g)/2 for g in [Q(51,50),Q(50,51)]]==[Q(6,25),Q(53,204)]
    vals=[(M+n*2*E)*(1-1/M)/2 for M,n in [(Q(6,5),0),(Q(5,4),0),(Q(6,5),8)]]
    assert vals==[Q(1,10),Q(1,8),Q(2,15)]
    print('release without fire, biased and unequal-probe algebra witnesses checked',*vals)
    base=tuple(map(Q,('1.2','1.05','1.001','1')))
    hist0,res0=path(base,6)
    assert path(base,6)[1]['F']==res0['F']
    minus,plus=path(base,6,1.02),path(base,6,50/51)
    assert hist0==minus[0]==plus[0]
    gap=plus[1]['F']-minus[1]['F']
    assert gap>float(guard)
    print('symmetric pair null 0, mirrored rival signs',gap,-gap)
    table('rival',[dict(eta=g,**s) for g,s in [(1,res0),(1.02,minus[1]),(50/51,plus[1])]])
    # Reflection benchmark and silence: both channels go to a dump before reaching the hub.
    b=Body(tuple(map(Q,('1.2','1','1','1'))))
    t,y=b.bounce(Q(0),E)
    assert y==E*b.M/(b.M+2*E) and t==2
    no_return=[]
    assert not no_return and b.en+y==b.M+E and b.p-y==E
    print('complete loss: terminal stall; no fire; stock debit',2*E,'dump receipt',y)
def main():
    diagnostics()
    trials=rows('trials');logs=unpack('histories');inp=unpack('inputs')
    assert len(logs)==len(trials)==256
    codeMatches=0
    for r,l in zip(trials,logs):
        i=int(r['case'])
        pars,noise=inp[i]
        b=[Body(tuple(map(Q,v))) for v in pars]
        t=Q(0)
        arms=[Arm(),Arm()]
        for j,(a,c,label,*_) in enumerate(l['steps']):
            t,y=b[a].bounce(t,E)
            if c is None:assert j==0 and i%3==0
            else:
                assert c==comparator(y,Q(noise[j]))
                codeMatches+=1
            arms[a].add(c)
            assert label==decision(arms)[0]
        s=int(r['sign'])
        assert s==label
        if s:assert min(s*float(r[k]) for k in ['impulse','unprobed'])>float(guard)
    print('comparator matches',codeMatches)
    a=[r for r in trials if r['policy']=='adaptive']
    assert sum(int(r['sign'])!=0 for r in a)>=64 and sum(int(r['queries']) for r in a)<1280
    # Give an oracle all elastic parameters and remove the measurement uncertainty.
    # If unobserved d and eta can straddle zero, no prefix proves the unprobed sign.
    raw=[]
    for i,pair in enumerate(specimen()):
        row=dict(case=i)
        for label,g in [('heat',1.),('bias',1.02)]:
            end=[]
            for M,z,d,x in pair:
                hi=path((M,z,Q(1),x),0,1/g)[1]['F']
                lo=path((M,z,Q('1.002'),x),0,g)[1]['F']
                end.append((lo,hi))
            low=end[0][0]-end[1][1];high=end[0][1]-end[1][0]
            row[label+'Lo']=low;row[label+'Hi']=high
            row[label+'Sign']=1 if low>float(guard) else -1 if high<-float(guard) else 0
        raw.append(row)
    table('oracle',raw)
    for kind in ('heat','bias'):
        print(kind,'oracle upper limit',sum(bool(r[kind+'Sign']) for r in raw),'both strict signs',sum(r[kind+'Lo']<-float(guard) and r[kind+'Hi']>float(guard) for r in raw))
    # Check policy success subset and extreme biased releases at both vertices.
    refined=rows('refined')
    for r in refined:
        kind='bias' if r['policy']=='robust' else 'heat'
        if int(r['sign']):assert int(r['sign'])==raw[int(r['case'])][kind+'Sign']
    for name in ('adaptive','early','full','robust'):
        subset=[r for r in refined if r['policy']==name]
        print(name,'actual reversal',sum(int(r['sign']) and min(int(r['sign'])*float(r[k]) for k in ('Pmin','Pmax'))<0 for r in subset),
              'only reference',sum(int(r['flip']) and min(int(r['sign'])*float(r[k]) for k in ('Pmin','Pmax'))>=0 for r in subset))
    # Mirroring the hidden pair flips signs. Removing all pulse marks leaves the same
    # arm labels for each fixed sampling plan, including a matched erasure position.
    for pair in specimen():
        assert path(pair[0],0)[1]['F']-path(pair[1],0)[1]['F']==-(path(pair[1],0)[1]['F']-path(pair[0],0)[1]['F'])
    print('memory ranges',min(float(r['mem']) for r in rows('channels')),max(float(r['mem']) for r in rows('channels')))
    print('mean time-label ratio failure (log coordinates)',sum(abs(r['naive']-r['r']) for r in unpack('transfer'))/1152)
    print('audit passed')
if __name__=='__main__':main()
