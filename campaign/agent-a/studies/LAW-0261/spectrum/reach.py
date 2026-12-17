from flint import arb as R,ctx
ctx.prec=120
m=9059;M=R("2.435e18"); f2=R(".938272")*M
g=R("106.75")
D=m*m*f2/32; H=(D/3).sqrt()/M; pi=R.pi()
s0=pi**2*g*m**4/30
gamma=m**3/(32*pi*f2)
seed=4*(R(".08")/pi)**2*gamma
N=R(".2")
# worst case until the first crossing of T=2m
red=(-3*N/2).exp()-16*s0/D*(4*N).exp()-R("1.01")*gamma/H*N*(2*N).exp()
print('lower D/H share',red)
assert red>R(".73")
def cert(q,grid=200,step=200,scale=1,L=0,upper=None,spacing=600,seedScale=1):
    # Fixed physical cells. Both endpoints must qualify at every mass.
    Q=q if upper is None else upper
    if upper is None:assert q%grid==0 and grid%20==0
    e=q//grid if upper is None else spacing
    i0=(3*Q+10*e-1)//(10*e)
    i1=(13*q)//(20*e)
    w=[R(0) for _ in range(2*i1+1)]
    n=0
    for i in range(i0,i1):
        for j in range(i0,i1):
            lo=i*e; hi=lo+e; yl=j*e; yh=yl+e
            Al=(q*q-m*m)-2*m*(hi+yh)
            Ah=(Q*Q-m*m)-2*m*(lo+yl)
            if Al<2*hi*yh or Ah>4*lo*yl: continue
            # Ah is 2A_max, Bh is 2B_max
            Bh=Ah+2*m*yl
            if (Ah-2*lo*yl)**2>4*yl**2*(lo**2-L**2):continue
            t=R(4*lo*yl-Ah)-R(4*L**2*yh**2)/Al
            if not t>=0:continue
            w[i+j+2]+=e**2*(4*R(q*q-m*m)*m*m*t/(Ah*Bh**2)+8*R(m*yl)**2/(Ah*Bh))
            n+=1
    pot=R(scale)*R(q*q)*R(".06")/(f2*2*pi**2*m)
    def lower(t,u):
        gg=R(seedScale)*seed*(1-(u/m)**2)**R("1.5") if u<m else R(0)
        if t==0:return gg
        z=(-e/t).exp()
        s=R(0)
        for c in w[::-1]:s=s*z+c
        return gg+pot*s*(1-(-m/u).exp())/((1+(-q*R(".30")/u).exp())*(1+(-q/u).exp()))
    nstar=R(0)
    for k in range(1,2*step+1):
        t=R(m)*(k-1)/step
        u=R(m)*k/step
        rate=lower(t,u)*red*D/(4*H*s0)-(u/m)**4
        if not rate>0:
            if upper is not None:return n,None
            print('failed positive rate',q,k,rate)
            assert scale!=1
            return
        nstar+=((u/m)**4-(t/m)**4)/(4*rate)
        if upper is None and k in [step,2*step]:
            print("Q cells Tmax/m Nbound success",q,n,k//step,nstar,nstar<N)
            if scale==1:assert nstar<N
    return n,nstar
if __name__=="__main__":
    for q in [60000,65000,90000]:cert(q,200)
    for scale in ('.1','.01'):
        print("exploratory cut retention",scale)
        for q in (60000,65000,90000):cert(q,200,200,scale)

    # Upper bound on pole alone at T=m. No inflow beyond D in this rival.
    for q in (60000,65000,90000):
        r=R(q)/m;w=r*r-1
        # tail Fermi difference ≤ exp(-w/2)
        ub=12*gamma*r*r*w*(w+R(".5"))*(-w/2).exp()*D/(4*H*s0)
        print("pole margin upper",q,ub)
        if q>=65000:assert ub<1

    print("Uniform Dirac mass envelope")
    for q in (60000,65000,90000):cert(q,L=m)
