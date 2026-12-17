# Synthetic retained arrival counts at one terminal.
import numpy as np
exec(open("bands.py").read().split("def integral")[0])
t=np.linspace(0,2*np.pi,8192,endpoint=False)
LQ={}
for k in [4,5,7,8]:
 v,h,q=metric(k,np.cos(t),np.sin(t))
 LQ[k]=v.mean(),q.mean()
for left,right in [(4,8),(5,7)]:
 x,b=LQ[left];y,c=LQ[right]
 for a in [0,(y-x)/(c-b)]:
  for k in [left,right]:
   l,q=LQ[k]
   for orient in [-1,1]:
    for window in [2,129]:
     records=[]
     for j,s in enumerate([1.25,2.25]):
      for n in [1,window]:
       time=.061+.018*j+n*(s*(l-a*q)+.09+.003*orient)
       records.append(round(time/.01))
     u,v,w,z=records
     R=.01*((z-w)-(v-u))/(window-1)
     limit=.02/(window-1)+1.005*.0002
     if not a:assert abs(R-l)<limit
     print(left,right,int(a>0),k,orient,window,*records,'%.8f %.8f %.8f'%(R,R-limit,R+limit))
