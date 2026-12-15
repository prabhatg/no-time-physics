from running import *
data={}
for row in csv.reader(open('cert.csv')):
 W,L,b,q,*ticks=map(int,row)
 if L!=4*W or q>8:continue
 z,Z,M,T,C,tw,K,H,v,R,U,*_=map(interval,ticks[::2],ticks[1::2])
 p=A(W*q)/L;arg=p*A.pi()/W
 Y=Z*(arg.sin()/arg)**2
 ratio=(K-Y)/prediction(p)
 data[W,q]=Y
 print('A0',W,q,*out(ratio),*[gate(ratio,k) for k in [1,5,10]])
 if q==8:
  t=(data[W,4]-Y)/(prediction(A(2))-prediction(A(1)))
  print('difference',W,*out(t),*[gate(t,k) for k in [1,5,10]])
