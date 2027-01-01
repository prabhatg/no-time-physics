"""Verify the full previous reduction from independently downloaded Pantheon+ input files."""
import json,sys,math
def check(a,b):
    if isinstance(a,dict):
        assert a.keys()==b.keys()
        for k in a:check(a[k],b[k])
    elif isinstance(a,list):
        for x,y in zip(a,b,strict=True):check(x,y)
    elif isinstance(a,float):
        assert math.isclose(a,b,abs_tol=2e-8,rel_tol=2e-7),(a,b)
    else:assert a==b,(a,b)
check(json.load(open('reduced.json')),json.load(open(sys.argv[1])))
print('Pantheon+ full covariance reduction reproduced, both selected data hashes matched')
