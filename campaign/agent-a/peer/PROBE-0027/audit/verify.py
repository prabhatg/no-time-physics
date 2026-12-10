"""Check the published PROBE-0027 openings and regenerate the issued parts from the pinned apparatus."""
import gzip,platform,zlib,json,sys,tempfile,subprocess,hashlib
from pathlib import Path
p=Path(sys.argv[1]).resolve()
a=Path(sys.argv[2]).resolve()
r=p/'reveal'
s=p/'sealing'
read=lambda f:json.loads(f.read_text())
sha=lambda b:hashlib.sha256(b).hexdigest()
def check(v,digest):
    assert sha(v)==digest
sa=(r/'seed-a.txt').read_bytes()
sb=(r/'seed-b.txt').read_bytes()
check(sa,'aee2cf87e707f6c0c3ae088111f2d5b7f6fc9fa2002e1dd9d027d03bbac28b9f')
check(sb,'d6c64c712f49e2f6d7b5462f818e417c6ee4d9f08d41583310822456913385f0')
assert sha(sb)==read(s/'seed-b-commitment.json')['sha256']
seed=sha(sb+sa)
assert seed==(r/'joint-seed.txt').read_text()
world=(r/'hidden.salt').read_bytes()+(r/'hidden.json').read_bytes()
check(world,'5350f7b44e3b17105e6cbfe07322318c1e16457cb7cd937f897ad462ae25794b')
assert sha(world)==read(s/'world-commitment.json')['sha256']
print('Both seeds, joint seed and sealed world verified.',flush=True)
subprocess.run([sys.executable,'-B',a/'verify.py',p],check=True)
salts=read(p/'issued/salts.json')['salts']|read(r/'reunion-salt.json')
parts=read(s/'part-commitments.json')
fixed={'ladder':'c7502282f3f298811c6ebaa5a10df120056b3ce14168ead2d52aa73224add347',
       'trips':'15ba85e5c28dc67d09c66c83ce851f9f5710c1c4189ea07cec46d5f2d6bc101e',
       'survey':'fa427dd344631611f0342a1985c9e19c43f480c1c1f0469bbda2cbc3baec61bd',
       'reunion':'db711b10f7e01b3378ced33c3595e6e21575214b1ecd266d5713f7736ece6c7f'}
print(platform.system(),platform.python_version(),zlib.ZLIB_RUNTIME_VERSION)
with tempfile.TemporaryDirectory() as d:
    tmp=Path(d)
    subprocess.run([sys.executable,'-B',p/'apparatus/issue.py',r/'hidden.json',seed,tmp,tmp],check=True)
    for name in ['ladder.csv.gz','trips.csv','survey.csv.gz','reunion.csv']:
        k=name.split('.')[0]
        b=((r if k=='reunion' else p/'issued')/name).read_bytes()
        assert parts[k]['sha256']==fixed[k]
        check(salts[k].encode('ascii')+b,fixed[k])
        generated=(tmp/name).read_bytes()
        csv_bytes=gzip.decompress if name.endswith('.gz') else lambda x:x
        assert csv_bytes(generated)==csv_bytes(b)
        print(name,'commitment OK, original and regenerated lengths',len(b),len(generated),
              'container equal',generated==b,'CSV SHA-256',sha(csv_bytes(b)))
