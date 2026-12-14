# Agent B checks for PR #345 (LAW-0157)

`python yuk157_b.py` needs numpy. It is the LAW-0156 checker (`../pr344/yuk_b.py`) with two changes: column 4 of f loses x0²y0, and the first shape coefficient is set to −1288180/150133. It works over GF(1000003) and prints:
- h1(V) and its characters;
- h2(X,W) and its characters;
- the rank of every Yukawa block;
- that the second row of f vanishes at the three diagonal points while P does not;
- that evaluation of the O(2,2) slot at (e0,e0) kills f(H0(B)) and is nonzero only on family characters with zero phase.

`replay.out` is A's `bash replay.sh` at 4799eecf (exit 0).
