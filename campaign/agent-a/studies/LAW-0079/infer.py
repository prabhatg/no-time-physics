import sys
from pathlib import Path
import numpy as np

def two(x,z):
    return np.maximum(x,z),np.minimum(1,x+z)
def third(x,y,z):
    return (x+y+z)/2
def predict(root):
    flags=np.load(root/'flags.npz')
    x,y,z=flags['dark'].T
    lo,hi=two(x,z)
    a,b=flags['A'].T
    np.savez_compressed(root/'intervals.npz',low=lo,high=hi,exact=third(x,y,z),B=a*b)
if __name__=='__main__':predict(Path(sys.argv[1]))
