import numpy as np,csv
from shells import S,proper,rate,a,b,D,M,writer
def assemble(r,w,alt=False):
    m=0.
    for R,u in zip(r,w):
        m=R*np.log(np.exp(m/R)+u/R) if alt else m+u*S(R,m)-u*u/(2*R)
    return m
def metric(r,w):
    # Solve the angular junction condition for each successive vacuum mass.
    # Compute lapse constants from the exterior inward.
    m=[0.]
    for R,u in zip(r,w):
        new=S(R,m[-1])-u/R
        assert new>0
        m.append(R*(1-new**2)/2)
    k=np.ones(len(m))
    for i in reversed(range(len(r))):k[i]=k[i+1]*S(r[i],m[i+1])/S(r[i],m[i])
    return np.array(m),k
def stations(r,w,alt=False):
    # Simultaneous centered insertion derivatives at each gap.
    x=np.r_[r[0]/2,(r[1:]+r[:-1])/2,r[-1]+4]
    eps=1e-5
    m=0.
    y=np.zeros((2,len(x)))
    for i,R in enumerate(np.r_[r,0]):
        u=np.array([eps,-eps])
        y[:,i]=x[i]*np.log(np.exp(m/x[i])+u/x[i]) if alt else m+u*S(x[i],m)-u*u/(2*x[i])
        if i==len(r):break
        if alt:
            y[:,:i+1]=R*np.log(np.exp(y[:,:i+1]/R)+w[i]/R)
            m=R*np.log(np.exp(m/R)+w[i]/R)
        else:
            y[:,:i+1]+=w[i]*S(R,y[:,:i+1])-w[i]**2/(2*R)
            m+=w[i]*S(R,m)-w[i]**2/(2*R)
    return x,(y[0]-y[1])/(2*eps)
def cases():
    for n in [1,2,8,64,512]:
        for total in [0,.3,1.2]:
            w=1+.4*np.sin(1.7*np.arange(n)+.31)
            yield np.linspace(4,24,n),total*w/w.sum()
    rng=np.random.default_rng(106)
    for _ in range(128):
        n=rng.integers(2,65);r=np.sort(rng.uniform(4,24,n));w=rng.lognormal(size=n)
        yield r,rng.uniform(.1,1.4)*w/w.sum()
def mixed(r,w):
    # Independently perturb the proper masses. Test the two first-layer cross susceptibility.
    def H(x,y):return assemble(r,w+np.array([x,y]))
    e=1e-4
    return (H(e,e)+H(-e,-e)-H(e,-e)-H(-e,e))/(4*e*e)
if __name__=='__main__':
    with open('assembly.csv','w') as f,open('layers.csv','w') as h:
        t=writer(f,'id layers proper ADM mass_error weight_error alternative_error naive_error split_error')
        u=writer(h,'id station radius proper_insert derivative metric alternative')
        for j,(r,w) in enumerate(cases()):
            m,k=metric(r,w)
            x,z=stations(r,w);alt=stations(r,w,True)[1]
            expected=k*S(x,m)
            split=assemble(np.repeat(r,2),np.repeat(w/2,2))
            row=[j,len(r),sum(w),m[-1],abs(m[-1]-assemble(r,w)),max(abs(z-expected)),max(abs(alt-expected)),max(abs(1-expected)),abs(split-m[-1])]
            t.writerow(row)
            for i in range(len(x)):u.writerow([j,i,x[i],0,z[i],expected[i],alt[i]])
            if j in (2,14):print('case',row)
    for mass in [.95,.5]:
        w=np.array(proper(mass))
        print('mixed',mass,mixed([a,b],w),-S(a,mass)/(b*S(b,mass)))
    v=np.loadtxt('assembly.csv',delimiter=',',skiprows=1)
    print('cases, stations, largest residuals',len(v),int(sum(v[:,1]+1)),v[:,4:].max(0))
