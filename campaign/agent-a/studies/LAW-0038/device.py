"""Bounded local reaction system. Only the scheduler sees the full ledger."""
PORTS='ABRS'
EDGES=((0,1,1),(1,2,2),(2,0,1),(1,2,1))
ROOT=(2,2,2)+(0,)*12
# inventory; spent fuel (and waste) per port; refusals; signed instrument or carrier count

def attempt(stores,i,sign):
    left,right,n=EDGES[i]
    if sign<0:
        left,right=right,left
    if stores[left]<n or stores[right]+n>4:
        return stores,0
    s=list(stores)
    s[left]-=n
    s[right]+=n
    return tuple(s),sign*n

def record(state,i,sign):
    stores,transfer=attempt(state[:3],i,sign)
    local=list(state[3:])
    local[i]+=1
    local[i+4]+=int(transfer==0)
    local[i+8]+=transfer
    return stores+tuple(local)

def gross(state,i):
    return (state[3+i]-state[7+i])*EDGES[i][2]

def arms(cap,reverse):
    return [(i,d,name+('+' if d==1 else '-')) for i,name in enumerate(PORTS) if cap[i]
            for d in (1,-1) if reverse or i>=2 or d==1]
