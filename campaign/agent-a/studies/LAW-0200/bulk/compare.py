from running import *
data={}
for row in csv.reader(open('cert.csv')):
 W,L,b,q,*ticks=map(int,row)
 if L!=4*W or q>8:continue
 z,Z,M,T,C,tw,K,H,*_=map(interval,ticks[::2],ticks[1::2])
 data[W,q//4]=(M,K,H)
print('W,P,Q2,channel,fullLo,fullHi,changeLo,changeHi,correctedLo,correctedHi,full1,change1,corr1')
for row in csv.reader(open('rotate.csv')):
 W,p,*ticks=map(int,row)
 M,K,H=data[W,p]
 if not p:M=A(0)
 A1,L1,A2,L2=map(interval,ticks[::2],ticks[1::2])
 for q,t,l in [(1,A1,L1),(2,A2,L2)]:
  ref=prediction(A(q))
  G=(M+(q*q-p*p)*t)/(q*q)
  for name,value,delta in [('T',G,(H-K)*p*p/(q*q)),('L',l,0)]:
   if not p and name=='L':continue
   scores=[value/(K-ref),(K-value)/ref,(K-value+delta)/ref]
   print(W,p,q*q,name,*(z for v in scores for z in out(v)),*(gate(x,1) for x in scores),sep=',')
