"""Isolated dimer spectroscopy on the two calibration specimens."""
from base import config,write
import sys,numpy as np
rows=[]
for pair in ('g','h'):
    coupling=config()[pair]
    energies=np.linalg.eigvalsh([[2.,coupling],[coupling,2.]])
    rows.append(dict(contact=pair,lower=float(energies[0]),upper=float(energies[1]),units='energy'))
write(sys.argv[1],'calibration.csv',rows)
