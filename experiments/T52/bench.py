from base import read,write
import numpy as np,sys
# Isolated A transduction, reference and complementary analyzer.
from scipy.linalg import expm
z=read('G101_calibration.csv')[0]; angle=np.arctan2(float(z['sin']),float(z['cos']))
a=expm(-1j*angle*np.array([[0,1],[1,0]]))@np.array([1,0])
write(sys.argv[1],'A_bench.csv',[dict(remaining=abs(a[0])**2,emitted=abs(a[1])**2,relative_y=2*(a[0].conjugate()*a[1]).imag)])
