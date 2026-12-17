from bench import *
v0=[1,1,0,0,0,1,2,1,1,1,1,1,2,2]
def trial(k):
 v=v0[:]; v[2]=v[8]=k
 return v
def fields(T,t=(1,0),h=(0,1)):
 def ch(i,j):return T[tuple((i*a+j*b)%3 for a,b in zip(t,h))]
 return ch(-1,0),ch(1,1),ch(1,-1),ch(0,0),ch(0,-1),ch(0,1)
def ranks(T,A,q,t=(1,0),h=(0,1)):
 Q,u,d,L,e,N=fields(T,t,h)
 def rank(a,b):
  return len(frame(({(i,k):v for i,y in enumerate(b) for k,v in eff(x,y,A,q).items()} for x in a),q))
 return [rank(a,b) for a,b in [(Q,u),(Q,d),(L,e),(L,N),(Q,Q),(Q,L),(u,e),(u,d),(d,N)]]
if __name__=='__main__':
 for v in [v0,trial(0),trial(1)]:
  for q in (10009,10039):
   print(v,q)
   _,T=sectors(1,v,None,q,True);A,B=sectors(2,v,None,q,True)
   print(ranks(T,A,q))
