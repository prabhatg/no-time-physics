"""Explicit nine-spin and pointer amplitudes, kept as columns X with rho=X X†."""
from spin_ops import np, casimir, projector, top
from itertools import product
from fractions import Fraction as Q
from math import comb
from functools import lru_cache
import csv
FAULTS=['intact','slip','damage']
READS=['none','W','V','WV','VW','WD']
TOL=1e-11
BASIS=np.zeros((16,5))
for i in range(16):
    r=i.bit_count()
    BASIS[i,r]=1/np.sqrt(comb(4,r))
PB=top([2]*4)
assert np.max(abs(PB-BASIS@BASIS.T))<TOL
START=np.kron(BASIS,np.eye(32))/np.sqrt(160)
SINGLET=np.array([0,1,-1,0])/np.sqrt(2)
P1=np.outer(SINGLET,SINGLET)
assert abs(np.trace(P1@top([2,2]))/3)<TOL and abs(np.trace(P1)/4-.25)<TOL
pairs={'W':(4,7),'V':(4,3),'D':(5,3)}

def apply(X,axes,matrix):
    axes=list(axes)
    tensor=X.reshape((2,)*9+(-1,))
    dst=list(range(len(axes)))
    z=np.moveaxis(tensor,axes,dst)
    v=matrix@z.reshape(2**len(axes),-1)
    return np.moveaxis(v.reshape(z.shape),dst,axes).reshape(X.shape)

def control(fault,mask='1111'):
    seq=[(i,4+i) for i,b in enumerate(mask) if b=='1']
    if mask=='1111':
        if fault=='slip':seq.pop()
        if fault=='damage':seq.append((7,8))
    return seq

def route(X,seq):
    Y=X.reshape((2,)*9+(-1,))
    for a,b in seq:Y=Y.swapaxes(a,b)
    return Y.reshape(X.shape)

def rat(v):
    r=Q(float(v)).limit_denominator(2**18)
    assert abs(float(r)-v)<TOL, (v,r)
    return r

def weight(X):
    return rat(np.sum(X*X))

def save(f,data):
    with open(f,'w',newline='') as stream:
        w=csv.DictWriter(stream,fieldnames=list(data[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(data)

def pulse(register,label,pos):
    # Controlled NOT on an initially blank bit, or its own inverse if used again.
    result=np.zeros_like(register)
    for j,X in enumerate(register):
        sing=apply(X,pairs[label],P1)
        result[j]+=X-sing
        result[j^(1<<pos)]+=sing
    return result

def diagnostic(fault,policy):
    seq=control(fault)
    word='' if policy=='none' else policy
    m=len(word)
    seed=route(START,seq)
    pointer=np.zeros((2**m,)+seed.shape)
    pointer[0]=seed
    for t,key in enumerate(word):
        pointer=pulse(pointer,key,m-1-t)
    # A retained record is copied into a blank tape by swapping the pointer
    # and tape registers. Distinct tape addresses are orthogonal.
    records=[]
    for j,X in enumerate(pointer):
        back=route(X,seq[::-1])
        records.append(dict(fault=fault,policy=policy,outcomes=format(j,'0'+str(m)+'b') if m else '',
                            mass=weight(X),recovered=weight(apply(back,range(4),PB))))
    assert sum(x['mass'] for x in records)==1
    # On a separate copy unwrite coherently before storage reversal.
    for t,key in reversed(list(enumerate(word))):
        pointer=pulse(pointer,key,m-1-t)
    restored=route(pointer[0],seq[::-1])
    err=max(np.max(abs(restored-START)),np.max(abs(pointer[1:]),initial=0))
    assert err<TOL
    out=dict(fault=fault,policy=policy,first=Q(0),second=Q(0),both=Q(0),
             recovered=sum(x['recovered'] for x in records),unwrite=weight(apply(restored,range(4),PB)))
    for x in records:
        a,b=(x['outcomes']+'00')[:2]
        out['first']+=int(a)*x['mass']
        out['second']+=int(b)*x['mass']
        out['both']+=int(a+b=='11')*x['mass']
    return records,out

@lru_cache(None)
def clock(n):
    dims=[3]*n
    PA=top(dims)
    joint=projector(np.linalg.eigh(casimir(dims+[2]*4,range(n+4))),0)
    return PA/(3**n),joint

def ports():
    rows=[]
    off=[]
    for n,code in product([1,2],range(16)):
        mask=format(code,'04b')
        h=mask.count('1')
        left,gate=clock(n)
        pa=rat(np.trace(left))
        pb=rat(np.trace(PB)/16)
        baseline=None
        for f in FAULTS:
            moves=control(f,mask)
            X=route(START,moves).reshape(16,-1)
            rho=X@X.T
            if baseline is None:baseline=rho
            assert np.max(abs(rho-baseline))<TOL
            if code==15: assert np.max(abs(rho-np.eye(16)/16))<TOL
            pair=np.kron(left,rho)*float(pb)
            hprob=rat(np.sum(pair*gate.T))
            arrival=rat(np.trace(pair))
            span=sum((10,13)[int(c)] for c in mask)
            for e in (-1,0,1):
                mark=span+e
                on=mark>=51
                assert on==(mask=='1111')
                off.append(dict(fault=f,n=n,mask=mask,offset=e,reading=mark,full=int(on)))
            sent=n+4+2+4+5+1
            heat=n+4+2+h+(h+1)*pb+arrival
            unused=4-h+5-(h+1)*pb+1-arrival
            assert heat+unused==sent
            rows.append(dict(fault=f,n=n,mask=mask,span=span,arrived=arrival,hit=hprob,
                      gap=n-2,A_only=pa*(1-pb),B_only=pb*(1-pa),neither=(1-pa)*(1-pb),
                      no_port_hit=arrival-hprob,miss=1-hprob,actual_swaps=len(moves)*pb,
                      supplied=sent,heat=heat,unused=unused))
    save('control.csv',rows)
    save('marks.csv',off)

def budget(row):
    # One issued full-load n=1 preparation. Reserve five tokens for each direction.
    m=0 if row['policy']=='none' else len(row['policy'])
    pb=Q(5,16)
    for retained in (True,False):
        supplied=5+2+4+10+1+4
        heat=5+2+4+pb*(10+1+2*m)
        unused=(1-pb)*15+pb*(4-2*m)
        assert supplied==heat+unused
        restored=row['recovered' if retained else 'unwrite']
        yield dict(fault=row['fault'],policy=row['policy'],mode='tape' if retained else 'reverse',
                   B_rejected=1-pb,test_pass=pb*restored,test_fail=pb*(1-restored),supplied=supplied,
                   heat=heat,unused=unused,swaps_both_ways=2*len(control(row['fault']))*pb,
                   pointer_pulses=pb*m,reset_pulses=pb*m,tape_blanks_used=pb*m*int(retained),
                   result_bits_kept=pb*m*int(retained))

if __name__=='__main__':
    ports()
    records,stats,costs=[],[],[]
    for f,policy in product(FAULTS,READS):
        branches,row=diagnostic(f,policy)
        records.extend(branches)
        stats.append(row)
        costs.extend(budget(row))
    save('branches.csv',records)
    save('diagnostics.csv',stats)
    save('resources.csv',costs)
    print(len(records),'outcome branches,',len(stats),'witness settings and',len(costs),'energy rows.')
