from pairing import *
from geometry import v as vnew,w
v=tuple(vnew)
def run():
 for x in (v,tuple(v[:2]+(1,)+v[3:8]+(1,)+v[9:])):
  print('ambient',x,[len(dual(x,h)) for h in chars])
  print('ranks', [A.rank() for A in yuk(x,(0,1),(1,0)).values()])
 print('on X',[restriction(v,h,polynomial(w)) for h in chars])
 assert [restriction(v,h,polynomial(w)) for h in chars]==[0,1,1,0,0,0,0,0,0]
 with open('wilson.csv','w') as o,open('dirac.csv','w') as d:
  print('h,t,pair,Qu,Qd,Le,LN,QQ,QL,ue,ud,dN',file=o)
  print('tensor,row,col,a,b',file=d)
  for h,t in product(chars[1:],repeat=2):
   if t in [h,opp(h)]:continue
   a=yuk(v,h,t)
   s=sectors(h,t)
   a['dN']=tensor(v,opp(s['d']),opp(s['N']))
   r=[M.rank() for M in a.values()]
   if h==(0,1) and t==(1,0):
    for b in blocks[:4]:
     for i,row in enumerate(a[b].to_list()):
      for j,x in enumerate(row):print(b,i,j,*pair(x),sep=',',file=d)
   if h[1]:assert r[:4]==[3]*4
   assert r[4:]==([3]*5 if t[1] else [1,1,0,0,0])
   print(''.join(map(str,h)),''.join(map(str,t)),int(h[0]==0),*r,sep=',',file=o)
 print('all 48 ordered embeddings checked')
if __name__=='__main__':run()
