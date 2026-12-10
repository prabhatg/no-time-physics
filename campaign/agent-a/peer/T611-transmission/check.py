"""Exact finite audit of T611 cue-dependent transmission and readout."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product

# Three cues. a/N is the cue distribution, T/Q the conditional transmission.
# Zero probability cues use one canonical transmission. All arithmetic is exact.
N, Q, R = 4, 5, 10
L = N * Q
deltas = (0, 1, 5, 10)  # numerator over R
profiles = defaultdict(list)
for a in product(range(N+1), repeat=3):
    if sum(a) != N:
        continue
    for T in product(*(range(Q+1) if p else [0] for p in a)):
        w = tuple(p*t for p, t in zip(a, T))
        s = sum(w)  # mean s/L
        var = N * sum(p*t*t for p, t in zip(a, T)) - s*s  # variance times L^2
        mad = sum(p*abs(N*t-s) for p, t in zip(a, T))      # E|T-S| times N L
        assert mad*mad <= N*N*var
        profiles[s].append((a, w, mad, var))

# Independent maximization of x*r-y*t over the response polygon. x and y
# are transmitted masses in units 1/L and response units are 1/R.
vertices = {}
for d in deltas:
    corners = [(R, R), (-R, -R), (R, R-2*d), (R-2*d, R),
               (-R, -R+2*d), (-R+2*d, -R)]
    assert all(abs(r-t) <= 2*d for r, t in corners)
    vertices[d] = {(x, y): max(x*r-y*t for r, t in corners)
                   for x, y in product(range(L+1), repeat=2)}

num = 0
largest_mean_only = 0
attain = 0
for s, group in profiles.items():
    for (a, x, ma, va), (b, y, mb, vb) in product(group, repeat=2):
        num += 1
        v = N - sum(min(p,q) for p,q in zip(a,b))  # v/N
        m = sum(min(p,q) for p,q in zip(x,y))      # M=m/L
        assert m >= max(0, 2*s-L-v*Q)
        # With the verified MAD <= SD above this also checks the SD bound.
        assert 2*N*m >= 2*s*(N-v)-ma-mb
        for d in deltas:
            opt = sum(vertices[d][pair] for pair in zip(x,y))  # D times 2 L R
            assert opt == 2*(s*R-(R-d)*m)
            assert opt <= 2*(d*s+(R-d)*min(s,L+v*Q-s))
        if v == 0 and s*5 == 3*L:
            largest_mean_only = max(largest_mean_only, s-m)
            attain += (s-m)*5 == 2*L
assert F(largest_mean_only, L) == F(2, 5)
print('Single-setting profiles', sum(map(len, profiles.values())))
print('Matched-mean ordered pairs', num)
print('Response maxima tested', num*len(deltas))
print('S=3/5, v=delta=0 maximum', F(largest_mean_only,L), 'attained by', attain, 'pairs')

def example(a, b, T, U, d):
    assert sum(a) == sum(b) == 1
    x = [p*t for p,t in zip(a,T)]
    y = [p*t for p,t in zip(b,U)]
    assert sum(x) == sum(y) == F(3,5)
    v = 1-sum(map(min,a,b))
    M = sum(map(min,x,y))
    r = [1 if p >= q else 2*d-1 for p,q in zip(x,y)]
    t = [1-2*d if p >= q else -1 for p,q in zip(x,y)]
    assert max(abs(i-j) for i,j in zip(r,t)) <= 2*d
    D = sum(p*i-q*j for p,q,i,j in zip(x,y,r,t))/2
    assert D == sum(x)-(1-d)*M
    return v, M, D

half, S, low, delta = F(1,2), F(3,5), F(1,5), F(1,10)
a, b = [F(3,4), F(1,4)], [F(1,4), F(3,4)]
assert example(a,b,[S,S],[S,S],delta) == (half, F(3,10), F(33,100))
# Partial advance information plus selective transmission. No overlap remains.
assert example(a,b,[F(4,5),0],[0,F(4,5)],delta) == (half, 0, S)
assert (F(3,4)*F(4,5)**2) == F(12,25)
# Nonzero overlap, setting information, classifier drift and unequal filtering.
a, b = [F(3,5), F(2,5)], [F(2,5), F(3,5)]
assert example(a,b,[F(4,5),F(3,10)],[F(3,10),F(4,5)],delta) == (
    low, F(6,25), F(48,125))
assert example([half]*2,[half]*2,[1,low],[low,1],0) == (0, low, F(2,5))
print('At v=1/2, delta=1/10 constant transmission gives 33/100, disjoint filtering gives 3/5')
print('At v=1/5, delta=1/10 partially overlapping filters give 48/125')

# Fair cue, 1 versus 1/5. Pair losses are independent given one cue.
second = (1 + low**2)/2
assert second == F(13,25) and second-S*S == F(2,5)**2
for redraw in (0,half,1):
    both = (1-redraw)*second + redraw*S*S
    assert both-S*S == (1-redraw)*(second-S*S)
    print('Redraw fraction', redraw, 'both pass per issued pair', both)
# If the second quantum alone has constant transmission, the moment vanishes.
assert (1*S + low*S)/2 == S*S
