from device import ROOT,record,gross,arms
import csv,json,collections
from pathlib import Path

def readings(s):
    return s[11]-s[12],gross(s,0)-gross(s,1)
def run(name,reverse,shunt,summary,dist,pairs):
    cap=(3,3,3,4 if shunt else 0)
    available=arms(cap,reverse)
    layer={ROOT:(1,'')}
    total=collections.Counter()
    best={}
    # Complete class tables are emitted for independent auditing.
    with open('classes/'+name+'.csv','w') as raw:
        raw.write('X,Z,Y,F_A,F_B,F_R,F_S,refA,refB,refR,refS,A,B,R,S,multiplicity\n')
        for depth in range(sum(cap)+1):
            out={}
            counts=collections.Counter()
            bins=collections.Counter()
            public={}
            for s,(m,path) in sorted(layer.items()):
                raw.write(','.join(map(str,(*s,m)))+'\n')
                counts['classes']+=1
                counts['prefixes']+=m
                counts['refused_prefixes']+=m*bool(sum(s[7:11]))
                counts['refusal_marks']+=m*sum(s[7:11])
                delta,absdiff=readings(s)
                a,b,r,h=s[11:]
                assert sum(s[:3])==6 and min(s[:3])>=0 and max(s[:3])<=4
                assert delta==s[1]-2+h
                assert sum(s[3:7])==depth
                assert s[:3]==(2+r-a,2+a-b-h,2+b+h-r)
                for i in range(4):
                    assert abs(s[11+i])<=gross(s,i)
                if s[:3]==ROOT[:3]:
                    counts['return_classes']+=1
                    counts['returns']+=m
                    counts['signed_fail']+=m*(delta!=0)
                    counts['gross_fail']+=m*(absdiff!=0)
                    counts['return_refused']+=m*bool(sum(s[7:11]))
                    bins[delta,absdiff]+=m
                    if not sum(s[7:11]):
                        if a==2 and b==2 and gross(s,0)==2 and gross(s,1)==6:
                            best.setdefault('gross',path)
                        if abs(delta)==4:
                            best.setdefault('extreme'+str(delta),path)
                        if a>0:
                            key=(s[3:7],a,gross(s,0),gross(s,1))
                            seen=public.setdefault(key,{})
                            for old,p in seen.items():
                                if old==b: continue
                                for kind,ok in [('signed',True),('nonnegative',min(b,old)>=0),('positive',min(b,old)>0),
                                                ('registered',s[3:7]==(2,2,2,2) and a==2 and {b,old}=={0,4})]:
                                    if ok and kind not in best:
                                        best[kind]=[p,path]
                            seen[b]=path
                for i,d,c in available:
                    if s[3+i]==cap[i]:continue
                    child=record(s,i,d)
                    if child in out:
                        size,w=out[child]
                        out[child]=(size+m,w)
                    else:
                        out[child]=(m,path+c)
            total.update(counts)
            summary.writerow([name,depth,*[counts[k] for k in KEYS]])
            for (diff,mag),freq in sorted(bins.items()):
                dist.writerow([name,depth,diff,mag,freq])
            layer=out
    assert not layer
    pairs[name]=best
    return dict(total)
KEYS='classes prefixes refused_prefixes refusal_marks return_classes returns signed_fail gross_fail return_refused'.split()
if __name__=='__main__':
    Path('classes').mkdir(exist_ok=True)
    with open('depth.csv','w') as f,open('distribution.csv','w') as g:
        summary=csv.writer(f,lineterminator='\n')
        dist=csv.writer(g,lineterminator='\n')
        summary.writerow(['network','attempts',*KEYS])
        dist.writerow(['network','attempts','A_minus_B','grossA_minus_grossB','multiplicity'])
        totals={}
        pairs={}
        for reverse in (False,True):
            for shunt in (False,True):
                name=('reverse' if reverse else 'forward')+('_bypass' if shunt else '_serial')
                totals[name]=run(name,reverse,shunt,summary,dist,pairs)
                print(name,totals[name],pairs[name],flush=True)
        open('witnesses.json','w').write(json.dumps(pairs,indent=2)+'\n')
        open('totals.json','w').write(json.dumps(totals,indent=2)+'\n')
