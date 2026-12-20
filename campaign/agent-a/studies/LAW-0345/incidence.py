import numpy as np
from flint import arb as A,ctx
ctx.prec=130
rng=np.random.default_rng(34501)
N=65536
def short(a):
    return a.str(10)
print("mu mean silent minimum_RSD independent_roots_1pct count_roots_1pct mean_total")
with open('incidence.dat','w') as output:
    print('mu generation k count',file=output)
    for key,mu in [('0.1',A(1)/10),('0.3',A(3)/10),('critical',A(12).sqrt()),('6',A(6))]:
        b=A(1) if key=='critical' else mu**2/12
        p=(-b).exp()
        print(key,*map(short,(b,p,(p/(1-p)).sqrt(),A(10001).log()/b,10000/b)),short(1/(1-b)) if b<1 else 'infinite')
        n=rng.poisson(float(b),N)
        m=rng.poisson(n*float(b))
        for generation,Y,prob in [(1,n,p),(2,m,(b*(p-1)).exp())]:
            for k,v in enumerate(np.bincount(Y)):
                print(key,generation,k,v,file=output)
            observed=np.mean(Y==0)
            mid=(observed+1.96**2/(2*N))/(1+1.96**2/N)
            half=1.96*np.sqrt(observed*(1-observed)/N+1.96**2/(4*N*N))/(1+1.96**2/N)
            print(generation,'silent_obs_Wilson95_theory, count_p025_p50_p975','%.8g %.8g %.8g'%(observed,mid-half,mid+half),short(prob),*np.quantile(Y,[.025,.5,.975]))
            assert abs(observed-float(prob))<=5*np.sqrt(float(prob*(1-prob))/N)+1/N
        probs=[1-(-b*A(1)/100/(1-A(j)/10)**2).exp() for j in [-2,0,2]]
        P=probs[0]*probs[1]*probs[2]
        print('three_nonempty',short(P),'central_2048_multiplier',short(204800/b))
