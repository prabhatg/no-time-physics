"""Reproduce the paired comparisons and independent periodic-kernel control."""
from probe import np,box,width,dist
from scipy.stats import t
def summary(tag,a):
    print(tag,'mean',*np.round(a.mean(0),8),'half95',*np.round(t.ppf(.975,7)*a.std(0,ddof=1)/np.sqrt(8),8))
G=np.loadtxt('probe_grid.dat')
rows=[line.split() for line in open('probe.dat')]
assert len(rows)==16
print('missing preparations',sum(r[2]=='0' for r in rows))
assert all(len(r)==54 and r[2]=='1' for r in rows)
a=np.asarray(rows,float)
flat=box(dist/width)
print('ideal continuum near, far',*flat)
grid=G[(G[:,0]==1)&(G[:,1]==200),3:5].T.ravel()
for n in [512,1024]:
    b=a[a[:,1]==n]
    assert np.array_equal(b[:,0],np.arange(8)) and b[:,3:11].min()>0
    print('n min size',n,b[:,3:11].min())
    for label,u,v in [('S,B',15,23),('scale,held-out q errors',23,27),('bright, held-out gaps',27,34),
                      ('slope,noise,spatial relative offsets',34,38),('cross S,B,corrected,affine',38,42),
                      ('count and inferred baselines',42,47),('noise results',47,50),('fixed coupling bright differences',50,54)]:
        summary(label,b[:,u:v])
    print('negative offset hosts',(b[:,35]<0).sum(),'invalid inversion count',(b[:,43:47]<0).sum())
    summary('paired far minus near, T and X',np.c_[b[:,16]-b[:,15],b[:,18]-b[:,17]])
    summary('absolute differences from product grid',abs(b[:,15:19]-grid))
    print('gate, split threshold, grid control',*(np.mean(b[:,24:27],0)<.05),.05*np.sqrt(np.prod(flat)),*(np.mean(abs(b[:,15:19]-grid),0)<.1))
summary('paired count refinement S and corrected split',(a[1::2]-a[::2])[:,[15,16,17,18,40]])
for L in [1,2,4]:
    B=G[(G[:,0]==L)&(G[:,1]==200*L)]
    for row in B:
        m=int(row[1]);d=row[2]; h=round(m*width/(2*L))
        k=np.arange(1,m); y=k*np.pi/m
        discrete=np.sum(abs(1/np.tan(y))*np.sin(k*np.pi*d/(2*L))**2*(np.sin(h*y)/(h*np.sin(y)))**2)/m
        assert abs(discrete-row[4])<1e-10
        K=100000;k=np.arange(1,K+1)
        continuous=2/np.pi*np.sum(np.sin(k*np.pi*d/(2*L))**2*np.sinc(k*width/(2*L))**2/k)
        tail=1/(np.pi*(np.pi*width/(2*L))**2*K**2)
        print('Fourier L,d,discrete,continuum,tail',L,d,discrete,continuous,tail)
    assert (B[:,5]>B[:,6]).all()
    if L==1:assert abs(B[0,4]-B[1,4])<1e-10
    if L==2:pred=B[:,5]/4
    if L==4:print('inverse-square relative errors',*abs(pred/B[:,5]-1))
    print('max change grid',np.max(abs(B[:,3:6]-G[(G[:,0]==L)&(G[:,1]==100*L),3:6])))
