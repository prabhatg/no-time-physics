"""Simultaneous conditional binomial bounds for the aliased bank response."""
import argparse
import itertools
import math
from pathlib import Path
from scipy.stats import beta
from residence import read,write

def near(x,center):return center+math.remainder(x-center,2*math.pi)
def interval(rows):
    rect=[];center=[]
    for an in ('cos','sin'):
        x=[sum(int(r['count']) for r in rows if r['analyzer']==an and r['left_E']==r['right_E']=='2' and r['port']==str(j)) for j in (0,1)]
        m,n=x[0],sum(x);tail=.05/16
        lo=0 if not m else beta.ppf(tail,m,n-m+1)
        hi=1 if m==n else beta.ppf(1-tail,m+1,n-m)
        rect.append((2*lo-1,2*hi-1));center.append(2*m/n-1)
    assert not all(l<=0<=h for l,h in rect)
    phi=math.atan2(center[1],center[0])
    corners=[near(math.atan2(s,c),phi) for c,s in itertools.product(*rect)]
    return phi,min(corners),max(corners)
def main():
    p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('output',type=Path);p.add_argument('--check',action='store_true');a=p.parse_args()
    d=read(a.source/'bank-scan.csv')
    aa,bb=[interval([r for r in d if r['prewrap_Q']==str(q)]) for q in (6,9)]
    offset=near(bb[0],aa[0])-bb[0]
    rows=[]
    for winding in (-1,0,1):
        for tag,local in [('linear',0.),('feature',.57)]:
            gain=4*math.pi*winding/3+local
            phase,lo,hi=[(av+2*(bv+offset))/3+gain for av,bv in zip(aa,bb)]
            row=dict(winding=winding,model=tag,phase=phase,lower=lo,upper=hi,
                     cosine=math.cos(phase),sine=math.sin(phase))
            if not a.check:rows.append(row);continue
            held=read(a.source/'short-held.csv')
            for w in sorted({r['world'] for r in held}):
                z,l,h=interval([r for r in held if r['world']==w])
                sh=near(z,phase)-z;l+=sh;h+=sh
                rows.append(dict(**row,world=w,observed=near(z,phase),observed_lower=l,observed_upper=h,
                                 gap=max(0,l-hi,lo-h),compatible=int(max(lo,l)<=min(hi,h))))
    write(a.output,rows)
if __name__=='__main__':main()
