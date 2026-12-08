"""Laboratory-time Schrödinger propagation on both matter bits, electric bit and external source bit."""
import csv,sys
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
here=Path(__file__).resolve().parent
def table(out, name,rows):
    with (Path(out)/name).open('w',newline='') as f:
        w=csv.DictWriter(f,rows[0],lineterminator='\n');w.writeheader()
        for row in rows:w.writerow({k:format(x,'.13g') if isinstance(x,(float,np.floating)) else x for k,x in row.items()})
def run(out):
    with (here/'forecast.csv').open() as f:forecasts=list(csv.DictReader(f))
    with (here/'G111_static_measurements.csv').open() as f:
        base=float(next(r['potential'] for r in csv.DictReader(f) if (r['L'],r['m'],r['t'])==('1','0.9','0.2')))
    idx=np.arange(16); matter_left=idx&1; matter_right=(idx>>1)&1; flux=(idx>>2)&1; cartridge=(idx>>3)&1
    residual=(matter_left^flux^cartridge)+(matter_right^flux^cartridge)
    phys=residual==0
    H=np.diag(flux+.9*(matter_left+matter_right));H[idx,idx^7]=-.2
    def ground(sector):
        _,V=np.linalg.eigh(H+np.diag(20*(residual+(cartridge!=sector))))
        return V[:,0]
    initial=ground(0); target=ground(1)
    start_E=initial@(H@initial)
    checks=[]; rows=[]
    def verify(name,err,limit):
        checks.append(dict(check=name,difference=err,upper_bound=limit,passed=str(bool(err<=limit)).lower()))
    for T in [128,256]:
        for mode in ['joint','forbidden','off']:
            O=np.zeros((16,16),complex)
            for i in idx:
                if cartridge[i]:continue
                dest=i^(8 if mode=='forbidden' else 12)
                if mode!='off' and phys[i] and phys[dest]: O[dest,i]=1.
            for j in range(-2,3) if mode=='joint' else [0]:
                omega=base+j*np.pi/T
                def terms(t):
                    plus=.0025*np.exp(-1j*omega*t)*O
                    return plus+plus.conj().T,(-1j*omega)*plus+(1j*omega)*plus.conj().T
                def deriv(t,z):
                    pulse,power=terms(t);psi=z[:-1]
                    return np.r_[-1j*((H+pulse)@psi),np.vdot(psi,power@psi).real]
                sol=solve_ivp(deriv,[0,T],np.r_[initial,0].astype(complex),method='DOP853',rtol=1e-10,atol=3e-12)
                if not sol.success:raise RuntimeError(sol.message)
                psi=sol.y[:-1,-1]; work_cont=sol.y[-1,-1].real
                pground=abs(np.vdot(target,psi))**2; pcharge=np.sum(np.abs(psi[cartridge==1])**2)
                dE=np.vdot(psi,H@psi).real-start_E
                final_pulse,_=terms(T);switch_work=-np.vdot(psi,final_pulse@psi).real
                key=f'{T} {mode} {j}'
                r=dict(duration=T,drive=mode,j=j,omega=omega,charged_ground=pground,charged_sector=pcharge,
                       bare_energy_gain=dE,continuous_drive_work=work_cont,turn_off_work=switch_work,
                       expected_ground_counts_per_100000=100000*pground,gauss_leakage=np.sum(np.abs(psi[~phys])**2))
                ref=forecasts[len(rows)]
                for k in ['omega','charged_ground','charged_sector','bare_energy_gain']:
                    verify(f'{key} forecast {k}',abs(float(ref[k])-r[k]),3e-7)
                verify(key+' work closure',abs(dE-work_cont-switch_work),3e-7)
                verify(key+' norm',abs(1-np.vdot(psi,psi).real),2e-8)
                verify(key+' Gauss leakage',r['gauss_leakage'],2e-8)
                if mode!='joint':verify(key+' required null',pcharge,1e-10)
                elif abs(j)==2:verify(key+' sideband null',pground,.01)
                elif j==0:verify(key+' center exceeds floor',(.07 if T==128 else .25)-pground,0.)
                rows.append(r)
        joint=[q for q in rows if q['duration']==T and q['drive']=='joint']
        verify(f'{T} center largest',abs(max(joint,key=lambda q:q['charged_ground'])['j']),0)
    table(out,'observations.csv',rows);table(out,'checks.csv',checks)
    if any(x['passed']!='true' for x in checks): raise ValueError([r for r in checks if r['passed']!='true'])
    pat=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 335" role="img"><title>Driven one-link line</title><rect width="100%" height="100%" fill="white"/><g font-family="sans-serif" fill="#173242"><text x="18" y="28" font-size="19">Charged-ground population after a finite pulse</text><path d="M75 52 V265 H670" fill="none" stroke="#789"/><text x="22" y="269">0</text><text x="19" y="67">0.35</text><text x="66" y="286">−0.05</text><text x="359" y="286">0</text><text x="624" y="286">+0.05</text><text x="193" y="313">Drive frequency minus static gap (σ/ℏ)</text>']
    for T,color in [(128,'#1c787b'),(256,'#af532f')]:
        pts=[(370+5700*(q['omega']-base),265-570*q['charged_ground']) for q in rows if q['duration']==T and q['drive']=='joint']
        pat.append('<polyline fill="none" stroke="'+color+'" stroke-width="2" points="'+' '.join(f'{x:.3f},{y:.3f}' for x,y in pts)+'"/>')
        pat.extend(f'<circle cx="{x:.3f}" cy="{y:.3f}" r="4" fill="{color}"/>' for x,y in pts)
        pat.append(f'<text x="524" y="{65 if T==128 else 88}" fill="{color}">T = {T} ℏ/σ</text>')
    (Path(out)/'figure.svg').write_text(''.join(pat)+'</g></svg>\n')
if __name__=='__main__':run(sys.argv[1])
