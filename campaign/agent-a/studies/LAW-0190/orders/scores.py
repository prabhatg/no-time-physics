import numpy as np
z=np.genfromtxt('joint.csv',delimiter=',',names=True)
q=np.genfromtxt('bands.csv',delimiter=',',names=True)
print('windows',len(q),'gauge,max off',max(q['gauge']),max(q['outside']))
print('tip N design n rawRMS thinRMS standardRMS shiftedRMS deletedRMS standardMean SD')
for n in (128,256,512,2048):
 for u in range(4):
    a=z[(z['N']==n)&(z['design']==u)]
    print(n,u,len(a),*['%.6g'%np.mean((a[k]-1)**2)**.5 for k in ('raw','thin','standard','shifted','deleted')],'%.6g %.6g'%(a['standard'].mean(),a['standard'].std(ddof=1)))
print('deformation N design e, flat center, negative v, positive v, center slope/ref, inner slope/ref, action slope/ref, plus standard errors')
for n in (128,256,512,2048):
 for u in range(4):
    a=z[(z['N']==n)&(z['design']==u)]
    print(n,u,'%.5g'%a['e'][0],*['%.5g(%.3g)'%(a[k].mean(),a[k].std(ddof=1)/len(a)**.5) for k in ('flat','minus','plus','centerRate','targetRate','avgRate','avgRef','actionRate','actionRef')])
print('d N design band matched pairs link fraction, pooled rms0 rmsQ linkFloor biasQ')
for d in (2,4):
 for n in (128,256,512,2048):
  for u in range(4):
   for b in (0,1):
    for m in (0,1):
     a=q[(q['d']==d)&(q['N']==n)&(q['design']==u)&(q['band']==b)&(q['matched']==m)]
     if not len(a):continue
     wt=a['pairs']
     mean=lambda x:np.average(x,weights=wt)
     print(d,n,u,b,m,int(sum(wt)),'%.5g'%mean(a['links']),*['%.6g'%np.sqrt(mean(a[k]**2)) for k in ('rms0','rmsQ','linkFloor')],'%.5g'%mean(a['biasQ']))
