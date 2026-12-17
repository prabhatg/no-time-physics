"""Integer proposals at k=10. Units chosen to avoid rounded floating tests."""

def ceiling(cond, right):
    lo, hi = -1, right
    assert cond(hi)
    while hi-lo > 1:
        m=(lo+hi)//2
        if cond(m):
            hi=m
        else:
            lo=m
    return hi

S=100000
def safe(r,u):
    # (sinh x)^2 <= x²/(1-x²/6)² where x = r / 20000
    d=20000**2
    a=6*d-r*r
    return (
        100*36*r*r*d*S*100 < (999*S//10-101*u)*a*a)

print("N,u100000,t100000,r1000,c_million")
for n in range(128,1025):
    u=ceiling(lambda u: 20000*n*u**4 >= (20000+3*n)*S**4,S)
    t=ceiling(lambda t: 20000*t*t >= (10000+3*n)*S*S,S)
    r=ceiling(lambda r: not safe(r,u),2000)-1
    num=8*n*u*u*101**4*t*10**6
    den=10000*S**3*100**4
    print(n,u,t,r,(num+den-1)//den,sep=',')
