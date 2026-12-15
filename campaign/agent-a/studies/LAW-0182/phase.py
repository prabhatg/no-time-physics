from score import *
u,v,t=map(Path,sys.argv[1:])
def pair(x):
    return '%.5f(%.5f)'%(x.mean(),x.reshape(16,-1).mean(1).std(ddof=1)/4)
def corr(x):
    return '%.3f'%np.corrcoef(x[:-1],x[1:])[0,1] if np.ptp(x)>1e-8 else '-'
for f in sorted(u.glob('b[46][01]*'),key=lambda f:(f.name[1],float(f.name[3:]),f.name[2])):
    a=np.loadtxt(f).T
    print(f.name,'moves',int(a[1,-1]),'h','%.5f(%.5f)'%(a[6].mean(),a[6].reshape(20,-1).mean(1).std(ddof=1)/np.sqrt(20)),'def %.6f'%a[5].mean(),'lag1 P,h',corr(a[4]),corr(a[6]))
for m in ['.10652','.2','.33']:
    for h in '01':
        a=np.loadtxt(v/('e'+h+m))[256:].T
        assert a.shape==(17,512)
        print('sea',m,h,'accept %.4f moves %d'%(a[1].mean(),a[2].sum()),'h',pair(a[6]),'def',pair(a[5]),'lag P,h,det',corr(a[4]),corr(a[6]),corr(a[3]))
        for n,X in [('xy',(a[8:11]+a[11:14])/2),('held z',a[14:])]:
            print(n,*map(pair,X))
    print('quadratic, nominal 4pi h',4*np.pi*(1/(np.cosh(8*np.arcsinh(float(m)/2))-1)+.04229090345),4*np.pi*np.mean([np.loadtxt(v/('e'+h+m))[256:,6] for h in '01']))
print('B target W2 L6')
stat(t,2,6,1)
static(t,2,6)
