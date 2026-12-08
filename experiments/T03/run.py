"""Compare growth by transitive percolation with the two-order causal ensemble."""
import csv
import math
from pathlib import Path
import numpy as np
from scipy.special import eval_laguerre

ROOT=Path(__file__).resolve().parent
COUPLINGS=(.015,.045)

def closure(edges):
    masks=[]
    for i,row in enumerate(edges):
        past=0
        for j in np.flatnonzero(row[:i]):
            j=int(j)
            past |= masks[j] | (1 << j)
        masks.append(past)
    return masks

def field(masks):
    values=[]
    pairs=triples=0
    totals=[0.,0.]
    for past in masks:
        pairs += past.bit_count()
        subtotal=[0.,0.]
        while past:
            one=past & -past
            j=one.bit_length()-1
            triples+=masks[j].bit_count()
            subtotal[0]+=values[j][0]
            subtotal[1]+=values[j][1]
            past ^= one
        v=[1-a*s for a,s in zip(COUPLINGS,subtotal)]
        values.append(v)
        for k in range(2):
            totals[k]+=v[k]
    return pairs,triples,*[.5*(1-a*s) for a,s in zip(COUPLINGS,totals)]

def checks():
    n=9
    for val in (False,True):
        masks=closure(np.full((n,n),val))
        for k,a in enumerate(COUPLINGS):
            expected=.5*(1-a)**n if val else .5*(1-a*n)
            assert abs(field(masks)[k+2]-expected)<1e-13
    rng=np.random.default_rng(870322)
    for _ in range(45):
        edges=np.tril(rng.random((n,n))<.18,-1)
        direct=field(closure(edges))
        pi=rng.permutation(n)
        reach=edges[np.ix_(pi,pi)].copy()
        for j in range(n):
            reach|=reach[:,[j]] & reach[[j],:]
        assert int(reach.sum())==direct[0]
        assert int((reach.astype(int)@reach.astype(int)).sum())==direct[1]
        for k,a in enumerate(COUPLINGS):
            x=np.linalg.solve(np.eye(n)+a*reach,np.ones(n))
            assert abs(.5*(1-a*x.sum())-direct[k+2])<1e-13

def write(name,keys,rows):
    with (ROOT/name).open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(keys)
        w.writerows(rows)

def calibrate():
    common=np.random.default_rng(870320).random((320,48,48))
    lo,hi=0.,.5
    history=[]
    for step in range(13):
        p=(lo+hi)/2
        f=np.mean([sum(z.bit_count() for z in closure(m<p))/math.comb(48,2) for m in common])
        history.append((step,p,f))
        if f<.5:
            lo=p
        else:
            hi=p
    write('calibration.csv',['step','p','pair_fraction'],history)
    return (lo+hi)/2

def main():
    checks()
    p=calibrate()
    (ROOT/'fixed_p.txt').write_text(format(p,'.17g')+'\n')
    rng=np.random.default_rng(870321)
    samples=[]
    summary=[]
    for n in (12,48,108):
        data=[]
        for i in range(640):
            pair,triple,k1,k2=field(closure(rng.random((n,n))<p))
            samples.append((n,i,pair,triple,k1,k2))
            data.append([pair/math.comb(n,2),triple/math.comb(n,3),k1,k2])
        data=np.array(data)
        keys=['related_pair_fraction','ordered_triple_fraction','K_0.015','K_0.045']
        expected=[.5,1/6,*[.5*eval_laguerre(n,a) for a in COUPLINGS]]
        for k,(key,pred) in enumerate(zip(keys,expected)):
            obs=float(data[:,k].mean())
            se=float(data[:,k].std(ddof=1)/np.sqrt(len(data)))
            tol=(.025 if n==48 else .025+4*se) if k==0 else .015+4*se
            decision='diagnostic' if k==1 else ('passes' if abs(obs-pred)<=tol else 'fails')
            summary.append((n,key,obs,pred,obs-pred,se,tol,decision))
    write('samples.csv',['N','sample','pairs','triples','K_0.015','K_0.045'],samples)
    write('transfer.csv',['N','observable','observed','two_order_value','difference','standard_error','band','outcome'],summary)
    print('fixed p',p)
    for row in summary:
        print(row)

if __name__=='__main__':
    main()
