import sys
import numpy as np
from reference import reference
np.savez_compressed(sys.argv[1],**{str(x):reference(x,2,0)['A'] for x in (5,8,12)})
