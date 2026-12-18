# Work, passivity and temporal ambiguity

**Independent physical audit.** A positive transfer operator can fix a ground state and the sign of free cyclic work. The same integer-time real-time records allow extraction, absorption and different passive gaps when the energy reference is omitted.

[Challenge](design.md) · [Lean](Work.lean) · [Axioms](Work.log) · [Numerical, Arb and Z3 checks](work.py) · [Output](kicks.log)

## Which work can be measured?

Set ℏ and the interval to one. Let H be the free Hamiltonian before and after the operation. W is the final minus initial mean H, positive for work supplied to matter. Starting at energy g at the bottom of the fixed charge spectrum, a normalized final state has W=Σ pᵢ(Eᵢ−g)≥0. This includes Fock states and arbitrarily strong cyclic unitaries. [Lean](Work.lean) proves the inequality, binary work signs, paired identities and transfer polynomial reduction. For strictly positive particle and hole gaps the vacuum is unique in the free Fock model. Under arbitrary charge-preserving unitaries any other pure state in that sector can be rotated to it. Restricting the apparatus to a few probes does not justify this converse, and passivity admits mixed states too.

The preparation fills the negative modes. A charge-preserving uniform onsite binary kick exp(−iaK) couples each filled level to its empty partner. The source supplies phase, timing, switching and energy. Neglecting losses and with zero endpoint interaction the source work is −W. This is an ideal pulse model. No autonomous pump, gravitational backreaction or thermodynamic arrow has been derived.

## The paired walk absorbs despite a vanishing sampled susceptibility

At the two LAW-0279 corners k=0 and (π,0,0) the step is exp(−iEτx) with E=θ,π−θ and sin θ=.6. For K=τz the positive transition gaps d=2θ and 2π−d have opposite sines at integer lag. The two ground-state commutators cancel at those lags. A real kick history has equal leading excitation power at d and 2π−d by complex conjugation. Folding the second gap yields −d, so the signed folded ledger cancels. For a single kick the **actual principal-H work per pair per spin** is exactly

    W = [d + (2π−d)] sin²a = 2π sin²a.

At a=.1 this is .0626226926 (Arb). With 128 kicks of angle .001 cos(d t) at integer t from zero, the exact two-level simulation gives .00415562 transitions per mode versus .00416139 in leading perturbation theory. The comb of sharply timed pulses supplies the high-frequency component. Ignoring its switching cost would suggest an incorrect zero energy bill. Continuous positive-frequency absorption can resolve two distinct transitions. A sampled commutator alone cannot. This keeps the previous stroboscopic cancellation intact.

## The transfer calibration

For a free Wilson pole let B=1+m+Σ(1−cos kⱼ), C=σ·sin k. An explicit Hermitian transfer representative is

    T = [[I,−C],[−C,B²I+C²]] / B .

Its Schur complement is B I and each spin block in the C basis has determinant one. Writing c²=Σ sin²kⱼ gives positive reciprocal eigenvalues x obeying B(x−1)²=[(B−1)²+c²]x. Thus H=−log T has energies ±E with the stated Wilson dispersion. This constructs the free spectrum. Equality of all interacting vertices, reflection positivity with time-varying sources and causality of a finite-speed microscopic dynamics are separate questions.

At the corners E=log(1.25+2j) for j momentum components equal to π. H=Eτz and K=τx exchanges bands. For j=2 the positive gap 3.3164561532 folds to −2.9667291540. The Euclidean relative one-step decay is .0362811791, identifying the sign if this is a calibrated observable. A phase measurement loses it.

## Rival at identical integer readings

Write Q for the initially empty one-body projector. Take Hₙ=H+2πnQ for integral n. Every free integer propagator, occupied energy, preparation, instantaneous kick and integer-time outcome distribution agrees, even under adaptive controls. The rival may require a prepared inverted state. Exciting one particle now costs d+2πn. The n=1 rival preserves the vacuum as ground state with a different passive gap. The n=−1 rival makes that same state unstable to work extraction since every tested gap lies in (0,2π). Its true fixed-number ground state fills the opposite bands. This test changes the Hamiltonian between samples, so actual energy or source power measurements need not agree.

Numerical one-kick work at a=.1 for **all eight momenta** of the periodic two-site cube per spin follows. Larger volumes add other momenta.

| Rule | n=−1 | n=0 | n=1 |
|---|---:|---:|---:|
| Paired walk | −.250491 | .250491 | .751472 |
| Wilson transfer | −.287399 | .213583 | .714564 |

A calibrated half-step interference measurement reverses the sign of the relative amplitude for odd n. Even n remain ambiguous. The code checks all four lifts from −2 to 1, both signs of a weak pulse, null, finite train and matrix agreement to 1e−11. Z3 checks the reduced gap in turns with integer lifts, including witnesses at 1/4 turn. Their signs and parity extend to every tested gap by the strict bounds above. Fixing the positive Euclidean transfer itself excludes every nonzero lift since the relative decay changes by exp(−2πn).

The rivals preserve translation and charge. Q is generally spatially extended. With a gapped analytic free symbol its Fourier coefficients decay exponentially, by a contour shift in a narrow complex momentum strip on which the spectral gap persists. Neither the rival nor an arbitrary Hamiltonian logarithm promises a strict finite light cone between samples. The Wilson difference operator is local in Euclidean coordinates. Its transfer and logarithm need not be finite-range spatial maps. Consequently these rivals attack inference from records. They do not represent a second realization of the prescribed local Euclidean action. The physical choice of energy calibration remains essential.
