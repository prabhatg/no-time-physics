"""Independent exact LDL sign pass over an unexpanded rational circuit."""
import tempfile, subprocess
from pathlib import Path
def factor(H,D):
    n=len(D)
    with tempfile.TemporaryDirectory() as w:
        exe=w+'/ldl'
        subprocess.run(['g++','-std=c++17','-O3',str(Path(__file__).with_suffix('.cpp')),'-o',exe,'-lgmpxx','-lgmp'],check=True)
        with tempfile.TemporaryFile('w+') as f:
            print(n,*D,file=f)
            for i in range(n):print(*H[i,i:],file=f)
            f.seek(0)
            assert subprocess.check_output([exe],stdin=f,text=True)==f'{n} pivots verified\n'
