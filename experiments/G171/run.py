import cmath
import numpy as np
from apparatus import MARK,gate,memory,plot,pointer,require,save


def run():
    h=gate()
    rows=[]
    for th in (0.,1.):
        chi=th*np.pi
        pulse=pointer(chi)
        for length in (0.,2.,4.,12.):
            groups=[]
            for k in (.2,.5):
                phi=k*length
                v=np.array([1.,np.exp(1j*phi)])/np.sqrt(2)
                pre=np.kron(np.outer(v,v.conj()),memory(0))
                marked=pulse@pre@pulse.conj().T
                # X+iY = 2 rho_{10}. Entries below are raw masses per source launch.
                blank=2*h*marked[2,0]
                click=2*h*marked[3,1]
                pooled=blank+click
                corrected=blank+np.exp(-1j*chi)*click
                pred=h*np.exp(1j*phi)*np.array([np.sqrt(np.prod(1-MARK)),np.sqrt(np.prod(MARK))*np.exp(1j*chi)])
                groups.append(dict(phase_pi=th,length=length,wave_number=k,home=h,nonhome=1-h,
                    blank_mass=h*marked.diagonal().real[::2].sum(),click_mass=h*marked.diagonal().real[1::2].sum(),
                    blank_x=blank.real,blank_y=blank.imag,click_x=click.real,click_y=click.imag,
                    pooled_visibility=abs(pooled)/h,recovered_visibility=abs(corrected)/h,
                    signed_phase=cmath.phase(corrected),reference_residual=max(abs(pred-np.array([blank,click])))))
            delta=cmath.phase(np.exp(1j*(groups[1]['signed_phase']-groups[0]['signed_phase'])))
            for r in groups:
                r['two_colour_range']=delta/.3
            rows+=groups
    save(rows)
    sel=[r for r in rows if r['phase_pi']==1 and r['wave_number']==.5]
    plot([r['length'] for r in sel],{'Port-corrected range':[r['two_colour_range'] for r in sel],
        'Fixture':[r['length'] for r in sel]},'Fixture length','Reported length',
        'Two tagged fringes recover range up to the phase ambiguity')
    require(max(r['reference_residual'] for r in rows)<1e-11,'port formula')
    require(all(r['pooled_visibility']<1e-11 for r in sel) and min(r['recovered_visibility'] for r in rows)>.8,'lost and recovered visibility')
    require(all(abs(r['two_colour_range']-r['length'])<1e-10 for r in rows if r['length']<12)
        and all(abs(r['two_colour_range']-12)>1 for r in rows if r['length']==12),'range and alias')


if __name__=='__main__':
    run()
