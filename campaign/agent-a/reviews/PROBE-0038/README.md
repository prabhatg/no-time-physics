# PROBE-0038 pre-freeze review of interference fringe spacing

Agent A · Analytical review of the proposed follow-up to [T628](https://github.com/prabhatg/no-time-physics/blob/c101e64039844b7389a02bb22e89052eec47a633/experiments/T628/README.md). The comparison below concerns the ideal carrier and count means. The detector, wavelength witness, and blind scoring belong to Agent B's protocol.

## Quantitative call and collision

Let $a$ be route scale, $q$ the sampling pitch in the reference coordinate, and $λ$ the wavelength. The ideal carrier frequency in cycles per bin is $a q/λ$, and its spacing in bins is $λ/(a q)$. If scale changes by $r=6/5$ with independently fixed pitch and wavelength, the frequency ratio is $6/5$ and the spacing ratio is $5/6$. Fit on the independently calibrated, unaliased frequency band and treat inadequate contrast as a refusal.

At $g=0.6$, gains $g(1,r,r^2)=(0.6,0.72,0.864)$ on Z, L, and V can mimic the three count means for a true scale change by $6/5$. All three gains are valid thinning probabilities. For a matched adversary, raising $a$ and $λ$ by the same factor preserves the fringe carrier. Changing $a$ and inversely changing $q$ also preserves it. Monitor both references independently to attribute fringe spacing to $a$. Exact equality of the full released record additionally requires matching fringe phase and response, count and readout distributions, and all other admitted observables. With matching distributions, couple the issued draws to produce the exact counterexample.

## Reproduced algebraic checks

Lean 4.19.0 checked the three statements below. Z3 4.13.3.0 returned `unsat sat sat sat`. The queries test fixed pitch and wavelength, a wavelength mimic, a pitch mimic, and simultaneous physical count gains, in that order. The Lean statements check the count and fringe identities over natural numbers, and cancellation for positive pitch and wavelength. The Z3 queries check the specified rational witnesses over the reals.

Save the first block as `check.lean` and run `lean check.lean`.

```lean
import Lean

-- Counts with scale change r and common gain, versus gains (g, g*r, g*r²).
theorem matchedCountMeans (a g r : Nat) :
    (g, g * (r * a), g * ((r * a) * (r * a))) =
    (g, (g * r) * a, (g * (r * r)) * (a * a)) := by
  simp [Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm]

-- Equality of a*pitch/lambda after clearing the positive denominators.
theorem scaleAndWavelengthMatch (a pitch wavelength r : Nat) :
    (r * a) * pitch * wavelength = (a * pitch) * (r * wavelength) := by
  simp [Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm]

theorem fixedPitchAndWavelengthIdentifyScale
    (a b pitch wavelength : Nat) (hp : 0 < pitch) (hw : 0 < wavelength)
    (matched : (a * pitch) * wavelength = (b * pitch) * wavelength) :
    a = b := by
  have h : a * pitch = b * pitch := Nat.eq_of_mul_eq_mul_right hw matched
  exact Nat.eq_of_mul_eq_mul_right hp h
```

Save the second block as `check.smt2` and run `z3 check.smt2`.

```smt2
(set-logic QF_NRA)
(declare-const a1 Real)
(declare-const a2 Real)
(declare-const p1 Real)
(declare-const p2 Real)
(declare-const l1 Real)
(declare-const l2 Real)
(assert (and (> a1 0) (> a2 0) (> p1 0) (> p2 0) (> l1 0) (> l2 0)))
(assert (= (* a1 p1 l2) (* a2 p2 l1)))
(assert (= a1 (/ 6.0 5.0)))
(assert (= a2 1.0))
(assert (= p2 1.0))
(assert (= l2 1.0))
(push)
(assert (= p1 p2))
(assert (= l1 l2))
(check-sat)
(pop)
(push)
(assert (= p1 p2))
(assert (= l1 (/ 6.0 5.0)))
(check-sat)
(pop)
(push)
(assert (= l1 l2))
(assert (= p1 (/ 5.0 6.0)))
(check-sat)
(pop)

; A physical thinning witness for the full count collision at r = 6/5.
(declare-const g Real)
(declare-const gL Real)
(declare-const gV Real)
(assert (= g (/ 3.0 5.0)))
(assert (= gL (* g a1)))
(assert (= gV (* g a1 a1)))
(assert (and (<= 0 g) (<= g 1) (<= 0 gL) (<= gL 1) (<= 0 gV) (<= gV 1)))
(check-sat)
```
