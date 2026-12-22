"""Reproduce frozen virtual trial. Generate at most once with 'new' before reveal."""
from circuit import *
from pathlib import Path
import sys,secrets,hashlib
def keyhash(seed):return hashlib.sha256(seed).hexdigest()
def labels(seed):return np.random.default_rng(int.from_bytes(seed,'big')).integers(0,2,(2,64))
def simulate(seed):
    noise=np.random.default_rng(424)
    for l,bits in zip([100,200],labels(seed)):
        p=line(l)
        for b in bits:
            y=signal(p,int(b),delay=noise.uniform(-2,2,14),loss=noise.uniform(0,.01,14),phase=noise.uniform(-5,5))
            yield y+.01*(noise.normal(size=N)+1j*noise.normal(size=N))
if __name__=='__main__':
    if 'new' in sys.argv:
        seed=secrets.token_bytes(32)
        with open('reveal.txt','x') as f:print(seed.hex(),file=f)
        with open('seal.txt','x') as f:print(keyhash(seed),file=f)
        np.save('masked.npy',np.array(list(simulate(seed))))
    else:
        seed=bytes.fromhex(Path('reveal.txt').read_text())
        assert keyhash(seed)==Path('seal.txt').read_text().strip()
        from classify import classify
        decision=classify(np.array(list(simulate(seed))))
        assert decision==Path('choices.txt').read_text()
        for l,bits,s in zip([100,200],labels(seed),decision.splitlines()):
            print(l,'truth',''.join(map(str,bits)))
            print(l,'calls',s)
            for b in (0,1):print('class count wrong',b,sum(bits==b),sum(x==b and str(x)!=c for x,c in zip(bits,s)))
