from itertools import combinations_with_replacement as comb
from collections import Counter
def configs(n):
    for z in comb(range(16),n):
        if all(n-4<=sum((a>>j)&1 for a in z)<=4 for j in range(4)):yield z
if __name__=='__main__':
    for n in (7,8):print(n,Counter(len(set(z)) for z in configs(n)))
