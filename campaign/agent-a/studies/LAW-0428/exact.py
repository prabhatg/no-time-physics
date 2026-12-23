"""Audit the integer certificates without a numerical eigensolver."""
for clamp in [0,1]:
    with open('witness%d.txt'%clamp) as f:
        a,b=map(int,f.readline().split())
        v=list(map(int,f))
    assert (a,b)==(11815 if clamp else 11688,10000)
    assert len(v)==4096//(clamp+1) and min(v)>0
    def FD(n):
        x=format(n,'012b')
        f=sum((x+x)[i:i+3].count('1')>=2 for i in range(12))
        d=sum(x[i]!=x[i-1] for i in range(12))
        return f,d
    for i,w in enumerate(v):
        x=i*(clamp+1)+clamp
        F,D=FD(x)
        total=0
        for j in range(clamp,12):
            y=x^(1<<j)
            k=abs(F-FD(y)[0])
            assert 0<=k<=3
            total+=v[y//(clamp+1)]*(a**(3+k)*b**(3-k)-a**(3-k)*b**(3+k))
        assert total<=D*w*(a*b)**3
    ceiling=18264 if clamp else 23673
    assert 10**6*b**24 < ceiling*a**24
    print('clamped',clamp,'rows',len(v),'upper ppm',ceiling)
