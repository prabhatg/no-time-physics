# Theorem and verification ledger

[Lean source](Work.lean) · [Kernel axioms](Work.log) · [Real algebra](gates.py) · [Solver results](gates.log)

Claim | Verification and limits
---|---
Rotation invariance | Lean vectorIso and tensorIso derive vanishing linear form and nonnegative scalar quadratic form from explicit proper rotations. Transitivity, conservation and generator classification are analytical in [current.md](current.md)
Heating | Lean heat and noCooling check the time change and positivity. SymPy checks the hyperbolic generator on E and its quadratic variation. The martingale argument is analytical
Joint stress | Lean exchange, ledger and closure establish finite cancellation, induction and a loop obstruction. Scalar exactness and wave equation follow in the continuum under the stated hypotheses. Generic local kicks fail
Lagged exchange | Lean lag proves the finite weighted identity assuming orthogonality. Two contact quadratures and a reset rival appear in [exchange.log](exchange.log)
Onset | Lean curvature checks the three-point inequality. The sharpness proof uses positive quadrature. [edge.log](edge.log) contains numerical secant constructions and design thresholds
Sign gates | Z3 QF_NRA gives ten UNSAT and four SAT. Real witnesses include k=0, different positive strengths, drag at E=2 and an ordering reversal after profiling. No quantifier over random orders is encoded
Background | [Proof](survey.md) establishes unique heating solution, monotone endpoint magnitude and survival. [enclose.py](enclose.py) uses Arb for the constants, reference history, coupled enclosures and kinetic pressure sensitivity. [power.py](power.py) bounds both projected powers at the corner
Observations | [survey.log](survey.log) and [alternate.log](alternate.log) are independent numerical likelihood evaluations. [volume.log](volume.log) repeats 0390 with Monte Carlo bounds. These are separate from the enclosure proof
Transfers | [transfer.log](transfer.log) and [torque.log](torque.log) carry conditional calculations, neither a precision measurement of k nor a proof of material universality

Lean and Mathlib 4.19. The first draft left the commutative polynomial after clearing denominators in heat. Ring normalization closed it. The final log permits propext, Classical.choice and Quot.sound only. The clean replay runs the declarations, rejects sorryAx and checks the logs and vector figure from a fresh directory. No numerical interval bound is promoted to a Lean theorem.
