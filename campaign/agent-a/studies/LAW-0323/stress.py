from charge import *
from scipy.stats import sem
def main():
    sizes=np.array([10,12,14,16])
    ref=np.array([gap(n,np.zeros(n-1)) for n in sizes])
    for a,k in profiles:
        for s in ([1,-1] if a else [1]):
            u=(np.arange(2048)+1)/2049
            f=2*np.sin(pi*u)**2@profile(u,1-u,a,k,s)/2049
            Y=[]
            for n in sizes:
                x=(np.arange(1,n)[:,None]+(np.arange(512)+.5)/512-.5)/n
                Y.append(gap(n,profile(x,1-x,a,k,s).mean(1)))
            y=(np.array(Y)-ref)/f
            print('averaged',a,k,s,fmt([*y,np.polyfit(1/sizes,y,1)[1]]))
    for n in (22,23,24,25,400,800):
        g=np.random.default_rng(324100+n)
        R=[]
        for j in range(24 if n>=400 else 512):
            u,v=g.random((2,n));i=np.argsort(u)
            D=adj(v[i])
            E,U=np.linalg.eigh(.5j*(D-D.T))
            h=entropy(E,U,((abs(u-.5)<.25)&(abs(v-.5)<.25))[i]) if n>=400 else 0
            R.append([1-(1+(E[-1]/n**2)**2)**-12,h])
        R=np.array(R)
        print('flat n loss entropy SE',n,fmt([*R.mean(0),*sem(R)]),flush=True)
if __name__=='__main__':main()
