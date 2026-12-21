# Theorem and verification ledger

[Lean 4.19 / Mathlib](Work.lean) · [Axioms](Work.log) · [Z3 queries](gates.py) · [Full results](gates.log)

Claim | Status and precise scope
---|---
Passive boundary pulse and uniform budget | Lean passive, split and uniformCut prove the real norm identity, equal splitting and every-step bound from initial energy, local passivity and nonnegative complements. Direct integrals, scheduling and physical implementation assumptions are in [source](source.md)
Elastic and pair probabilities | Lean optical and recoil prove the algebraic balances. Unitary channel construction is analytical. [Finite tests](network.log) include channel mismatch, repeated rotations and boost
Absence of weighted branching | Lean bins proves equal-mass disjoint-bin implication for every finite partial sum. [Branching](branching.md) supplies measurability, boost translation, countable additivity and Palm extension. No scalar-integer impossibility
Renormalization | Lean blocking proves strict decrease for 0<a<1. Static elimination only
Real algebra | Z3 QF_NRA, 10 unsat and 3 sat. Satisfiable controls include a fourfold copied unit, projected components (2,3) versus (1,1), and b=3. Exact rational 16/9 required, a rounded-down Python quotient initially admitted a spurious counterexample
Onset, rival and detector | [Arb edge series](edge.log) with analytic remainder. [Independent mpmath quadrature](rival.log) and finite trees numerical. [Torque brackets](torque.log) are conditional
Fixed-amplitude likelihood | [Arb](certify.py) checks analytic Gaussian marginalization on both ranks for baseline and one full unit history. [Monte Carlo](volume.log) and [independent validation](independent.log) are statistical, no interval guarantee for random expectations
Energy transfer | Analytical on-shell diffusion drift and finite reservoir obstruction. No derivation of diffusion strength
Clock and distance | Smooth counting rate within power model, finite-fork counterexample by implicit functions, power-free consistency using increasing probes. [Clock](clock.log) and [distributions](reader.log) are simulations

The seven declarations report only propext, Classical.choice and Quot.sound. No claim of Lean verification for the entire physical theory. The [clean extraction](../../archives/LAW-0390-clean.log) checks hashes, axiom lists and all executable logs.
