"""Select the rows used in the analysis from two version-pinned public BBN grids."""
import csv
import hashlib
import sys
import urllib.request
from pathlib import Path

ROOT=Path(__file__).resolve().parent
REV='033b501d61bb18376c34f7c98cdd1c51b8a2885d'
HASHES={'2021':'ea5adce061720b937d8abda3a04a384aedaab3168dbf17414ff600cc91a7160c',
        '2024':'9b98faa4932a29abda9d200e0d742b24e646615d6b918a1486fe439f1bdc0859'}
def main(folder=None):
    with (ROOT/'grid.csv').open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['release','omega_b','delta_N','Y4','sigma_Y4','D_H','sigma_D_H'])
        for yr,h in HASHES.items():
            fn=f'PRIMAT_Yp_DH_ErrorMC_{yr}.dat'
            if folder:raw=(Path(folder)/fn).read_bytes()
            else:
                with urllib.request.urlopen(f'https://raw.githubusercontent.com/cmbant/CAMB/{REV}/camb/{fn}',timeout=25) as response:raw=response.read()
            assert hashlib.sha256(raw).hexdigest()==h
            for line in raw.decode().splitlines():
                if not line.strip() or line.startswith('#'):continue
                x,eta,dn,atomic,y,sy,d,sd=line.split()
                if .020<=float(x)<=.026 and float(dn) in (0,1):w.writerow([yr,x,dn,y,sy,d,sd])
if __name__=='__main__':main(sys.argv[1] if len(sys.argv)>1 else None)
