import mpmath as mp
def result(T,dps):
    mp.mp.dps=dps
    p=mp.pi
    c=4/mp.sqrt(6)
    a=p/24
    def integrals(y):
        if y<=0 or y>=T*T:return (0,)*4
        v=a*y*y
        poly=1-9*v+8*v*v-4*v**3/3
        e=mp.exp(-v)
        K=poly*e
        L=v*(-9+16*v-4*v*v-poly)*e
        h=T*mp.sqrt(T*T-y)
        b=mp.acosh(T/mp.sqrt(y))
        i=(h-y*b)/2
        j=(h*(2*T*T-y)-y*y*b)/8
        return (i*K,j*K,4*j*K+(18*j-2*y*i)*L/15,i*e)
    pts=sorted(set([0,1,3,6,10]+[x for x in [16,24,40,T*T] if x<=T*T]))
    # exact integral to T² via physical support
    vals=[2*p*mp.fsum(mp.quad(lambda y:integrals(y)[k],[x,z]) for x,z in zip(pts,pts[1:])) for k in range(4)]
    return c*(vals[0]-1),c*vals[1],c*vals[2],vals[3]/T**2
print("T B1 B[t²] dB1/deps links/T² max difference 32 vs 48 digits")
for T in [4,8,16,32,64]:
    low=result(T,32)
    high=result(T,48)
    err=max(abs(l-h) for l,h in zip(low,high))
    print(T,*(mp.nstr(v,13) for v in high),mp.nstr(err,3))
    assert err<mp.mpf('1e-19')
assert max(abs(x-y) for x,y in zip(high[:3],[0,-2,-6]))<.01
