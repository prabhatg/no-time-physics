from dynamics import *
def gate(x):
 assert abs(x-1)<A('.01') or abs(x-1)>A('.01')
 return int(abs(x-1)<A('.01'))
def row(*args):
 print(*args,sep=',',flush=True)
def trial(n,N,k,Ps):
 rest=Sector(n,N,0,k)
 charges={}
 for cl in (0,1):
  for tag in (150,199):charges[cl,tag]=rest.read(A(tag)/100,cl,True)
 for P in Ps:
  moving=Sector(n,N,P,k)
  for (cl,tag),(c,der) in charges.items():
   m=A(tag)/100
   e,b=moving.root(c,m,P,cl)
   S=(moving.T-e)/((4+A(P)**2).sqrt()-(m*m+P**2).sqrt())
   R=der/b
   v=((e*e-m*m)/(P*P)).sqrt()
   row(n,N,k,P,cl,tag,*[j for v0 in (c,moving.T,e,S,R,v) for j in tick(v0)],gate(S),gate(R),gate(v))
if __name__=='__main__':
 row('n,N,k,P,cloud,m,c0,c1,T0,T1,E0,E1,S0,S1,R0,R1,v0,v1,gap,res,speed')
 trial(10,26,128,[2])
 trial(10,26,0,[1,2,3])
 trial(6,14,128,[2])
 trial(12,26,128,[2])
