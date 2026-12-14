import numpy as np
import json
from math import sqrt,cos,sin
from cmath import exp
from predict import upper,C

N=2**25
eps=sqrt(4*C/N)
tau=(1+eps)**3-1
words=['A','B','AB','BA','AA','BB']
modes=['clear','reversed','recoil','disturbed','twin']

def contact(i,m,Q,word,z):
    # basis empty, half, full, auxiliary A, auxiliary B. Fixed total charge Q.
    def mix(v,j,k,a,phase):
        x,y=v[j],v[k]
        v[j]=cos(a)*x-sin(a)*phase.conjugate()*y
        v[k]=sin(a)*phase*x+cos(a)*y
    state=np.array([1,0,0,0,0],complex)
    mix(state,0,1,np.pi/4,-1 if m=='twin' else 1)
    mix(state,1,2,np.pi/2,1)
    for symbol in word:
        index=3 if symbol=='A' else 4
        angle=(.37+.14*i+.11*Q) if symbol=='A' else (-.81+.071*i-.13*Q)
        mix(state,2,index,np.pi/2,exp(1j*angle))
        mix(state,2,index,-np.pi/2,1)
    if m=='disturbed' and word=='AB':state[2]*=exp(.47j)
    G=1
    if m in ('reversed','twin'):G=-1
    if m in ('recoil','disturbed'):G=exp(1j*(.25+.049*i+(.43+.02*i)*(Q-4)))
    a,b=state[0],state[2]*G*z
    return abs(a+b)**2/2,abs(a-b)**2/2,np.linalg.norm(state[[1,3,4]])**2

def infer(data):
    a,b,c=np.asarray(data['split'])/N
    est=(np.array(data['quad'])*2/N-1)
    center=(b*complex(*est[:2])-c*complex(*est[2:]))/a
    base=(sqrt(upper(data['dark'],N))+sqrt(upper(data['loss'],N))
          +2*sqrt(C/(2*N))+(b+c)*eps)/a
    closure=[]
    for counts in data['local']:
        A,B,AB,BA,AA,BB=[complex(*(2*np.array(x)/N-1)) for x in counts]
        G=A*B*AB.conjugate()
        spread=max(abs(G-z) for z in [A*B*BA.conjugate(),A*A*AA.conjugate(),B*B*BB.conjugate()])
        closure.append([G.real,G.imag,spread])
    return dict(center=[center.real,center.imag],base=base,rad=base+tau*abs(center),closure=closure)

def generate(i,m):
    rng=np.random.default_rng([8602,i])
    eta,nu,beta=.32+.036*i,.38+.032*i,(-1)**i*(.51+.08*i)
    w=np.array([cos(eta),-sin(eta)])
    r=np.array([1.,0.])
    s=np.array([cos(eta),sin(eta)])
    d=exp(1j*beta)*np.array([cos(nu),sin(nu)])
    pilot=rng.binomial(N,np.linalg.norm(w+r)**2/4)
    L=4*pilot/N-2
    p=np.array([1,L,1])/(2+L)
    h=rng.multinomial(N,p)
    dark=rng.binomial(N,np.linalg.norm(p[0]*w-p[1]*r+p[2]*s)**2)
    quad=rng.binomial(N,[np.linalg.norm(y+z*d)**2/4 for y in [r,s] for z in [1,-1j]])
    # Matched inverse has exact zero failure on this subfamily.
    loss=rng.binomial(N,0.)
    local=[[[rng.binomial(N,contact(i,m,Q,word,z)[0]) for z in [1,-1j]]
            for word in words] for Q in [3,4,5]]
    lost=rng.negative_binomial(N,[1/16,1,1/16]+[.1]*4+[1/8]+[.25]*36)
    data=dict(split=h.tolist(),pilot=pilot,dark=dark,quad=quad.tolist(),loss=loss,
              local=local,lost=lost.tolist())
    return dict(i=i,mode=m,**data,**infer(data))

if __name__=='__main__':
    print(json.dumps([generate(i,m) for i in range(6) for m in modes],separators=(',',':')))
