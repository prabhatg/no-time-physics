from base import *
import numpy as np
def run(out):
    c=config(); grid=c['integration']; ps=np.linspace(grid['p_min'],grid['p_max'],grid['points']);dp=ps[1]-ps[0];rows=[];samples=[];peaks={};norms=[]
    for b in (r for r in read('T52_emissions.csv') if r['branch']=='AB_11'):
        for width in c['widths']:
            def state(shift):return np.exp(-((ps-shift)/(2*width))**2)/(2*math.pi*width**2)**.25
            kinetic=ps**2/(2*c['meter_mass'])
            ref=state(0);E0=np.dot(ref**2,kinetic)*dp
            for setup in c['setups']:
                kick=0. if setup=='no_kick' else float(b['emission_energy'])
                left,right=state(kick),state(-kick)
                first=np.dot(left*left,kinetic)*dp-E0; work2=0.
                if setup=='undo':
                    left,right=state(kick-kick),state(-kick+kick)
                    work2=(np.dot(left**2,kinetic)*dp-E0)-first
                # Two orthogonal environment rails retain a marker when enabled.
                l=np.array([left,0*left]);rr=np.array([0*right,right]) if setup=='tag' else np.array([right,0*right])
                prob=lambda amp:float(np.sum(abs(amp)**2)*dp)
                ov=float(np.sum(l*rr)*dp); norms.append(abs(prob(l)-1))
                for j,phi in enumerate(c['phases']):
                    path2=np.exp(1j*phi)*rr
                    xp=prob((l+path2)/2);yp=prob((l-1j*path2)/2)
                    key=f"{b['line']}/{width}/{setup}/{j}"
                    rows+=record(key,visibility=ov,xplus=xp,yplus=yp,mean_p_left=np.sum(left**2*ps)*dp,mean_p_right=np.sum(right**2*ps)*dp,kick_work=first,return_work=work2)
                    samples.append(dict(line=b['line'],sigma_p=width,setup=setup,phase=phi,visibility=ov,xplus=xp,xminus=prob((l-path2)/2),yplus=yp,
                                        initial_kinetic=E0,first_kick_work=first,undo_work=work2,post_kick_q=kick,final_momentum_left=np.sum(left**2*ps)*dp))
                    peaks[b['line'],width,setup]=ov
    check(out,rows,[('grid normalization',max(norms),'<=',2e-10),('A width sensitivity',peaks['A',2.,'free']-peaks['A',.25,'free'],'>=',.75),
                    ('B coherent recovery',peaks['B',.25,'undo']-peaks['B',.25,'free'],'>=',.9),('marker suppresses transferred contrast',peaks['A',2.,'free']-peaks['A',2.,'tag'],'>=',.90)])
    write(out,'meter_readouts.csv',samples);figure(out,'Pointer resolution changes the measured contrast','Interference visibility, conditional on an input photon',[(l+'  sigma '+str(s),peaks[l,s,'free']) for l in ('A','B') for s in c['widths']])
if __name__=='__main__':run(sys.argv[1])
