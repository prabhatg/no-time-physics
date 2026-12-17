"""Separate responses on the actual background, with no scalar resets."""
from tanh import Response,eos_model, hub, model, mfit, s0, baryon, np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

r0,f0,a0,u0,_=model(170.)
slope=170*u0/a0/(4*r0-f0+170*u0/a0)
rates=[.3,.5,.75,1,1.25,1.5,2,3,4,6,8,12,16,32]
scan=[[u,g,mfit] for u in (.1,.15) for g in rates]
cases=[[.1*gscale,g,m] for m in (mfit,5.13286844,4.94736607)
       for gscale in ([1.] if m==mfit else [1.,mfit/m]) for g in (1.,4.)]

def follow(data,step=.30,width=.12,affine=False):
    u,g,m=np.array(data).T
    gam=u*g
    bath,temp,vac,a=eos_model(512,width)
    unit=1.e36/(3*(2.435e27*m*.001)**2)
    boundary=unit*r0
    floor=unit*vac
    def sources(L,d,b):
        f=unit*bath(b/unit)
        lin=unit*f0+slope*(b-boundary)
        above=b>boundary
        high=np.where(above & (not affine), f-lin,0.)
        low=np.where(above,0.,f-lin)
        if affine:f=np.where(above,lin,f)
        return np.stack([4*L+d+f,4*L+d,lin,high,low])
    z0=np.array([u**2,u*0,floor,u*0])
    init=np.vstack((z0,sources(*z0[:3]),np.zeros((5,len(u))))).ravel()
    def ode(x,z):
        z=z.reshape(14,-1)
        L,d,b,N=z[:4]
        y,v=z[4:9],z[9:]
        h=hub(L+d+b,y[0],v[0])
        c=.5*u*(1+np.tanh((x*u-8)/2))
        fs=sources(L,d,b)
        f=fs[0]-fs[1]
        return np.vstack((-c*L,c*L-(3*h+gam)*d,gam*d-h*(4*b-f),h,
                          v,fs-y-3*h*v)).ravel()
    sol=solve_ivp(ode,[0.,1450.],init,method='DOP853',dense_output=True,
                  max_step=step,rtol=2e-11*step**2,atol=3e-16*step**2)
    assert sol.success
    L,d,b,N,*q=sol.y[:,-1].reshape(14,-1)
    y,v=np.array(q).reshape(2,5,-1)
    fs=sources(L,d,b)
    f=fs[0]-fs[1]
    h=hub(L+d+b,y[0],v[0])
    vstar=-h*(4*b-f)*np.array([a,0.,slope,0.,a-slope])[:,None]
    T=temp(b/unit)
    assert min(T)>1 and max(T)<140 and max((L+d)/b)<1e-10
    s=(4*b-f)/(3*T*1e9)
    k2=4*.1200/.02237*baryon/s0*s
    phi=1+y[0]
    # One complex number encodes both coordinates in the same energy metric.
    Z=((y-fs)+1j*(v-vstar)/np.sqrt(phi))/(phi**.25*np.sqrt(k2))
    C=abs(Z)**2
    assert np.max(abs(C[0]-abs(Z[1:].sum(0))**2))<2e-4
    # Omit high-T only in the response, on the original realized trajectory.
    plain=abs(Z[1]+Z[2]+Z[4])**2
    cross=2*(Z[3]*Z[4].conj()).real
    rows=[]
    response={mass: Response(model,mass) for mass in np.unique(m)}
    for i in range(len(u)):
        i0=np.flatnonzero(sol.y[len(u)*2+i]>boundary[i])[-1]
        x=brentq(lambda x:sol.sol(x)[len(u)*2+i]-boundary[i],sol.t[i0],sol.t[i0+1])
        Li,di,bi,Ni=sol.sol(x).reshape(14,-1)[:4,i]
        R=response[m[i]]
        Y,V=sol.sol(x).reshape(14,-1)[[4,9],i]
        A170=R.energy([Y-f0*unit[i],V],R.i)**.5
        ratio=(Li+di)/bi
        entropy=s[i]*np.exp(3*(N[i]-Ni))/((4*r0-f0)*unit[i]/(3*170e9))
        rows.append([u[i],g[i],m[i],x,Li/bi,ratio,entropy,C[0,i],
                     *C[1:,i],cross[i],plain[i],C[0,i]-plain[i]-C[3,i]-cross[i],
                     *Z[:,i].real,*Z[:,i].imag,A170,abs(Z[0,i]-Z[4,i])])
    return np.array(rows)
def main():
    print('version h_i gamma/h_i m x170 L/b (L+d)/b Sratio C Cvd Clin Chot Ccold hotXcold Cnohot hotXother Re(all,vd,lin,hot,cold) Im(same) A170 |Zall-Zcold|')
    def emit(label,rows):
        for row in rows: print(label, *['%.10g'%n for n in row],flush=True)
    z=follow(scan+cases)
    emit('grid',z[:len(scan)])
    a=z[:len(scan)]
    assert max(a[:14,3])<173 and min(a[14:,3])>137.5
    assert min(a[:14,4])>.01 and np.sum(a[14:,5]<.01)==11
    assert np.min(a[:,25])>.05
    assert np.min(a[a[:,5]<.01,26])>.147
    assert max(a[:,8])<.014**2
    central=z[len(scan):]
    emit('base',central)
    fine=follow(scan+cases,step=.15)
    dif=np.max(abs(z-fine),axis=0)
    emit('max_abs_refine',[dif])
    assert max(dif[7:15])<.001
    assert max(dif[4:6])<1e-5
    assert max(abs(central[:2,7]-[.853,.808]))<.001
    assert max(abs(central[[2,7],7]-1))<.001
    emit('wide',follow(cases,width=.24))
    emit('affine',follow(cases,affine=True))
if __name__=='__main__':main()
