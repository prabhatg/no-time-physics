"""Detector response as an exact threshold crossing. All phases in quarter cycles."""
from fractions import Fraction as F
from flint import arb
import csv
row,=[r for r in csv.DictReader(open('levels.csv')) if (r['L'],r['invH'],r['X'])==('48','1','3')]
def ratio(k):
    i,j=('Lo','Hi') if k==0 else ('Hi','Lo')
    return F(int(row['T2'+i])-int(row['E2'+j]),int(row['T0'+j])-int(row['E0'+i]))
lo,hi=ratio(0),ratio(1)
assert F(96,100)<lo<hi<F(98,100)
for kind in ('gap','kinematic','zero'):
    counts=[0,0,0,0]
    for line in open('ruler.log'):
        d,n,A,B,C,*_=line.split()
        d,n,A,B,C=map(int,(d,n,A,B,C))
        lower,upper={'gap':(lo**d,hi**d),'kinematic':(F(1,2**(d//2)),)*2,'zero':(F(0),F(0))}[kind]
        def ticks(a,x=F(1)):
            y=a*32**d*x
            k=int(float(y)**(1/d))
            while k**d>y:k-=1
            while (k+1)**d<=y:k+=1
            assert k**d<=y<(k+1)**d
            # Independent exact detector model, crossing list by quantized count.
            N=0
            for j in range(1,a+1):
                while (N+1)**d<=j*32**d*x:
                    assert (j-1)*32**d*x<(N+1)**d
                    N+=1
            assert k==N
            return k
        a,b,c=[ticks(i) for i in (A,B,C)]
        u=ticks(A,lower)
        assert u==ticks(A,upper)
        def gate(x,y):
            return x>0 and y>0 and 2*(9*y)**2<=(10*x)**2<=2*(11*y)**2
        t,r,k=gate(a,u),gate(u,c),b>0 and u>0 and 9*b<=10*u<=11*b
        bits=[int(v) for v in (t,r,k,t and r and k)]
        print(kind,d,n,a,u,b,c,*bits)
        counts=[x+y for x,y in zip(counts,bits)]
    print('clock radar rate joint',kind,*counts)
