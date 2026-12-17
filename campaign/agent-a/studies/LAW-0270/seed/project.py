from pathlib import Path
from pulse import *
for name in ('base','fine'):
    rows=Path('../waves/'+name+'.born').read_text().splitlines()
    i=rows.index('window_dt_edge_cut 0.5 20 2.5')
    for row in rows[i+1:i+4]:
        k,*values=row.split()
        g=float(values[0]);hel=float(values[4])
        n={'Y':1,'weak':3,'color':8}[k]
        show(name+' '+k+' xi occ',g,pi**2*rho*g/n/(m/2)**4)
        if k=='Y':
            b=2.614339805e-6*np.sqrt(g)
            mom=hel*.3001855873/2
            B=b*np.sqrt(abs(mom)/(2*3.08568e22))
            show('B_G helLength_m helicalMpc_G',b,mom,B)
            E=np.sqrt(g*2*rho)
            fraction=yield0(g,2/m,1100,.18,2,288)
            show('field_GeV2 gammaK exponent conversion_per_pulse',E,1100*m/(2*.18*E),pi*1100**2/(.18*E),fraction*g)
