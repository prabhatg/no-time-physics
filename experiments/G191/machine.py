"""Finite recoil circuit. The evolution consumes contact records, without a duration."""
import itertools
import math
import numpy as np

STEP=.43
ANGLE=2*np.pi/13
GAP=2*(np.sqrt(2.)-1.)

def population_prediction(bits,mixture):
    """Expanded probabilities for the complete binary contact records."""
    n=bits.shape[1]
    k=bits.sum(axis=1).astype(int)
    return sum(w*p**k*(1-p)**(n-k) for w,p in mixture)

def population_reference(bits,mixture):
    """Sequential prob(record) using the conditional probability of the next event."""
    masses=np.broadcast_to(np.array([w for w,p in mixture]),(len(bits),len(mixture))).copy()
    rates=np.array([p for w,p in mixture])
    likelihood=np.ones(len(bits))
    for bit in bits.T:
        branch=np.where(bit[:,None],rates,1-rates)
        next_prob=np.sum(masses*branch,axis=1)
        likelihood *= next_prob
        masses=masses*branch/next_prob[:,None]
    return likelihood

def words(n):
    return ((np.arange(2**n)[:,None]>>np.arange(n))&1).astype(bool)

def spin_kick(spin, delta):
    """Rotation around a direction tied to the sign of the local tag kick."""
    # Rodrigues rotation, here the two material axes are (0,±3/5,4/5).
    axis=np.zeros_like(spin)
    axis[:,1]=.6*np.sign(delta); axis[:,2]=.8
    angle=STEP*np.abs(delta); c=np.cos(angle); s=np.sin(angle)
    return spin*c[:,None]+np.cross(axis,spin)*s[:,None]+axis*(np.sum(axis*spin,axis=1)*(1-c))[:,None]

def gate_bits(spec):
    return sum(op[0]=='C' for op in spec['word'])

def simulate(spec,bits,receiver_charge=0,unbounded=False,spectator=False,one_way=False):
    n=len(bits); initial=np.asarray(spec['initial'],dtype=np.int16)
    mom=np.broadcast_to(initial,(n,len(initial))).copy()
    stock=np.full(n,spec.get('source',1),dtype=int)
    receiver=np.full(n,receiver_charge,dtype=int)
    spin=np.zeros((n,3));spin[:,0]=1
    rotor=np.zeros(n,dtype=int); first=np.zeros(n,int); mark=np.zeros(n,int)
    stopped=np.zeros(n,bool); reported=False
    collisions=0; sequence=0; bsuccess=np.zeros(n,int); rejected=np.zeros(n,int)
    initial_stored=stock+receiver
    max_energy=0;max_momentum=0
    for op in spec['word']:
        kind=op[0]
        if kind=='R':
            reported=True
            break
        sequence+=1
        a,b=map(int,op[1:])
        left,right=mom[:,a].copy(),mom[:,b].copy()
        if kind=='C':
            take=bits[:,collisions]; collisions+=1
            mom[:,a]=np.where(take,right,left);mom[:,b]=np.where(take,left,right)
        else:
            box=stock if kind=='S' else receiver
            raise_pair=(left==0)&(right==0)
            lower_pair=(left==1)&(right==-1)
            fire=raise_pair & ((box>0)|unbounded)
            absorb=lower_pair & ((box<1)|unbounded)
            if kind=='H' and one_way:
                fire[:]=False
            if kind=='S':
                bsuccess+=fire|absorb
                rejected+=(raise_pair&~fire)|(lower_pair&~absorb)
            box+=absorb.astype(int)-fire.astype(int)
            mom[:,a]=np.where(fire,1,np.where(absorb,0,left))
            mom[:,b]=np.where(fire,-1,np.where(absorb,0,right))
        delta=mom[:,0]-(left if a==0 else right if b==0 else mom[:,0])
        # For a first-stop readout freeze just the two observed clock registers.
        live=~stopped
        d=np.where(live,delta,0)
        rotor+=np.abs(d)
        spin=spin_kick(spin,d)
        if spectator and a!=0 and b!=0:
            rotor+=live
            spin=spin_kick(spin,live.astype(int))
        if spec.get('threshold'):
            mark+=np.abs(d)
            new=live&(mark>=spec['threshold'])
            first[new]=sequence;stopped|=new
        # Two kinetic quanta compensate one transition of either finite energy store.
        kinetic=np.sum(mom*mom,axis=1)-np.sum(initial*initial)
        max_energy=max(max_energy,int(np.max(np.abs(kinetic+2*(stock+receiver-initial_stored)))))
        max_momentum=max(max_momentum,int(np.max(np.abs(mom.sum(axis=1)-sum(initial)))))
    A=np.exp(1j*ANGLE*rotor); B=spin[:,0]+1j*spin[:,1]
    W=(spec.get('source',1)-stock)*GAP
    Q=(receiver-receiver_charge)*GAP
    assert max_energy==0 and max_momentum==0
    assert max(abs(np.sum(spin*spin,axis=1)-1))<1e-10
    if not unbounded: assert all((stock>=0)&(stock<=1)&(receiver>=0)&(receiver<=1))
    return {'A':A,'B':B,'exchange':np.conjugate(A)*B,'gate':first,'marked':stopped,
            'W':W,'Q':Q,'WQ':W*Q,'source_accept':bsuccess,'source_block':rejected,
            'final_kinetic':(np.sum(mom*mom,axis=1)-np.sum(initial*initial))*GAP/2,
            'energy_residual':max_energy,'momentum_residual':max_momentum}

def readout(state,weights,eid,spec):
    result={}
    if eid in ('T127','T128'):
        for k in ('A','B','exchange'): result[k]=weights@state[k]
    elif eid=='T129':
        for b in range(1,len(spec['word'])+1):
            flag=(state['gate']==b)
            result[f'g{b:02d}_mass']=weights@flag
            for k in ('A','B','exchange'):result[f'g{b:02d}_{k}']=weights@(flag*state[k])
        result['timeout_mass']=weights@(~state['marked'])
    elif eid=='G191':
        for k in ('W','source_accept','source_block','final_kinetic'):
            result[k]=weights@state[k]
    else:
        for k in ('W','Q','WQ','final_kinetic'):result[k]=weights@state[k]
    return result
