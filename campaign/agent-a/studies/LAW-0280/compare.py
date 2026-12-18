from pathlib import Path
import sys
for old,new in zip(Path('kernel.log').read_text().splitlines(),sys.stdin.read().splitlines(),strict=True):
    for a,b in zip(old.split(),new.split(),strict=True):
        if a!=b and not abs(float(a)-float(b))<2e-9:
            raise AssertionError((old,new))
