"""Score registered products and count connected components among observed values."""
import csv
from fractions import Fraction as Q
from itertools import product

def rows(path):
    with open(path) as f:
        return list(csv.DictReader(f))
def keyed(path):
    records=rows(path)
    ans={(x['design'],int(x['n']),int(x['k'])):x for x in records}
    assert len(ans)==len(records)==192
    return ans

def graph(edges):
    components=[]
    for i,j in edges:
        joined={('A',i),('B',j)}
        keep=[]
        for part in components:
            if part & joined:
                joined.update(part)
            else:
                keep.append(part)
        components=keep+[joined]
    return len(components),12-sum(map(len,components))

def score():
    forecast=keyed('forecast.csv')
    raw=keyed('raw.csv')
    cal={x['design']:Q(x['pair_singlet']) for x in rows('calibration.csv')}
    assert len(cal)==6 and raw.keys()==forecast.keys()==set(product(cal,range(1,5),range(1,9)))
    failed=[]
    for key,x in raw.items():
        d,n,k=key
        f=forecast[key]
        if any(Q(f[col])!=Q(x[col]) for col in ('hit','arrived')) or Q(f['pair_singlet'])!=cal[d]:
            failed.append(key)
        assert Q(x['miss'])+Q(x['hit'])==1
        if k%2: assert not Q(x['hit'])
        if d in ('swap','half') and Q(x['hit']): assert Q(x['gap']) in (0,-1)
        if d in ('ideal','undo') and Q(x['hit']): assert not Q(x['gap'])
    print('Exact comparison of all 192 cells, failures:',failed)
    summary=[]
    for d in cal:
        subset={(n,k):x for (a,n,k),x in raw.items() if a==d}
        def mean(field):
            return sum(Q(x[field]) for x in subset.values())/len(subset)
        hit_edges=[u for u,x in subset.items() if Q(x['hit'])]
        dock_edges=[u for u,x in subset.items() if Q(x['arrived'])]
        comp,unseen=graph(hit_edges)
        assert graph(dock_edges)==(1,0) and len(dock_edges)==32
        assert mean('positive')+mean('negative')==mean('unequal_hit')
        assert mean('waste')+mean('unused')==12
        r=dict(design=d,arrivals=len(dock_edges),hit_cells=len(hit_edges),
               components=comp,unseen=unseen,
               unequal_arrival=sum(Q(x['arrived']) for x in subset.values() if Q(x['gap']))/32,
               **{key:mean(key) for key in ('arrived','silent','hit','miss','unequal_hit',
                                           'negative','positive','expected_swaps','waste','unused')},
               unequal_given_hit=mean('unequal_hit')/mean('hit'))
        summary.append(r)
        print(f"{d:6} {len(hit_edges):2} hit cells, {comp} components, P(hit)={r['hit']}, "
              f"P(unequal|hit)={r['unequal_given_hit']}")
        if d in ('swap','half'): assert (comp,unseen)==(1,4)
        if d in ('ideal','undo'): assert (comp,unseen)==(4,4)
    with open('summary.csv','w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=summary[0].keys(),lineterminator='\n')
        w.writeheader()
        w.writerows(summary)
    assert not failed

if __name__=='__main__':
    score()
