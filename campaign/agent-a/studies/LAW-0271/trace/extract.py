"""Full parent raw records to compact signed integer intervals."""
from decimal import Decimal as D,ROUND_FLOOR,getcontext
from pathlib import Path
from base64 import b85encode
import contextlib,zlib,struct,sys,hashlib
getcontext().prec=100
root=Path(sys.argv[1])
def rows(tag):
    raw=(root/(tag+'.raw')).read_bytes()
    print('#',tag,hashlib.sha256(raw).hexdigest())
    x=[];q=[]
    for j,row in enumerate(raw.decode().splitlines()):
        r=row.split()
        if tag!='late' and j<1920:continue
        if tag=='late' and j==0:continue
        assert D(r[0])*4==j
        k,d,v=map(D,r[1:4])
        e=k+d+v
        assert D('.49995')<=e<=D('.50005')
        q.append(abs(D(r[8])))
        z=(-2*k+2*d+4*v)*2000
        x.append(int(z.to_integral_value(rounding=ROUND_FLOOR)))
    print('# max_abs_Q',tag,max(q))
    return x

for name,tags in [('primary',['base','fine']),('controls',['other','box','larger'])]:
    with open(name+'.dat','w') as out, contextlib.redirect_stdout(out):
        for tag in tags:
            x=rows(tag)
            if tag=='fine':x+=rows('late')
            blob=b85encode(zlib.compress(struct.pack('<%dh'%len(x),*x),9)).decode()
            print(tag,len(x),len(blob))
            for i in range(0,len(blob),128):print(blob[i:i+128])
