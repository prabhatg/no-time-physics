"""Rational stress test independent of trial moments or shape fractions."""
from fractions import Fraction as F
from pathlib import Path
v=iter(list(map(int,r.split())) for r in open('verified.txt'))
for L in (384,512,768):
 assert next(v)[:3]==[L,L,0]
 a,b=next(v),next(v)
 g,q=10*(a[3]-a[4]),10*(b[2]-b[5])
 shifts=[d for n,i,d in (map(int,s.split()) for s in Path('../green/shifts.txt').read_text().splitlines()) if L==n]
 assert len(shifts)==L//2+1
 m,M=min(shifts)-1,max(shifts)+1
 assert M==shifts[0]+1 and m>0
 f=F(14142,10000)
 assert f*f<2
 # Shape at r=0 is zero. Else use d(0)-d(r), allowing two tick errors.
 ratios=[f*(q-M+m)/(g+2),f*(q+m)/(g+M)]
 assert min(ratios)>F(102,100)
 print(L,'shape, bulk floors',*[int(x*10**6) for x in ratios])
