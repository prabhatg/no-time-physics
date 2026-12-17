from pathlib import Path
import sys
import numpy as np
a,b=[np.loadtxt(name) for name in sys.argv[1:]]
# Sample-level checks. Ignore roundoff in nearly vanishing twists.
np.testing.assert_allclose(a,b,rtol=3.e-8,atol=3.e-13)
