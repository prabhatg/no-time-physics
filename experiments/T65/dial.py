"""Finite transported Fourier dials and two-ended echo measurements."""
import numpy as np
from math import gcd,lcm
def dial(D,t):
    # Evolve an equal superposition of D energy levels and project onto ticks.
    energy=np.exp(-2j*np.pi*np.arange(D)*t/D)/np.sqrt(D)
    return np.fft.ifft(energy)*np.sqrt(D)
def overlap(D,t):
    if abs(np.sin(np.pi*t/D))<1e-12:return 1.+0j
    return np.exp(-1j*np.pi*(D-1)*t/D)*np.sin(np.pi*t)/(D*np.sin(np.pi*t/D))
def experiment(i,c,forecast):
    if i=='G128':
        a,b,L=c['a'],c['b'],c['L']
        if forecast:
            period=lcm(a,b)//gcd(2,lcm(a,b));seen=L%period
            return seen,L,{}
        pa,pb=[abs(dial(d,2*L))**2 for d in (a,b)]
        ma,mb=int(np.argmax(pa)),int(np.argmax(pb))
        matches=[j for j in range(L+1) if (2*j)%a==ma and (2*j)%b==mb]
        return min(matches),L,dict(tickA=ma,tickB=mb,aliases=len(matches),true_span=L)
    if i=='T65':
        D,t=c['D'],c['t'];j=int(np.floor(t+.5))%D
        if forecast:return abs(overlap(D,t-j))**2,1-abs(t-np.floor(t+.5)),{}
        prob=abs(dial(D,t))**2
        return prob[j],1-abs(t-np.floor(t+.5)),dict(selected_bin=j,norm=sum(prob),next_bin=prob[(j+1)%D])
    if i=='G129':
        D,d=c['D'],c['d']
        if forecast:y=(1+np.sqrt(max(0,1-abs(overlap(D,d))**2)))/2
        else:
            a,b=dial(D,0),dial(D,d)
            delta=np.outer(a,a.conj())-np.outer(b,b.conj())
            y=.5+.25*np.sum(abs(np.linalg.eigvalsh(delta)))
        # With a zero-tick first hypothesis, all other bins favour the second.
        face=1-abs(overlap(D,d))**2/2
        return y,face,dict(face_success=face,delay=d)
    if i=='T66':
        D,t,mode=c['D'],c['t'],c['read']
        # Opposite path phase gives destructive recombination for identical hands.
        if forecast:
            z=overlap(D,t) if mode=='ignore' else 1.+0j
            p=(1-z.real)/2
            return p,.5,{}
        a,b=dial(D,0),dial(D,t)
        if mode=='zero_energy':
            a=np.fft.fft(a)[:1]/np.sqrt(D);b=np.fft.fft(b)[:1]/np.sqrt(D)
        bright=np.linalg.norm((a-b)/2)**2;dark=np.linalg.norm((a+b)/2)**2
        return bright/(bright+dark),.5,dict(accept=bright+dark,joint_bright=bright)
    D,x,w=c['D'],c['x'],c['wait'];span=12
    if forecast:
        same=[p for p in range(span+1) if (4*(p-x))%D==0]
        return len(same),1,{}
    a,b=[int(np.argmax(abs(dial(D,t))**2)) for t in [2*x+w,2*(span-x)+w]]
    sols=[(p,u) for p in range(span+1) for u in range(D) if (2*p+u)%D==a and (2*(span-p)+u)%D==b]
    return len(set(p for p,u in sols)),1,dict(left=a,right=b,candidates='|'.join(str(p) for p,u in sols))
