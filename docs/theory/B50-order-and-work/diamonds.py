"""Full exact output laws on every binary initial momentum word, as rational probabilities."""
import argparse
from fractions import Fraction
from itertools import product
import json
from pathlib import Path
from collections import defaultdict
from predict import save

def apply(word,i,j,q):
    v=list(word);v[i],v[j]=v[j],v[i];weights=defaultdict(Fraction)
    weights[word]+=1-q;weights[tuple(v)]+=q
    return weights
def law(word,edges):
    ans={word:Fraction(1)}
    for i,j,q in edges:
        nxt=defaultdict(Fraction)
        for old,w in ans.items():
            for new,p in apply(old,i,j,q).items():nxt[new]+=w*p
        ans=nxt
    assert sum(ans.values())==1
    return ans
def main(src,dest):
    d=json.loads(src.read_text());p,q=[Fraction(d[k]['hits'],d[k]['tries']) for k in ('left','right')]
    out=[]
    for name,n,edges in [('disjoint',4,[(0,1,p),(2,3,q)]),('shared',3,[(0,1,p),(1,2,q)])]:
        for state in product(('0','1'),repeat=n):
            l,r=law(state,edges),law(state,edges[::-1])
            tv=sum(abs(l[k]-r[k]) for k in set(l)|set(r))/2
            assert tv==(p*q if name=='shared' and min(state)!=max(state) else 0)
            out.append(dict(layout=name,input_word=''.join(state),total_variation=str(tv),positive=int(tv>0)))
    save(dest,out)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('output',type=Path)
    a=p.parse_args();main(a.source,a.output)
