# Exact algebra for the two-speed reader

This post-scoring supplement checks four consequences of the assumptions frozen in G151. For a common complex return kernel k and unit propagation phases u and v, the raw readings are S=ku and F=kv. Their cross product obeys S conjugate(F)=|k|² u conjugate(v). For nonzero k, the relative phase survives. A zero kernel gives no phase reading. The simulation must separately establish which argument branch the instrument can access.

For known speeds 1 and 1/2 and a common additive wait w, equality of both **unwrapped** returns w+2L and w+4L between two preparations forces their lengths and waits to agree. An extra slow-only wait b biases the inferred length by b/2. The specific pairs (L,w)=(3,20) and (4,18) agree on the fast return and differ on the slow return.

Run `bash replay.sh` in this directory. Z3 4.13.3 returned `unsat` on each of the four negated claims in `check.smt2` using exact real arithmetic. The checker accepts a Z3 executable or shared library. Lean 4.19.0 independently kernel-checked the integer-grid uniqueness result in `Ruler.lean`. The replay script runs this additional check when Lean is on PATH. Propagation speeds, the common dwell law, nonzero visibility and the limits of phase unwrapping remain physical assumptions.
