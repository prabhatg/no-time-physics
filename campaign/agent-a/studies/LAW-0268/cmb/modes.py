from bridge import calc,nat,np
from scipy.interpolate import CubicSpline
def show(label,*x):print(label,*['%.9g'%i for i in x])
def table(K,step,h):
    k=h*np.arange(round(-.7/h),round(3.3/h)+1)
    N,theta,v=calc((.1,nat,0,1,K,1),k,step)
    B=CubicSpline(k,np.log(v[0]))
    ids=[0.,.1,.5,1,1.5,2,2.5,3]
    show('K step h N theta',K,step,h,N,theta)
    for i in ids:
        show('k As1e9 ns running',i,np.exp(B(i)),1+B(i,1),B(i,2))
    return k,v,B
if __name__=='__main__':
    bands=[]
    for K,step,h in [(130,.0025,.025),(130,.00125,.0125),(350,.00125,.0125)]:
        k,v,b=table(K,step,h)
        bands.append(b)
    grid=np.linspace(-.25,2.15,4801)
    for x,y in zip(bands,bands[1:]):
        err=[np.max(abs(x(grid,d)-y(grid,d))) for d in range(3)]
        show('max_error_logP_tilt_running',*err)
    np.savetxt('spectrum.csv',np.array([k,*v[:3]]).T,delimiter=',',fmt='%.13g',header='logk,power1e9,angular,correlation')
