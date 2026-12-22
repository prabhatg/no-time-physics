"""Optional refresh. Run with an empty destination outside replay."""
from hashlib import sha256
from urllib.request import urlopen
from pathlib import Path
import sys
url='https://raw.githubusercontent.com/scikit-rf/scikit-rf/8f21f93300a4d330e9a04991fe4165f4cdea8563/doc/source/examples/networktheory/tdr_measurement_vs_simulation/measurement/'
for L,digest in [(100,'d6cde91d1abc82e8e00d636548e3d437ad7172964bae269fed87f308340213c4'),(200,'a8c54021cf07de643908e3c2516cccdcce8daad6414c9a8035b489ee149cd414')]:
    data=Path(sys.argv[1],str(L)+'.s2p').read_bytes() if len(sys.argv)>1 else urlopen(url+f'P1-MSL_Thru_{L}-P2.s2p').read()
    assert sha256(data).hexdigest()==digest
    rows=[r.split() for r in data.decode().splitlines() if r.strip() and r[0] not in '!#']
    assert len(rows)==10000
    with open(f'line{L}.dat','x') as out:
        print('# scikit-rf microstrip measurement subset. See data-license.txt. GHz S11 S21 S12 S22 RI 50 ohms',file=out)
        for r in rows[499:2500:10]:print(*r,file=out)
