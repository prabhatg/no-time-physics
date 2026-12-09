"""Apply A's pre-reveal sensitivity using the commissioned draws in release order."""
import json
from pathlib import Path
import runpy
import sys
import numpy as np

data,obs_file,destination=map(Path,sys.argv[1:])
observed=np.load(obs_file,allow_pickle=False)
sys.path.insert(0,str((data/"a").resolve()))
if not (data/"a"/"inputs").exists():
    (data/"a"/"inputs").symlink_to((data/"inputs").resolve(),target_is_directory=True)
out={}
for name,script in (("primary","forecast_holdout.py"),("m0_supplement","forecast_clarified.py")):
    context=runpy.run_path(str(data/"a"/script))
    expected=context["arr"]
    assert observed.shape==expected.shape==(1001,10,4)
    tests={}
    for test,indices in (("registered",[0,1]),("quadrature",[3])):
        x=observed[:,:,indices].reshape(len(observed),-1)
        y=expected[:,:,indices].reshape(len(expected),-1)
        delta=x-y
        paired=np.cov(delta[1:],rowvar=False)
        added=np.cov(x[1:],rowvar=False)+np.cov(y[1:],rowvar=False)
        sd=np.sqrt(np.diag(paired)); sd_old=np.sqrt(np.diag(added))
        def q(m):
            return float(delta[0]@np.linalg.solve(m,delta[0]))
        tests[test]={"paired_Q":q(paired),"covariance_sum_Q":q(added),
                     "largest_paired_SE":float(sd.max()),
                     "largest_absolute_change_in_SE":float(np.max(abs(sd-sd_old))),
                     "paired_covariance":paired.tolist()}
    out[name]=tests
destination.write_text(json.dumps(out,indent=2)+"\n")
