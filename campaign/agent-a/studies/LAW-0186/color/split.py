from model import *
for q in [0,.5,1]:
    shifted=m*m+2*q*h
    d=sqrt(shifted*(shifted+4*h))
    e0=2*asinh(sqrt(shifted)/(2*sqrt(h)))
    print('q d E0 xi',q,fmt([d,e0,np.exp(-e0)]))
    for n in [1,3]:
        print('N L R pure two-state one-pair overlap eff0 eff2 eff8 eff32 min next')
        for L in [8,12,16]:
            H=Strip(n,L,q)
            H.vacuum()
            for r in ([1,2,3,4,5,6,7,8,9,10] if L==12 else [2,6,8]):
                a=(L-r)//2
                y=H.sector(a,a+r)
                assert y[-2]>-1e-11 and y[-1]>=y[2]>0
                assert min(y[i]-y[i+1] for i in [4,5,6])>-1e-8
                print(n,L,r,fmt(y))
