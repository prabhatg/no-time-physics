# Downstream witness in exact arithmetic

[exact_witness.py](exact_witness.py) differentiates both sides of a 2×2 wave-matching system. For the three-site device (0,0,1/2) at k=3π/4 all entries lie in ℚ(√2,i). SymPy evaluates the amplitudes, amplitude derivatives and central-site density exactly. Assertions compare those outputs with R=1/9, T=8/9, τ_R=√2−20/9, τ_T=√2/2−2/9 and τ_D=5√2/9−4/9.

The Lean 4.19 theorem T25.weak_sum kernel-checks the exact rational coefficient arithmetic in Rτ_R+Tτ_T=τ_D. The Z3 queries verify the frozen reflected-sign threshold and positive dwell/channel separation for the specified expressions and positive root of v²=2. The Lean and SMT checks accept the branch formulas as inputs; the transfer-amplitude derivation is the separate symbolic check. None formalizes the entire scattering model for arbitrary devices.

```sh
python exact_witness.py
lean WeakClock.lean
python check.py
```

[Lean log](lean.log) · [SMT queries](signs.smt2) · [Z3 log](z3.log)
