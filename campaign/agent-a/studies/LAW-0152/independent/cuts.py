"""Independent closed-cut test. Input is the Oxford sms202.m or .m.gz, never evaluated."""
import gzip, hashlib, itertools as it, re, sys
from pathlib import Path
from collections import Counter
from functools import lru_cache

def extract(file):
    data=Path(file).read_bytes()
    if data[:2]==b'\x1f\x8b': data=gzip.decompress(data)
    assert hashlib.sha256(data).hexdigest()=='ee7d8d91e63237bd47891fbbb5f3827d9c4e4e82c60644ac23980c684d1ba991'
    s=''.join(data.decode().split('linemodels=')[1].split())
    raw=s.split('{Num->')[1:]
    def value(x,k):
        return re.search(r','+k+r'->(\{[^{}]*\}|[a-zA-Z0-9]+)',x)[1]
    def labels(spec):
        out={k:[] for k in 'TFUDS'}
        for m,b,k,w in re.findall(r'(\d+\*)?Subscript\[(OverBar\[)?"(10|5|H|S)"\]?,([1-5](?:,[1-5])?)\]',spec):
            k={'10':'T','5':'F','H':'U' if b else 'D','S':'S'}[k]
            out[k].extend([w.replace(',','')]*int(m[:-1] or '1'))
        # Source may list symbolic multiplicities. Grant the entire support.
        return tuple(tuple(out[k]) for k in 'TFUD')+(tuple(sorted(set(out['S']))),)
    assert len(raw)==2113 and s.count(',DownSpec->')==2012
    assert Counter(value(x,'LineInfo') for x in raw if ',DownSpec->' not in x)=={'{"non-trivialequiv.blocks"}':99,'{}':2}
    rows={}
    for x in raw:
        if ',DownSpec->' not in x:continue
        assert value(x,'IsSM')=='True'
        index=tuple(map(int,x.split('}')[0][1:].split(',')))+(int(value(x,'ModelNumber')),)
        t,f,u,d,arrows=labels(value(x,'DownSpec'))
        assert len(t)==len(f)==3 and len(u)==len(d)==int(value(x,'HPairs'))
        assert sorted(u)==sorted(d)
        _,_,pu,pd,_=labels(value(x,'PhysHiggs'))
        assert len(pu)==len(pd)==1 and pu[0] in u and pd[0] in d
        assert index not in rows
        rows[index]=((t,f,u,d,arrows),(t,f,pu,pd,arrows))
    assert len(rows)==2012
    return rows

@lru_cache(None)
def oracle(arrows):
    # An insertion Sij moves one token from j to i. No outgoing edge means
    # positive excess cannot be exported. Test all proper nonempty cuts.
    cuts=[m for m in range(1,31) if all(not (m&(1<<(int(j)-1))) or
          m&(1<<(int(i)-1)) for i,j in arrows)]
    @lru_cache(None)
    def ok(plus,minus='12345'):
        q=[plus.count(i)-minus.count(i) for i in '12345']
        assert sum(q)==0
        return all(sum(v for i,v in enumerate(q) if (1<<i)&m)<=0 for m in cuts)
    return ok

def full(M):
    return any(all(row[j] for row,j in zip(M,p)) for p in it.permutations(range(3)))

@lru_cache(None)
def test(T,F,U,D,S):
    ok=oracle(S)
    a=full([[any(ok(i+j,h) for h in U) for j in T] for i in T])
    b=full([[any(ok(i+j+h) for h in D) for j in F] for i in T])
    # Distinct physical family indices, including different copies of a charge.
    c=any(ok(i+j+k) for i in T for j,k in it.combinations(F,2))
    return a,b,c

def main(rows):
    groups=Counter(s for s,p in rows.values() if all(test(*s)[:2]))
    fixed=[i for i,(s,p) in rows.items() if all(test(*p)[:2])]
    near=[i for i,(s,p) in rows.items() if test(*p)==(True,True,False)]
    print('VERIFIED DownSpec',len(rows),'fixed simultaneous ranks',len(fixed),'fixed also TFF safe',near)
    print('VERIFIED Higgs union simultaneous ranks',sum(groups.values()),'charge records',len(groups))
    assert len(fixed)==306 and near==[(7862,4,5,17)]
    assert len(groups)==15 and sum(groups.values())==309
    total=weighted=hits=0
    for spec,n in groups.items():
        t,f,u,d,arrows=spec
        for bits in it.product([0,1],repeat=len(arrows)):
            S=tuple(it.compress(arrows,bits))
            total+=1
            weighted+=n
            if test(t,f,u,d,S)!=(True,True,False):continue
            hits+=1
            assert [i for i,(s,p) in rows.items() if s==spec]==[(7862,4,5,j) for j in range(15,19)]
            ok=oracle(S)
            assert not any(ok(i+j+k+l) for i,j,k in it.product(t,repeat=3) for l in f)
            assert u==d==('12','34')
            assert not any(ok(i+j,'34') for i in t for j in t)
            assert not any(ok(i+j+k) for i in t for j in f for k in ('12',)+f)
            assert not any(ok(k,'34') for k in ('12',)+f)
    print('VERIFIED subsets',total,'with row multiplicity',weighted,'TFF safe at both ranks',hits)
    assert (total,weighted,hits)==(9728,296192,80)
    print('VERIFIED every such subset forces the missing cofactor')

if __name__=='__main__':
    main(extract(sys.argv[1]))
