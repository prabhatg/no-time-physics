from panel import A,rows,group,rt,L
p=rows('echo.csv')
q=rows('shots.csv')
assert len(p)==len(q)==2624
def get(c,s,n,sp):
 ny=n//2 if sp else 0
 nx=n-ny
 assert 0<=c<=nx and 0<=s<=ny
 if not nx:return None
 X=A(2*c-nx)/nx
 if not sp:return X
 if not ny:return None
 Y=A(2*s-ny)/ny
 if Y<0 or (X==0 and Y==0):return None
 return X/(X*X+Y*Y).sqrt()
def wave(l):
 return (10*l).cos()*((l).sin()/l)**2
for o,f in zip(p,q):
 assert (o['key'],o['mass'],o['window'])==(f['key'],f['mass'],f['window'])
 for h in range(5):
  s=str(h)
  pair=h in (2,3)
  x,y,z=[get(f['c'+k+s],f['s'+k+s],n,pair) for k,n in zip('ijk',[o['s'],o['w'],o['positive']+o['negative']])]
  T=D=-1
  if x is not None and y is not None and x<1:
   a=x.acos()
   T=int((a*A('1.1')/rt).cos()<y<(a*A('.9')/rt).cos())
  if z is not None and z>=0:
   w=(lambda u:(10*u).cos()) if pair else wave
   D=int(w(A('.132'))<z<w(A('.108')))
  assert (T,D)==(f['t'+s],f['l'+s]),(o,f,h,T,D,x,y,z)
print('panel mass n old[T/L] single[T/L/both/blanksT/blanksL] half split splitHalf gain')
for g in ['fixed8','poisson8','fixed256','poisson256','b1','b4','b16','b64','long','short']:
 for m in (199,150):
  panel=[(o,f) for o,f in zip(p,q) if o['window']==(g!='short') and o['mass']==m and (g in ['long','short'] or group(o)==g)]
  print(g,m,len(panel),*[sum(o[k]==1 for o,f in panel) for k in ['time','arm']],end=' ')
  for s in '01234':
   t=[(f['t'+s],f['l'+s]) for o,f in panel]
   print(*[sum(a==1 for a,b in t),sum(b==1 for a,b in t),sum(a==b==1 for a,b in t),sum(a<0 for a,b in t),sum(b<0 for a,b in t)],sep='/',end=' ')
  print()
  if g in ('b64','poisson256'):
   print('cost',g,m,'N slots bits old Eupper ticks',*[sum(o[k] for o,f in panel) for k in ['N','slots','bits','energyTicks']],
    'accepted S M R',*[sum(o[k] for o,f in panel) for k in ['s','w']],sum(o['positive']+o['negative'] for o,f in panel))
