from panel import *
import sys
data=np.loadtxt(sys.stdin,dtype=int,skiprows=1)
assert data.shape==(264,35)
print('ideal 1e-7 lower ticks d n dimension echo-nonempty T0 L0 dim*T0*L0')
for d in (2,4):
 for n in (128,256,512,1024):
    print(d,n,*ideal(d,n))
print('sample d n size dim lapse agree T L TL all T0 L0 TL0 all0 revT revL revTL revAll revT0 revL0 revTL0 revAll0')
def stat(label,rows):
    print(label,len(rows),*np.sum(rows[:,16:]==1,axis=0))
    return rows
for d in [2,4]:
 for n in [128,256,512,1024]:
    stat(f'new {d} {n}',data[(data[:,0]==d)&(data[:,1]==n)&(data[:,2]>0)])
for lab,rows in [('old',data[data[:,2]==0]),('new',data[data[:,2]>0])]:
    stat(lab+' all all',rows)
    print('empty',lab,*np.sum(rows[:,16:]==-1,axis=0))
    print('agree but wrong',lab,sum((rows[:,18]==1)&(rows[:,17]==0)))
