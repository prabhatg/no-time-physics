"""Periodic positive extrema lower-bound both seams by triangle inequality."""
from poles import orbit,matrix,bound,C
for model in ['bare','sea']:
 x={'bare':(141421356,20710678,37527293),'sea':(111570472,3979997,41633638)}[model]
 vacuum=0 if model=='bare' else -245341846
 n=0;lowest=10**12
 for a in range(5):
  for b in range(-a if model=='sea' else 0,a+1):
   if a==b==0:continue
   H=matrix(model,orbit(model,a,b),0,0,x)
   m=bound(H)
   assert m-vacuum-40 > (99 if a==1 and b==0 else 186)*C//100
   n+=1;lowest=min(lowest,m)
 print(model,n,lowest)
