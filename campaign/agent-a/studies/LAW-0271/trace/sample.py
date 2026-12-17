from base64 import b85decode
import zlib,struct
from fractions import Fraction
import numpy as np
peaks={r[0]:list(map(Fraction,r[1:])) for r in (s.split() for s in open("maxima.dat"))}
for name in ('primary','controls'):
    f=iter(open(name+'.dat'))
    for s in f:
        if s.startswith('#'):continue
        tag,n,b=s.split();n=int(n);b=int(b)
        blob=''.join(next(f).strip() for _ in range((b+127)//128))
        assert len(blob)==b
        a=np.array(struct.unpack('<%dh'%n,zlib.decompress(b85decode(blob))),dtype=np.int64)
        print(tag,'samples',n,'negative',sum(a<0),'near-zero-nonnegative',sum(a==0),'min_at',480+a.argmin()/4,'min_bin',a.min())
        assert abs(a).max()<10000
        for d in [40,160]:
            lo=[]
            for thin in (1,2):
                y=a[::thin]
                c=np.r_[0,np.cumsum(y[1:]+y[:-1])]
                m=d*4//thin
                v=c[m:]-c[:-m]
                j=v.argmin()
                low=Fraction(int(v[j])*10,2*m*10001)
                high=Fraction((int(v[j])+2*m)*10,2*m*9999)
                print('window_step_start_worst',d,thin*.25,480+j*thin/4,'%.7f'%float(low),'%.7f'%float(high))
                assert low>Fraction(1,100)
                assert low>peaks[tag][0]**2
                if d==40 and thin==1:
                    print('max_J_squared_and_four_margins','%.9f %.9f %.9f %.9f %.9f'%(float(peaks[tag][0]**2),*[float(low-q**2) for q in peaks[tag]]))
