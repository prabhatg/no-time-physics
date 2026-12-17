import numpy as np
s=np.loadtxt('spectra.log',skiprows=1)
m=np.loadtxt('models.log',skiprows=1)
print('i stage highY p_phase E_total E_above4 signedEnergyRatio nontransverse')
for i in range(len(m)):
 row=m[i]
 assert row[10]<1e-8 and row[11]<1e-8 and row[9]<100 and row[9]*row[7]<.00569
 for j in [-1,0,1]:
  a=s[(s[:,0]==i)&(s[:,1]==j)&(s[:,2]>0)]
  if not len(a): continue
  h=a[a[:,2]>4].sum(0)
  t=a.sum(0)
  E=s[(s[:,0]==i)&(s[:,1]==j),10].sum()
  if j!=0:assert abs(E/row[7]/(1 if j==-1 else row[8])-1)<1e-8
  print(i,j,*['%.8g'%x for x in [h[4]/t[4], t[6]/np.sqrt(t[4]*t[5]), E,h[10]/E,(t[7]-t[8])/E,t[9]/E]])
