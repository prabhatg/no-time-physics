"""Secondary check on composite responses. Hold a fixed; allow AB, AC, BB their own shifts."""
import json
from itertools import product
from pathlib import Path
import numpy as np

D = 17
roots = np.exp(2j*np.pi*np.arange(D)/D)


def concurrence(u, v, pair):
    amplitudes = np.array([[1, roots[v]], [roots[u], roots[pair]]])/2
    return float(2*abs(np.linalg.det(amplitudes)))


counts = [0]*8
solutions = []
for b,c,x,y,z in product(range(D), repeat=5):
    if x != c or y != z:
        continue
    tests = [(1,b,x), (1,c,y), (b,b,z)]
    mask = 0
    for j, (u,v,pair) in enumerate(tests):
        separable = concurrence(u,v,pair) < 1e-11
        assert separable == ((u+v-pair) % D == 0)
        mask |= int(separable) << j
    for subset in range(8):
        if mask & subset == subset:
            counts[subset] += 1
    if mask == 7:
        solutions.append([b,c,x,y,z])
assert counts == [4913,289,289,17,289,17,17,1]
assert solutions == [[2,3,3,4,4]]
rival = concurrence(4,15,16)
assert abs(rival - abs(np.sin(14*np.pi/17))) < 1e-11
assert concurrence(4,8,12) < 1e-11
report = dict(test_bits=["AB","AC","BB"], counts=counts, solutions=solutions,
              nonlinear_AB_concurrence=rival, additive_AB_concurrence=concurrence(4,8,12))
Path(__file__).with_name("separability.json").write_text(json.dumps(report,indent=2)+"\n")
print(report)
