from exchange import *
for p,n in [((22,20,16),256),((26,25,19),384)]:
    a=evaluate(p,n,[4096,16384])
    np.savetxt('low%d.dat'%n,a,fmt='%.12g')
    if n>256:
        print('drift',abs(a-b).max(axis=0))
        assert abs(a-b).max()<.0001
    b=a
