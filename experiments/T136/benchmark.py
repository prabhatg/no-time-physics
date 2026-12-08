"""Direct local scattering with every individual electric link in the state key."""
import numpy as np
from device import init,local,field_initial,scalar_flux
def solve(exp,n,H,theta,kappa,var,gauge=False):
    # Physically inject the external incoming link; the charge is compensated at x=0.
    start=init(exp,n,gauge);nd=len(start)
    state={(0,(w,)*n,2):a*start for w,a in field_initial(exp,var).items()}
    rho=np.zeros((2,nd,nd),complex);energy=np.zeros(2);lost=np.zeros(2);first=None;raw=[]
    for t in range(H):
        grouped={}
        for (x,E,i),v in state.items():
            grouped.setdefault((x,E),{})[i]=v
        new={};yr=np.zeros(2);dl=np.zeros(2)
        for (x,E),inputs in grouped.items():
            if any((E[k]-E[k-1]-int(k==x)+int(k==0))%5 for k in range(n)):
                raise ArithmeticError('Gauss law broken')
            if x in (0,n//2):
                shared=np.expm1(1j*theta)*sum(inputs.values())/3
                outs=[shared+inputs.get(i,0.) for i in (0,1,2)]
                v=outs.pop();p=np.vdot(v,v).real;j=int(x!=0)
                rho[j]+=np.outer(v,v.conj());yr[j]+=p
                energy[j]+=p*.5*sum(scalar_flux(a)**2 for a in E)
            else:
                outs=[inputs.get(1),inputs.get(0)]
            for o,v in enumerate(outs):
                if v is None:continue
                s=2*o-1;j=x if s==1 else (x-1)%n;Enew=list(E)
                Enew[j]=(Enew[j]-s)%5
                U,ks=local(exp,n,x,s,scalar_flux(E[j]),scalar_flux(Enew[j]),theta,kappa,var,gauge)
                for u,M in enumerate(ks):
                    z=M@v;dl[u]+=np.vdot(z,z).real
                dest=((x+s)%n,tuple(Enew),1-o)
                if dest in new:raise ArithmeticError('collision of directed edge labels')
                new[dest]=U@v
        if first is None and yr[1]>1e-12:first=t
        lost+=dl;state=new
        live=sum(np.vdot(v,v).real for v in state.values())
        raw.append((t,*yr,*dl,live))
    return rho,energy,lost,first,raw
