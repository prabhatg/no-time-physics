s=open('search/opt.py').read().split('for L in (384,512)')[0]
s=s.replace('pot=[];jz=[];fn=[]','pot=[];jz=[];fn=[];cloud=[]').replace('fn.append','cloud.append((o[g>0],g[g>0]));fn.append')
s=s[:s.index(' for k0 in')]+'''
 P=L//4
 cap=.706*np.minimum(np.minimum(i,L-i)*8/L,2.)
 div=np.array([sum(g/(o-cap[j])) for j,(o,g) in enumerate(cloud+cloud[-2:0:-1])])
 M=div@J**2
 for R in (P,P-1,P-5,P-10,P-16,P-24,P-30,0):
  j=(i[None,:]-i[:,None])%L
  F=div[j]*J[j,i[None,:]]*J[j,(R-i[:,None])%L]
  Z=np.diag(w+w[R-i]-M-M[R-i]+cap[P-R])-U+F+F.T
  H=-np.abs(Z); np.fill_diagonal(H,Z.diagonal())
  print(L,R,np.linalg.eigvalsh(Z)[0],np.linalg.eigvalsh(H)[0])
'''
exec(s)
for L in (384,512):search(L)
