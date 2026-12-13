"""The classifiers take only finite integer records in local reception order."""
import csv,math,hashlib,json
from collections import defaultdict
def rows(f):
    with open(f+'.csv') as fp:return list(csv.DictReader(fp))
def table(name,heads,lines):
    with open(name+'.csv','w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(heads.split())
        w.writerows(lines)
def sign(x):return int(x>0)-int(x<0)
rates=(40000,12000)
def encode(events,bias=.25):
    records=[]
    for v in events:
        s,j=int(float(v['side'])),int(float(v['number']))
        t=[math.floor(float(v[f])*scale+bias) for f,scale in zip(
            ('launchA','launchB','receiveA','receiveB'),rates*2)]
        # The second launch is issued at a known comparator crossing, exact in A counts.
        if abs(s)==1 and j==1 and float(v['launchA'])>0 and bias==.25:t[0]=12000
        records.append((s,j,*t,1000,-s*1000,math.floor(float(v['energy'])*1e11+bias)))
    return records
def digest(r):return hashlib.sha256(json.dumps(r,separators=(',',':')).encode()).hexdigest()
def area(p):
    return sum(a*d-c*b for (a,b),(c,d) in zip(p,p[1:]+p[:1]))
def features(records):
    if len(records)!=44:return (0,)*4
    delays={}
    state=[0,0]
    path=[tuple(state)]
    for s,j,a,b,c,d,*_ in records:
        delays[s,j]=(c-a,d-b)
        state[int(s<0)]=int(c-a>80000)
        if tuple(state)!=path[-1]:path.append(tuple(state))
    out=[area([(delays[1,i][k],delays[-1,i][k]) for i in range(1,23)]) for k in range(2)]
    return *out,area(path),delays[1,1][0]-delays[-1,1][0]
def interior(events):
    return math.floor(1e5*float(next(r['interior'] for r in events if float(r['side'])==1))+.25)
def classify(f,mult):return tuple(sign(x)*m for x,m in zip(f,mult))
def flip(r):return [(-s,j,a,b,c,d,e,-p,u) for s,j,a,b,c,d,e,p,u in r]
def read():
    er=defaultdict(list)
    for r in rows('events'):er[r['case'],int(r['n'])].append(r)
    raw={(r['case'],int(r['n'])):r for r in rows('balance')}
    return er,raw
def main():
    er,raw=read()
    labels={k:sign(float(v['px'])) for k,v in raw.items()}
    cal=('V+0+1+1',16)
    mult=tuple(sign(f)*labels[cal] for f in features(encode(er[cal])))
    print('calibration signs',mult)
    rs=[];sc=[];control=[]
    for k,events in er.items():
        name,n=k
        r=encode(events)
        feats=features(r)
        assert features(flip(r))==tuple(-x for x in feats)
        pred=classify(feats,mult)
        assert not any(features([q for q in r if q[:2]!=(1,5)]))
        sc.append([name,n,labels[k],*feats,*pred,interior(events),digest(r)])
        if n==16:
            rs.extend([[name,i+1,*line] for i,line in enumerate(r)])
        if name.startswith('R'):
            for j,rate in enumerate(rates):
                ls=[(p[4+j]-p[2+j])/(2*rate) for p in r]
                control.append([name,n,j,min(ls),max(ls),sum(ls)/44])
    table('records','case row side number launchA launchB receiveA receiveB packet launchKick returnEnergy',rs)
    table('rest','case n clock min max mean',control)
    table('scores','case n sign areaA2 areaB2 bits2 first predA predB predBits predFirst interior hash',sc)
    for g in ['V','H']:
        sample=[row for row in sc if row[1]==16 and row[0].startswith(g) and (row[0],16)!=cal]
        print(g,len(sample))
        for j in range(7,11):
            print('correct wrong abstain',sum(q[j]==q[2] for q in sample),sum(q[j]==-q[2] for q in sample),sum(q[j]==0 for q in sample))
    k,l=('H0+1+1',16),('H0-1+1',16)
    a,b=interior(er[k]),interior(er[l])
    def decode(x):return labels[k]*sign((2*x-a-b)*(a-b))
    print('threshold calibration',a,b,labels[k])
    tests=[]
    for stem in ('H0','H1','gauge','reverse','free','fixed'):
        for order in (('+1','-1') if stem.startswith('H') else ('',)):
            for n in ((4,8,16) if stem.startswith('H') else (8,) if stem=='fixed' else (16,)):
                x,y=[(stem+s+order,n) for s in ('+1','-1')]
                for bias in (.15,.25,.35):
                    p,q=[encode(er[i],bias) for i in (x,y)]
                    diff=sum(a!=b for r,s in zip(p,q) for a,b in zip(r,s))
                    i,j=[interior(er[k]) for k in (x,y)]
                    tests.append([x[0],y[0],n,bias,diff,i,j,decode(i),decode(j),labels[x],labels[y]])
    table('pairs','caseA caseB n bias unequalFields insideA insideB guessA guessB signA signB',tests)
    print('paired results at nominal bias')
    for row in tests:
        if row[2]==16 and row[3]==.25:print(*row)
if __name__=='__main__':main()
