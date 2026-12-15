from fractions import Fraction as Q
from math import factorial
from grid import grid
def summarize(args,line):
 W,L,j,f,m=args
 b=list(map(int,grid(*args).split()[5+L:]))
 def F(i,j):
  t=b[i%L]*b[j%L]
  if m==4:t=t*b[(i-j)%L]//100000
  return Q(t,10**10)
 for k,s in zip((0,L//W),line.split('|')[1::2],strict=True):
  vals=list(map(int,s.split()))
  down,up,norm,cos=[vals[d:16:4] for d in range(4)]
  A=vals[16]
  x=vals[17::2];y=vals[18::2]
  C=max(Q(i0*L,yi)*(1/F(i,k)+Q(i0,x[k])/F(k,2*k-i)) for i,(i0,yi) in enumerate(zip(x,y)) if i!=k)
  D=[C]
  for n in [1,2,3]:
   D.append((11*10**6+Q(11,10)*up[n-1]*D[-1])/down[n])
  def total(seq):return sum(Q(a,L**n*factorial(n)) for n,a in enumerate(seq))
  c=total(cos)/total(norm)
  z=Q(2*A*A,L)/total(norm)
  assert len(x)==len(y)==L and x[k]>0 and min(down[1:])>0
  eps=Q(100,10**10)
  sep=1/sum(D)-2*eps
  assert sep>0
  change=4*eps/sep
  wt=z-change
  far=1-c+change
  assert wt>Q(1,1000) and far<Q(1,10)
  print(W,L,j,m,2*k*W//L,sep*10**8//1,wt*10**6//1,-(-far*10**6//1),sep= ',')
if __name__=='__main__':
 print('W,L,invH,weight,P,separationLo1e8,localResidueLo1e6,farProbabilityHi1e6')
 count=0
 for line in open('levels.txt'):
  args=list(map(int,line.split()[:5]))
  if args[2]==1:
   summarize(args,line)
   count+=1
 assert count==6
