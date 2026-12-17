s=open('opt.py').read().split('for L in (384,512)')[0]
s=s.replace('pot=[];jz=[];fn=[]','pot=[];jz=[];fn=[];cloud=[]').replace('fn.append','cloud.append((o[g>0],g[g>0]));fn.append')
s=s[:s.index(' for k0 in')]+'''
 M=np.zeros(L)
 for j in i:
  o,g=cloud[min(j,L-j)]
  M+=J[j]**2*np.sum(g/(o-4.8/L))
 x=1.99440
 c0=2*w-4*M-x
 a0=np.sort(A)[::-1]
 rho=CubicSpline(np.linspace(0,6,3000),np.sum(a0/(np.linspace(0,6,3000)[:,None]+np.sort(c0)),axis=1))
 print(L,'min diag',c0.min(),'M',M[0],'rho',rho(8/L),file=sys.stderr)
 Z=np.diag(2*w)-U
 for j in i:
  if j<=L//2:
   o,g=cloud[j]
   g=g/(1-rho(o))
   mn=o.min()
   bins=np.geomspace(.0005,16,200)
   F=(g/(bins[:,None]+(o-mn))).sum(axis=1)
   fn[j]=(mn,CubicSpline(np.log(bins),F))
  mn,f=fn[min(j,L-j)]
  a=(i-j)%L
  diag=(c0[i]+c0[a])/2
  r=f(np.log(diag+mn))
  y=J[j]**2*r
  Z[i,i]-=y;Z[a,a]-=y;Z[a,i]-=y;Z[i,a]-=y
 E,Q=eigh(Z,subset_by_index=(0,1))
 v=Q[:,0]/Q[0,0]
 print(L,E,v[:8],min(v),file=sys.stderr)
 print(*np.rint(1e14*v).astype(int))
'''
exec(s)
for L in (384,512): search(L)
