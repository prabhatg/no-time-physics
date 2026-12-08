"""Evolve mass × transported doublet and explicitly reset internal environment in the rival."""
from common import load,read,write,check,paired_plot
from matrices import I,X,Y,Z,matrices
from scipy.linalg import expm,block_diag
import numpy as np,sys
def partial(state):
    return np.trace(state.reshape(2,2,2,2),axis1=1,axis2=3)
def run(out):
    spec=load(); fit=read('T48_measured_calibration.csv')[0]; theta=float(fit['mixing_angle']); delta=float(fit['phase_per_front'])
    lut=matrices();v=np.array([np.cos(theta),np.sin(theta)]);initial=np.outer(v,v)
    rows=[]; tests=[];fringes=[]
    for label,w0,w1 in spec['setups']:
        for pol in spec['polarizations']:
            prepare=I/2 if pol=='mixed' else (I+Z)/2
            for gauge in spec['gauges']:
                G=[I]*(len(w0)+1) if gauge=='reference' else [expm(-1j*(.1+.17*j)*Y)@expm(1j*(.5-.11*j)*X) for j in range(1+len(w0))]
                for mode in ('retained','reset'):
                    rho=np.kron(initial,G[0]@prepare@G[0].conj().T)
                    for j,(a,b) in enumerate(zip(w0,w1)):
                        # End frames dress both sides of each directed link.
                        Ua=G[j+1]@lut[a]@G[j].conj().T;Ub=G[j+1]@lut[b]@G[j].conj().T
                        evolution=block_diag(np.exp(-.5j*delta)*Ua,np.exp(.5j*delta)*Ub)
                        rho=evolution@rho@evolution.conj().T
                        if mode=='reset':
                            rho=np.kron(partial(rho),G[j+1]@prepare@G[j+1].conj().T)
                    clock=partial(rho); purity=np.trace(clock@clock).real; vis=abs(clock[0,1])/abs(initial[0,1]); values=[]
                    for phase in spec['analyzers']:
                        # Flavor-B ket component phase gives the conjugate phase in the cross term.
                        analyzer=np.array([-np.sin(theta),np.cos(theta)*np.exp(-1j*phase*np.pi/2)])
                        B=np.vdot(analyzer,clock@analyzer).real
                        rows.append(dict(case=label,pol=pol,gauge=gauge,mode=mode,phase=str(phase),A=np.trace(clock).real-B,B=B,visibility=vis,purity=purity))
                        values.append(B)
                    fringes.append(dict(case=label,pol=pol,gauge=gauge,mode=mode,phase0=values[0],phase90=values[1],visibility=vis,purity=purity))
    lookup={(r['case'],r['pol'],r['gauge'],r['mode'],r['phase']):r for r in rows}
    def get(c,mode,pol='mixed'):return lookup[c,pol,'reference',mode,'0']
    for (c,p,g,m,ph),r in lookup.items():
        if g=='reference':tests.append((f'frame {c} {p} {m} {ph}',abs(r['B']-lookup[c,p,'rotated',m,ph]['B']),'<=',1e-10))
    tests.extend([('echo visibility recovery',get('return','retained')['visibility']-get('return','reset')['visibility'],'>=',.49),
                  ('common path clock visibility',abs(1-get('common','retained')['visibility']),'<=',1e-10),
                  ('central phase sign',get('central','retained')['B'],'>=',.99),('blank',get('blank','retained')['B'],'<=',.01)])
    write(out,'observations.csv',rows);write(out,'fringes.csv',fringes)
    check(out,rows,read('forecast.csv'),['A','B','visibility','purity'],tests)
    paired_plot(out,'Clock contrast after equal-duration route stages','Fringe visibility for unpolarized input',[(x,get(x,'retained')['visibility'],get(x,'reset')['visibility']) for x in ['single','return','common','central','exchanged','three']],['Doublet retained','Fresh doublet each stage'])
if __name__=='__main__':run(sys.argv[1])
