"""Read the frozen rational forecasts. Reconstruct junctions from reaction words."""
from collections import Counter,defaultdict
from fractions import Fraction
import csv
with open('forecast.csv') as inp:
    pred={(int(i),int(x)):(Fraction(a),int(p)) for i,x,a,p,*_ in list(csv.reader(inp))[1:]}
stats=defaultdict(Counter)
aliases=defaultdict(dict)
def delta(word):
    c=Counter(word)
    return c['F']-c['R'],sum(c[t]*v for t,v in zip('FRLD',[2,-2,-3,-3])),c['L']+c['D']
with open('observations.csv') as inp,open('scores.csv','w') as out:
    w=csv.writer(out,lineterminator='\n')
    w.writerow('id naive corrected length_est pair_est cuts nonempty_inventory_cuts'.split())
    for i,(kind,n,path,x,a,b,d,s,y,l) in enumerate(list(csv.reader(inp))[1:],1):
        n,x,a,b,d,y,l=map(int,(n,x,a,b,d,y,l))
        c=stats[kind]
        c['issued']+=1
        assert x+b+d==2*n and x in [0,1] and delta(path)==(a,x,len(s))
        naive,products=pred[a,x]
        assert products==len(s)
        est=2*products-(l-90)
        pairs=sum(u==v=='D' for u,v in zip(s,s[1:])) if kind=='neighbour' else 0
        assert est-pairs==y and l>=90+products and l<=90+2*products
        c['naive']+=naive==y
        c['corrected']+=products==y
        c['length']+=est==y
        c['pair']+=est-pairs==y
        c['naive_total']+=naive==products
        c['calibration']+=path=='FFLFL'
        cuts=carry=0
        for cut in range(1,len(path)):
            u,z,t=delta(path[:cut])
            v,r,h=delta(path[cut:])
            assert 0<=z<=5 and z+r==x
            assert pred[u,z][1]==t and pred[v,r][1]==h and t+h==products
            cuts+=1
            carry+=bool(z)
        c['cuts']+=cuts
        c['carry']+=carry
        w.writerow([i,naive,products,est,est-pairs,cuts,carry])
        aliases[kind,n,a,x,b,d,l].setdefault(y,path)
assert stats['clean']['corrected']==stats['clean']['issued']>stats['clean']['naive']
assert stats['clean']['calibration']==1
for kind,c in stats.items():
    print(kind,dict(c))
    if kind!='clean':
        for winding in (3,9):
            values={v for k,ys in aliases.items() if k[:4]==(kind,winding,winding,0) for v in ys}
            assert values==set(range(winding*2//3+1))
        print('W=9 range',sorted(values))
    collisions=[(k,v) for k,v in aliases.items() if k[0]==kind and len(v)>1]
    assert bool(collisions)==(kind=='neighbour')
    print('ambiguous records',len(collisions))
    if collisions:
        print('example',collisions[0], 'widest',max(collisions,key=lambda kv:max(kv[1])-min(kv[1])))
print('first overlap at +/- 1/2 ruler mark')
