"""Post-replay independent scalar energy ledger and two-amplitude spinor reference."""
import cmath
import csv
import gzip
import json
import math
from pathlib import Path

def micro(spec,word,charge):
    q=list(spec['initial']); src=spec.get('source',1); rec=charge; src0=src
    calls=iter(word); order=0; impulse=0; trigger=0; cnt=0; blocked=0
    a=b=1/math.sqrt(2)
    for token in spec['word']:
        typ=token[0]
        if typ=='R':break
        i,j=map(int,token[1:]); before=q[0];order+=1
        if typ=='C':
            if next(calls)=='1':q[i],q[j]=q[j],q[i]
        else:
            stored=src if typ=='S' else rec
            target={(1,0,0):(0,1,-1),(0,1,-1):(1,0,0)}.get((stored,q[i],q[j]))
            if target:
                stored,q[i],q[j]=target
                if typ=='S':src=stored;cnt+=1
                else:rec=stored
            elif typ=='S' and (q[i],q[j]) in ((0,0),(1,-1)):
                blocked+=1
        delta=q[0]-before
        if delta and not trigger:
            half=.43*abs(delta)/2; C=math.cos(half);S=math.sin(half)
            ny=math.copysign(.6,delta);nz=.8
            a,b=(C-1j*nz*S)*a-ny*S*b,ny*S*a+(C+1j*nz*S)*b
            impulse+=abs(delta)
            if spec.get('threshold') and impulse>=spec['threshold']:trigger=order
    A=cmath.exp(2j*math.pi*(impulse%13)/13); B=2*a.conjugate()*b; X=A.conjugate()*B
    energy=2*(math.sqrt(2)-1);W=(src0-src)*energy;Q=(rec-charge)*energy
    gas=sum(math.sqrt(1+x*x) for x in q)-sum(math.sqrt(1+x*x) for x in spec['initial'])
    assert abs(W-Q-gas)<1e-12
    assert sum(q)==sum(spec['initial'])
    return [A.real,A.imag,B.real,B.imag,X.real,X.imag,trigger],[W,Q,W*Q,cnt,blocked,gas]

def check():
    inp=json.loads(Path('inputs.json').read_text()); eid=inp['id']; n=0; worst=0.
    with gzip.open('records.csv.gz','rt') as f:
        for row in csv.reader(f):
            if row[0]=='held':continue
            cond,world,ch,word=row[:4]; ref=list(map(float,row[5:]));c,e=micro(inp['conditions'][cond],word,int(ch))
            err=max(abs(x-y) for x,y in zip(ref,c if eid[0]=='T' else e,strict=True));worst=max(worst,err);n+=1
    assert worst<1e-10
    print(f'{eid}: independent scalar mechanics and spinor readouts verified for {n} weighted records; max rounded-table discrepancy {worst:.3g}')
if __name__=='__main__':check()
