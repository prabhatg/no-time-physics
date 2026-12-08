"""Calibrated address-level predictor and closed mechanical/spectral responses."""
from functools import lru_cache
from collections import defaultdict
import numpy as np
from scipy.optimize import brentq
from tables import load

def A(s):return sum(a*b for a,b in zip(s,s[1:]))
def motifs(s,n):return sum(all(s[i:i+n]) for i in range(len(s)-n+1))
@lru_cache(None)
def cal():return load('calibration.json')
def setbit(b,a,v):return (b|1<<a) if v else (b&~(1<<a))
@lru_cache(None)
def transitions(s,b,edges,pump,mode,fire):
    c=cal();q=c['inverse_pass']/c['n'];p=c['aligned']/c['n'] if mode!='uniform' else .5
    pre=b if pump<0 else setbit(b,0,pump);work=pre.bit_count()-b.bit_count()
    out=[]
    for j in edges:
        t=list(s);t[j],t[j+1]=t[j+1],t[j];t=tuple(t);da=A(t)-A(s)
        for choose,w in ((j%2,p),(1-j%2,1-p)):
            old=(pre>>choose)&1
            avail=da==0 or (old==0 if da>0 else old==1)
            blocked=not avail and (pre==3 if da>0 else pre==0)
            accept=(q if da<0 else 1.)*avail*(s!=t)
            for success,h in ((True,accept),(False,1-accept)):
                if not h:continue
                new=t if success else s
                bits=setbit(pre,choose,int(da>0)) if success and da else pre
                encounter=int(fire and success and j==len(s)-2 and s[j]>s[j+1])
                hit=int(encounter and ((bits&1) or mode=='ideal'))
                draw=int(hit and (bits&1));bits=bits&~1 if draw else bits
                # Probability, accepted state, battery, work, heat, full/empty,
                # wrong address, encounter, detected, readout draw, external top-up.
                out.append((w*h/len(edges),new,bits,work,da*success,int(blocked and da>0),int(blocked and da<0),
                            int(not avail and not blocked),encounter,hit,draw,hit-draw))
    return out

def clock_specs(s,b):
    c=cal();m=len(s)//2-1;t=int(all(s[m-1:m+2]));inside=(b&1);hot=s[m]
    z=c['omega_readings'];w=z[0]+(z[1]-z[0])*inside+(z[2]-z[0])*hot+(z[3]-z[0])*t
    rx=c['tomography_x'];rz=c['tomography_z'];x=rx[0]+(rx[1]-rx[0])*hot
    return w,x,rz[0]+(rz[1]-rz[0])*inside+(rz[2]-rz[0])*t

@lru_cache(None)
def clock(s,b):
    w,x,z=clock_specs(s,b);dt=cal()['step_duration'];a=w*dt
    M=np.array([[np.cos(a),np.sin(a)/w],[-w*np.sin(a),np.cos(a)]])
    n=np.hypot(x,z);v=np.array([x,0.,z])/n;K=np.array([[0.,-v[2],0.],[v[2],0.,-v[0]],[0.,v[0],0.]])
    return M,np.eye(3)+np.sin(n*dt)*K+(1-np.cos(n*dt))*K@K

def length_data(s,world,mode,F):
    c=cal();m=c['free_mark'];alpha=m[2]-m[1];beta=m[3]-2*m[2];gamma=m[4]-3*m[2]-2*beta
    delta=c['four_mark'][world]-(4*m[2]+3*beta+2*gamma) if mode=='quartet' else 0.
    L=len(s)*m[1]+sum(s)*alpha+motifs(s,2)*beta+motifs(s,3)*gamma+motifs(s,4)*delta
    p=load('design.json')['probe'];k=c['rod_gradient'];h=[(v-g*p)/p**3 for v,g in zip(c['isolated_force'],k)]
    tau=(c['trimer_center_force']-c['isolated_force'][1])/p**3 if mode!='harmonic' else 0.
    W=0.;com=0.
    for i,e in enumerate(s):
        tri=int(i>0 and i+1<len(s) and all(s[i-1:i+2]));b=(h[e]+tau*tri) if mode!='harmonic' else 0.
        z=brentq(lambda y:k[e]*y+b*y**3-F,-3,3)
        L+=z;W+=k[e]*z*z/2+b*z**4/4;com+=1/(k[e]+3*b*z*z)
    return L,W,com

def echo(s):return 2*sum(cal()['wave_delay'][i] for i in s)
