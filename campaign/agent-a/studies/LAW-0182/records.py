"""Portable text copy of all scalar streams. Larger native arrays regenerate by digest."""
import sys,base64,lzma,hashlib
from pathlib import Path
names={'s182':['*.obs','*.fields'],'l182':['*.obs','*.fields'],'t182':['*.obs','*.fields','moments'],'b182':['b[46]*'],'e182':['e[01]*'],'g182':['g[0-2]*'],'x182':['e[01]*']}
def filename(tag,i):return Path('records')/('%s-%02d.xz.b64'%(tag,i))
for tag,pats in names.items():
    folder=Path(sys.argv[2])/tag
    if sys.argv[1]=='write':
        assert not list(Path("records").glob(tag+"-*.xz.b64"))
        Path('records').mkdir(exist_ok=True)
        data=bytearray()
        for p in pats:
            for path in sorted(folder.glob(p)):
                data.extend(path.name.encode()+b'\0'+path.read_bytes()+b'\0')
        raw=base64.b64encode(lzma.compress(data))
        for i in range(0,len(raw),130000):
            filename(tag,i//130000).write_bytes(raw[i:i+130000]+b'\n')
    else:
        if sys.argv[1]=='extract':folder.mkdir(exist_ok=False,parents=True)
        raw=b''.join(p.read_bytes() for p in sorted(Path('records').glob(tag+'-*.xz.b64')))
        items=lzma.decompress(base64.b64decode(raw)).split(b'\0')
        for n,v in zip(items[::2],items[1::2]):
            assert n and b'/' not in n and b'..' not in n
            path=folder/n.decode()
            if sys.argv[1]=='extract':path.write_bytes(v)
            assert v==path.read_bytes(),path
        print('VERIFIED records',tag,len(items)//2)
