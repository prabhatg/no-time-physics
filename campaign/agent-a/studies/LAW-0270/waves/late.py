from run import *
# same extraction on a grid saved every 40/m starting immediately
cases.clear()
cases['late']=(48,32,16,268,2880)
code=Path('count.py').read_text()
assert code.count('480+40*j')==1
exec(code.replace('480+40*j','40*j').replace('rows.append([t,','rows.append([t+2400,'))
from analysis import measure
raw=np.loadtxt(root/'late.raw')
data=np.memmap(root/'late',mode='r',dtype='float64').reshape(-1,4,48,48,48)
measure(data[-1],48,32,raw[-1,-1],'fine4800.dat')
