"""Arb scoring with measured rest edge in kinetic target."""
from flint import arb as A,ctx
import csv,sys
ctx.prec=144
def lo(a):
    return int((a.lower()*10**5).floor().unique_fmpz())
def hi(a):return -lo(-a)
def out(a):return lo(a),hi(a)
def read():
    store={}
    for row in csv.reader(open('levels.csv')):
        c,h,t,s,r,k,n,l,u=map(int,row)
        assert l<u and n>0
        store[c,h,t,s,r,k]=A(l+u,u-l)/20000000000
    assert len(store)==100
    return store
data=read()
rows={}
print('X invH extra vacuum restEdge restPair B0 B2 kineticRatio'.replace(' vacuum restEdge restPair B0 B2 kineticRatio',' '+ ' '.join(n+z for n in ('vacuum','restEdge','restPair','B0','B2','kineticRatio') for z in ('Lo','Hi'))))
for c in (3,5):
 for h in (1,2):
  for t in (0,1):
    def get(s,r,k):return data[c,h,t,s,r,min(k%8,-k%8)]
    v=get(0,0,0) if t else A(0)
    def bound(k):
        z=[get(1,0,i)+get(1,1,k-i)-2*v for i in range(8)]
        a=min(x.lower() for x in z)
        b=min(x.upper() for x in z)
        return (a+b)/2+A(0,((b-a)/2).upper())
    rest=bound(0)
    pair=get(2,1,0)-v
    b0=rest-pair
    b2=bound(2)-get(2,1,2)+v
    assert get(1,0,0)>v and get(1,1,0)>v
    assert pair>0
    K=(rest**2+4).sqrt()-(pair**2+4).sqrt()
    assert K>0
    ratio=b2/K
    rows[h,t,c]=ratio
    print(c,h,t,*out(v),*out(rest),*out(pair),*out(b0),*out(b2),*out(ratio))
for c in (3,5):
 assert rows[1,1,c]>rows[1,0,c]>A('1.01')
 assert rows[2,0,c]<rows[2,1,c]<A('.99')
for h in (1,2):assert rows[h,1,5]-rows[h,1,3]>A('.08')
