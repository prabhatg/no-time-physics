"""Explicit microscopic forward paths, independently coded bitmask local dynamics."""
from math import exp, log, cos
from itertools import combinations


def site(mask,i):
    return (mask>>i)&1


def h(mask,field,c):
    n=len(c['profile'])
    pair_energy=c['repulsion']*(mask & (mask>>1)).bit_count()
    return (pair_energy+sum(field*c['profile'][i] for i in range(n) if site(mask,i)))/10


def enumerate_paths(c):
    n=len(c['profile'])
    masks=[(1<<a)|(1<<b) for a,b in combinations(range(n),2)]
    e0=[h(s,0,c) for s in masks]
    unnorm=[exp(-c['beta']*e) for e in e0]
    gibbs=dict(zip(masks,[p/sum(unnorm) for p in unnorm]))
    rows=[]
    def walk(j,mask,m,t,p,chain,word,fields,w,qheat,reverse_transitions):
        if j==len(c['bonds']):
            initial=chain[0]
            work=w+h(mask,0,c)-h(mask,fields[-1],c)
            first_law=h(mask,0,c)-h(initial,0,c)-work-qheat
            paid_writes=min(c['budget'],sum(word)+int(m>=0))
            returned=(initial&3).bit_count()==(mask&3).bit_count()
            paid=returned and paid_writes<c['budget']
            signs=[site(a,b)-site(z,b) for a,z,b in zip(chain,chain[1:],c['bonds'])]
            recoil=sum(d*c['kicks'][bond] for d,bond in zip(signs,c['bonds']))
            # Read series of springs separately; solve k*(l-l0)=n_i*F_i on each segment.
            extension=[l+site(mask,i)*f/k for i,(l,f,k) in enumerate(zip(c['rests'],c['loads'],c['springs']))]
            reverse_p=gibbs[mask]*reverse_transitions if m<0 else None
            micro_log_ratio=log(p/reverse_p) if reverse_p is not None else None
            rows.append(dict(initial=initial,final=mask,chain='.'.join(map(str,chain)),
                hops=''.join(map(str,word)),fields='.'.join(map(str,fields)),read=m,truth=t,
                mass=p,ticks=sum(word),current=recoil,phase=cos(recoil*c['phase_unit']),
                common=cos(sum(word)*c['phase_unit']),rod=sum(extension),work=work,
                heat=qheat,first_law=first_law,relaxation=site(mask,n-1),
                return_mass=int(returned),funded=int(paid),exhausted=int(returned and not paid),
                missed=int(not returned),recorder=c['token']*(paid_writes+int(paid)),reverse_mass=reverse_p,
                log_ratio=micro_log_ratio))
            return
        bond=c['bonds'][j]
        read=[(m,t,1.)]
        if c['feedback'] and j==2:
            truth=site(mask,1)
            read=[(bit,truth,c['error'] if bit!=truth else 1.-c['error']) for bit in (0,1)]
        for bit,truth,readp in read:
            f=c['fields'][j]*(-1 if bit==0 else 1)
            w1=w+h(mask,f,c)-h(mask,fields[-1] if fields else 0,c)
            opposite=site(mask,bond)!=site(mask,bond+1)
            if not opposite:
                walk(j+1,mask,bit,truth,p*readp,chain+[mask],word+[0],fields+[f],w1,qheat,reverse_transitions)
                continue
            moved=mask ^ (3<<bond)
            de=h(moved,f,c)-h(mask,f,c)
            # Symmetric transition-state prefactor, then Boltzmann odds of the two destinations.
            k=2*c['source_neutral']/(1.+exp(c['beta']*de))
            back=2*c['source_neutral']/(1.+exp(-c['beta']*de))
            if c['source_spectator']:
                neighbor=((bond>0 and site(mask,bond-1)) or (bond+2<n and site(mask,bond+2)))
                if neighbor:
                    k*=c['source_factor']
                    back*=c['source_factor']
            for dest,event,prob,rprob in ((mask,0,1-k,1-k),(moved,1,k,back)):
                walk(j+1,dest,bit,truth,p*readp*prob,chain+[dest],word+[event],fields+[f],
                     w1,qheat+de*event,reverse_transitions*rprob)
    for mask in masks:
        walk(0,mask,-1,-1,gibbs[mask],[mask],[],[],0.,0.,1.)
    pbit={}
    for row in rows:
        bit=row['read']
        pbit[bit]=pbit.get(bit,0.)+row['mass']
    for row in rows:
        bit=row['read']
        info=0.
        if bit>=0:
            truth=row['truth']
            info=log((c['error'] if bit!=truth else 1-c['error'])/pbit[bit])
        expwork=exp(-c['beta']*row['work'])
        row.update(expwork=expwork,corrected=expwork*exp(-info),info=info,
                   dissip=c['beta']*row['work'],probability=1.,
                   clock_paid=row['ticks']*row['funded'],phase_paid=row['phase']*row['funded'],
                   rod_paid=row['rod']*row['funded'],work_paid=row['work']*row['funded'],
                   conditional_identity_num=expwork*row['funded'])
    return rows
