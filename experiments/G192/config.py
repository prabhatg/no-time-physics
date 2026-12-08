from pathlib import Path
import csv, hashlib, json, random
root=Path(__file__).resolve().parent
rng=random.Random(4101276)
with (root/'pair-census.csv').open('w') as f:
 f.write('block,00,01,10,11\n')
 for block in range(64):
  counts=[0]*4
  for _ in range(4096):
   p=(.2,.8)[rng.getrandbits(1)]
   a=rng.random()<p; b=rng.random()<p
   counts[2*a+b]+=1
  f.write(','.join(map(str,[block+1,*counts]))+'\n')
