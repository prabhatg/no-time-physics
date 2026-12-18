import numpy as np
s=np.loadtxt('loop.log',skiprows=1)
d=np.loadtxt([x for x in open('timekernel.log') if x[0].isdigit()])
assert np.max(abs(s[:,:3]-d[:,:3]))==0
assert np.max(abs(s[:,4]-d[:,3]))<1e-6
for n in [12,24,48]:
    sel=(s[:,0]==n)&(s[:,1]==.04)
    B,H=s[sel,7]
    E,T=d[sel,4]
    print('N,B,E,H,T',n,B,E,H,T)
    if n==48:
        # nominal universal metric and proper-time normalization as a rejected test
        theta=np.arcsin(.6)
        for title,g,h in [('spatial',B,H),('temporal',E,T)]:
            print(title,'alpha^-1 G*M^2 ratio',*[round(v,7) for v in [4*np.pi*g,theta**2/(16*np.pi*h),theta**2*g/(4*h)]])
        print('speed A,h; ratio',*[round(v,7) for v in [np.sqrt(B/E),np.sqrt(H/T),np.sqrt(B*T/(H*E))]])
        assert abs(1-B/E)>.1 and abs(1-H/T)>.1
        assert B*T>H*E
print('refine N24 to N48 at q=2pi/N and fixed q')
for t in [0,1]:
    a,b=s[(s[:,1]==.04)&(s[:,2]==t)][-2:]
    print(t,round(b[7]/a[7]-1,7),round(b[8]/a[7]-1,7))
    assert abs(b[7]/a[7]-1)<.1
