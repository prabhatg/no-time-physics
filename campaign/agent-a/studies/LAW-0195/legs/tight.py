"""Post-run refinement of one undecided clock-ruler comparison."""
from fractions import Fraction as Q
from grid import grid
import subprocess,sys,csv
a=(8,48,16,1,2)
g=grid(*a)
v=subprocess.check_output([sys.argv[1]],input=g.encode(),stderr=subprocess.DEVNULL)
ticks=list(map(int,subprocess.check_output([sys.argv[2],*g.split()],input=v).split()))
row=next(r for r in open('levels.txt') if tuple(map(int,r.split()[:5]))==a)
prior=list(map(int,row.split()[5:]))
assert prior[2]==100 and ticks[2]==15
prior[2]=15
assert prior==ticks
def bounds(o):
 e=ticks[2]
 x=ticks[3:28]
 y=ticks[28:53]
 t=min(x[min(i,48-i)]+y[min((o-i)%48,(i-o)%48)] for i in range(48))
 p=ticks[-2 if not o else -1]
 return t-2*e,t+2*e,t-p-3*e,t-p+3*e
l,h,x,y=bounds(0)
a,b,u,v=bounds(12)
lo=Q(x*l*l,v*b*b);hi=Q(y*h*h,u*a*a)
print('W8 L48 h=1/16 mode 2 tighter ruler ratio bounds * 1e8',lo*10**8//1,-(-hi*10**8//1))
assert Q(99,100)<lo<=hi<Q(101,100)
