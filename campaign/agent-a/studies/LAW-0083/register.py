import json
from hidden import calibration,cases,product
from issue import convert,digest
def lock():
    for case in cases():
        d=calibration(case)
        for k,l in product((0,1),repeat=2):
            scale=(1 if k==l else -1)/(6 if k==l else 2)
            yield dict(case=case,bits=[k,l],hash=digest(d),scale=scale,
                    **{key:scale*d[key] for key in ['plain','inverse','naive']})
if __name__=='__main__':
    print(json.dumps(list(lock()),default=convert,indent=1))
