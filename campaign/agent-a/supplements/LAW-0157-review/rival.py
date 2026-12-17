from bench import *
from geometry import v,w
q=10009
def analyze(v,t=(1,0),h=(0,1),show=True):
 U,T=sectors(1,v,None,q,show)
 A,B=sectors(2,v,None,q,show)
 def ac(a,b):return tuple((x+y)%3 for x,y in zip(a,b))
 def neg(a):return ac(a,a)
 Q,u,d,L,e,N=map(neg,[t,ac(neg(t),neg(h)),ac(h,neg(t)),(0,0),h,neg(h)])
 res=[]
 for i,j in [(Q,u),(Q,d),(L,e),(L,N),(Q,Q),(Q,L),(u,d),(u,e)]:
  if len(B[ac(i,j)])!=1: res.append(-1);continue 
  k=next(iter(B[ac(i,j)][0]))
  mat=[{n:eff(a,b,A,q).get(k,0) for n,b in enumerate(T[j])} for a in T[i]]
  res.append(len(frame(mat,q)))
  if show:print(i,j,ac(i,j),res[-1],mat)
 return res
if __name__=='__main__':
 for d in [0,1,2]:
  v[2]=v[8]=d
  print(analyze(v))
