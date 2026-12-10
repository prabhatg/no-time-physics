"""Local quantum operations, switch wiring and block draws. No forecast input."""
from physics import np,seed,flag,route,reader,pb,emit,spins,check
from collections import defaultdict
from itertools import product
from math import fsum

def apply(m,x):
    return (m @ x.reshape(256,-1)).reshape(x.shape)

def swap_ref(x):
    return x.reshape([2]*9+[-1]).swapaxes(7,8).reshape(x.shape)

def norm(x):
    return float(np.vdot(x,x).real)

# Measure the symmetric admission on four unpolarized local spin halves.
p=norm(spins(4,range(4),2)/4)
initial=np.kron(seed,np.eye(2)/np.sqrt(2))
path=route['D']
check(swap_ref(swap_ref(initial))-initial)
check(apply(path.T,apply(path,initial))-initial)

def channel(stage,replace,rows):
    early=stage=='source' and replace
    late=stage=='bank' and replace
    probe=swap_ref(initial) if replace else initial
    q=norm(apply(flag,probe))
    control={'1':min(q,1.),'0':max(0.,1-q)}
    body=apply(path,swap_ref(initial) if early else initial)
    law={'X':1-p}
    for label,k in reader.items():
        classified=apply(k,body)
        if late: classified=swap_ref(classified)
        y=apply(flag,classified)
        for w,z in [('1',y),('0',classified-y)]:
            back=apply(path.T,swap_ref(z) if late else z)
            if early: back=swap_ref(back)
            passed=apply(pb,back)
            for r,t in [('1',passed),('0',back-passed)]:
                code=label+w+r
                prob=p*norm(t)
                rows.append(dict(stage=stage,replace=replace,control=q,code=code,issued=prob))
                if prob>1.e-18: law[code]=prob
    assert abs(fsum(law.values())-1)<1.e-12
    return control,law

WORLDS=['independent','source','bank','mixed','tag']
def schedule(world,cross):
    # Site order L0,R0,L1,R1. Tags are unchanged on the switched carriers.
    tags=(0,0,1,1)
    banks=tuple(tag^(cross and i%2) for i,tag in enumerate(tags))
    rules=[('independent',.25),('source',.25),('bank',.5)] if world=='mixed' else [(world,1)]
    for mode,weight in rules:
        size=4 if mode=='independent' else 2
        for bits in product((0,1),repeat=size):
            if mode=='independent': assigned=bits
            elif mode=='bank':assigned=tuple(bits[k] for k in banks)
            elif mode=='tag':
                tables=(bits,bits)
                assigned=tuple(tables[d][t] for d,t in zip(banks,tags))
            else:assigned=tuple(bits[k] for k in tags)
            yield weight/2**size,tuple(('source' if mode=='source' else 'bank',b) for b in assigned)

def joint(world,cross,sites,kind,channels):
    # Conditional product. Sum over the common record only AFTER multiplying site laws.
    out=defaultdict(float)
    for weight,flags in schedule(world,cross):
        factors=[channels[flags[j]][kind] for j in sites]
        for codes in product(*factors):
            mass=weight
            for dist,c in zip(factors,codes):mass*=dist[c]
            out[codes]+=mass
    assert abs(fsum(out.values())-1)<1.e-12
    return out

def main():
    raw=[];cal=[];pairs=[];samples=[];ledger=[]
    channels={(k,b):channel(k,b,raw) for k,b in product(['source','bank'],[0,1])}
    emit('local.csv',raw)
    rng=np.random.Generator(np.random.PCG64(460135))
    for world in WORLDS:
        for cross in (False,True):
            meta=dict(world=world,route='crossed' if cross else 'straight')
            for group in ('source','bank'):
                # Li's source mate is Ri. Under crossing its bank mate is R(1-i).
                mate=3 if cross and group=='bank' else 1
                for dest,kind in [(cal,0),(pairs,1)]:
                    law=joint(world,cross,(0,mate),kind,channels)
                    other=joint(world,cross,(2,4-mate),kind,channels)
                    for (l,r),mass in sorted(law.items()):
                        assert abs(mass-other[l,r])<1.e-12
                        dest.append(dict(**meta,group=group,left=l,right=r,mass=mass))
            used=8+4*(13+19*p)
            ledger.append(dict(**meta,issued=4,admitted=4*p,rejected=4*(1-p),tokens=136,
              spent=used,unspent=136-used,control_block_tokens=20,private_baths=4,
              mean_swaps_on_admission=4*p/2,tags=4,gate_bits=4,label_cells=4*p,
              W_bits=4*p,sector_bits=4*p,mean_control_bits=4 if world=='independent' else
              4.5 if world=='mixed' else 2,tag_table_copies=2 if world=='tag' else 0))
        for kind,n in [(0,200000),(1,64000000)]:
            dist=joint(world,True,(0,1,3),kind,channels)
            codes=sorted(dist)
            probs=np.array([dist[x] for x in codes])
            probs/=probs.sum()
            counts=rng.multinomial(n,probs)
            for (l,r,t),mass,count in zip(codes,probs,counts):
                samples.append(dict(world=world,trial='control' if kind==0 else 'body',
                              L0=l,R0=r,R1=t,prob=format(mass,'.17g'),count=int(count)))
    for name,data in [('pairs',pairs),('controls',cal),('blocks',samples),('ledger',ledger)]:
        emit(name+'.csv',data)
    print('Local admission %.10f. %d body pairs, %d control pairs and %d block categories.'%(p,len(pairs),len(cal),len(samples)))
    print('Total crossed draws',sum(x['count'] for x in samples))
if __name__=='__main__':main()
