"""Exact shell sums. Counts require no eigensolver and no sampling."""
from collections import defaultdict
from fractions import Fraction as F
from math import comb
from itertools import product
import csv

def table(name,rows):
    with open(name+'.csv','w',newline='') as f:
        w=csv.DictWriter(f,list(rows[0]),lineterminator='\n')
        w.writeheader();w.writerows(rows)

def shells(m,n,g):
    counts=defaultdict(int);signed=defaultdict(int)
    for j,k in product(range(m+1),range(n+1)):
        h=(j,k) if g is None else g.denominator*j+g.numerator*k
        c=comb(m,j)*comb(n,k)
        counts[h]+=c
        signed[h]+=(-1)**(j+k)*c
    assert sum(counts.values())==1<<(m+n)
    B=sum(F(signed[h]**2,c) for h,c in counts.items())/2**(m+n)
    return B,counts,signed

def run():
    rows=[];sample=[]
    for m,n in [(4,3),(6,3),(9,3),(17,11),(40,31),(80,63)]:
        for g in [F(1),F(2),F(3,2),F(5,3),F(201,100),None]:
            B,c,s=shells(m,n,g)
            if (m,n,g)==(4,3,2):
                assert B==F(13,44)
                sample=[dict(shell=i,count=c[i],signed=s[i],bright=str(F(s[i]**2,128*c[i]))) for i in sorted(c)]
            blocks=0;cap=F(1)
            if g and (g.numerator+g.denominator)%2:
                p,q=g.numerator,g.denominator
                blocks=min(m//p,n//q)
                b=shells(p,q,g)[0] if blocks else F(1)
                if blocks:assert b==1-F(2,2**(p+q))
                cap=b**blocks
            assert 0<B<=cap and (B<1)==(blocks>0)
            rows.append(dict(m=m,n=n,g=str(g or 'sqrt2'),dimension=2**(m+n+1),
                 shells=len(c),blocks=blocks,brightCap=float(cap),dephasedRight=float(B/2),
                 dark=float(1-B),dephasedExact=hex((B/2).numerator)+'/'+hex((B/2).denominator)))
            print(m,n,g or 'sqrt2',len(c),float(B/2),float(cap/2))
    table('sizes',rows);table('resonance',sample)
if __name__=='__main__':run()
