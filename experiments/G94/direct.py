"""Real-space walk, local first-response badge, physical echo return and local counter."""
import numpy as np
from common import X,N,MAX_RANGE,prepare,ring_step
from G93_packet import evolve


def trial(packet,u,eta,latency):
    psi,c,s,k,group,broad=prepare(packet)
    r,l=psi.copy()
    free_r,free_l=psi.copy()
    start_center=np.dot(X,abs(r)**2+abs(l)**2)
    stage=count=0
    pulse=None
    emitted=None
    # Incoherent masses on a leftward one-site-per-front return rail.
    echoes=np.zeros(MAX_RANGE+1)
    waiting=[]
    source={}
    local=[]
    for front in range(u+2*MAX_RANGE+latency+3):
        if front:
            stage,count=ring_step(stage,count)
            echoes[:-1]=echoes[1:]
            echoes[-1]=0.
            if echoes[0]!=0:
                source[count]=echoes[0]
                echoes[0]=0.
            keep=[]
            for remaining,site,p in waiting:
                if remaining==1:
                    echoes[site]+=p
                else:
                    keep.append((remaining-1,site,p))
            waiting=keep
            if front<=u+MAX_RANGE:
                r,l=evolve(r,l,c,s)
                free_r,free_l=evolve(free_r,free_l,c,s)
        if pulse is not None and pulse<MAX_RANGE:
            pulse+=1
            ix=N//2+pulse
            arriving=abs(l[ix])**2
            # The detected component is moved to an orthogonal record, any surviving
            # portion stays on the ray or falls behind it. No state ahead is disturbed.
            detected=eta*arriving
            l[ix]*=np.sqrt(1-eta)
            if detected and latency:
                waiting.append((latency,pulse,detected))
            elif detected:
                echoes[pulse]+=detected
            local.append((pulse,front,arriving,abs(free_r[ix])**2+abs(free_l[ix])**2,detected))
        if emitted is None and count==3*u:
            emitted=count
            pulse=0
        if front==u:
            ahead=np.sum(abs(free_r[X>0])**2+abs(free_l[X>0])**2)
        if front==80:
            centroid_speed=(np.dot(X,abs(free_r)**2+abs(free_l)**2)-start_center)/80
        if front==u+MAX_RANGE:
            still=np.sum(abs(free_r[X>MAX_RANGE])**2+abs(free_l[X>MAX_RANGE])**2)
    assert emitted is not None and len(local)==MAX_RANGE and not waiting and np.max(echoes)==0
    return dict(emitted=emitted,received=source,local=local,unmarked=np.vdot(r,r).real+np.vdot(l,l).real,
                ahead=ahead,still=still,centroid_speed=centroid_speed)
